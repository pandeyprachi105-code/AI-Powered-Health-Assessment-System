import os
import logging
import joblib
import pandas as pd

from pathlib import Path
from io import BytesIO

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    send_file,
    flash
)

from modules.safety import (
    check_urgent_language,
    educational_response,
    get_emergency_message,
    get_medical_disclaimer
)

from modules.report_generator import (
    build_report,
    build_text_report
)


# ---------------- APPLICATION CONFIGURATION ----------------

ROOT = Path(__file__).resolve().parent

MODEL_FILE = ROOT / "model" / "disease_model.pkl"

app = Flask(__name__)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-only-change-before-deployment"
)

app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


# ---------------- SYMPTOM FEATURES ----------------

SYMPTOMS = [
    "fever",
    "cough",
    "sneezing",
    "headache",
    "runny_nose",
    "itchy_eyes"
]


# ---------------- LOAD EDUCATIONAL MODEL ----------------

model_package = None

if MODEL_FILE.exists():

    try:

        model_package = joblib.load(MODEL_FILE)

        logger.info("Educational model loaded successfully.")

    except Exception:

        logger.exception("Model loading failed.")


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():

    return render_template("index.html")


# ---------------- HEALTH ASSESSMENT ----------------

@app.route("/assessment", methods=["GET", "POST"])
def assessment():

    if request.method == "GET":

        return render_template(
            "index.html",
            assessment_mode=True
        )

    # Clear previous assessment data
    session.pop("assessment_data", None)

    symptoms_text = request.form.get(
        "symptoms_text", ""
    ).strip()

    selected_symptoms = request.form.getlist(
        "symptoms"
    )

    duration = request.form.get(
        "duration", "Not specified"
    ).strip()

    # Validate description length

    if len(symptoms_text) > 2000:

        flash(
            "Please keep your description below 2000 characters.",
            "warning"
        )

        return redirect(url_for("assessment"))

    # Validate symptom selections

    invalid_symptoms = [
        symptom for symptom in selected_symptoms
        if symptom not in SYMPTOMS
    ]

    if invalid_symptoms:

        flash(
            "Invalid symptom selection. Please try again.",
            "warning"
        )

        return redirect(url_for("assessment"))

    # Require at least one input

    if not symptoms_text and not selected_symptoms:

        flash(
            "Please enter or select at least one symptom.",
            "warning"
        )

        return redirect(url_for("assessment"))

    # Check for possible urgent concerns

    combined_text = (
        symptoms_text + " " +
        " ".join(selected_symptoms)
    )

    if check_urgent_language(combined_text):

        return render_template(
            "result.html",
            emergency=True,
            emergency_message=get_emergency_message(),
            disclaimer=get_medical_disclaimer()
        )

    # Prepare educational assessment information

    assessment_data = {

        "Symptoms Description": (
            symptoms_text or "Not provided"
        ),

        "Selected Symptoms": (
            ", ".join(selected_symptoms)
            if selected_symptoms
            else "None selected"
        ),

        "Duration": duration or "Not specified",

        "Assessment Type": (
            "Educational topic classification"
        )

    }

    # ---------------- MODEL CLASSIFICATION ----------------

    model_result = None

    # Classification only uses selected checkboxes.
    # Free-text descriptions are not interpreted by the model.

    if model_package is not None and selected_symptoms:

        try:

            pipeline = model_package["pipeline"]

            feature_names = model_package["symptoms"]

            feature_values = {

                symptom: (
                    1 if symptom in selected_symptoms else 0
                )

                for symptom in feature_names

            }

            input_data = pd.DataFrame(
                [feature_values],
                columns=feature_names
            )

            predicted_topic = pipeline.predict(
                input_data
            )[0]

            model_result = str(predicted_topic)

            assessment_data["Educational Topic"] = (
                model_result
            )

        except Exception:

            logger.exception(
                "Educational classification failed."
            )

            model_result = None

    # Save assessment information for report downloads

    session["assessment_data"] = assessment_data

    return render_template(
        "result.html",
        emergency=False,
        assessment_data=assessment_data,
        model_result=model_result,
        disclaimer=get_medical_disclaimer()
    )


# ---------------- HEALTH ASSISTANT ----------------

@app.route("/assistant", methods=["GET", "POST"])
def assistant():

    response = None

    question = ""

    if request.method == "POST":

        question = request.form.get(
            "question", ""
        ).strip()

        if not question:

            response = "Please enter a health topic."

        elif len(question) > 1000:

            response = (
                "Please keep your question below 1000 characters."
            )

        elif check_urgent_language(question):

            response = get_emergency_message()

        else:

            response = educational_response(question)

    return render_template(
        "assistant.html",
        response=response,
        question=question
    )


# ---------------- PDF REPORT DOWNLOAD ----------------

@app.route("/download/pdf")
def download_pdf():

    assessment_data = session.get(
        "assessment_data"
    )

    if not assessment_data:

        flash(
            "Please complete an assessment first.",
            "warning"
        )

        return redirect(url_for("assessment"))

    try:

        pdf_file = build_report(
            assessment_data
        )

        return send_file(
            pdf_file,
            mimetype="application/pdf",
            as_attachment=True,
            download_name="health_assessment_report.pdf"
        )

    except Exception:

        logger.exception("PDF generation failed.")

        flash(
            "Unable to generate the PDF report. Please try again.",
            "warning"
        )

        return redirect(url_for("assessment"))


# ---------------- TXT REPORT DOWNLOAD ----------------

@app.route("/download/txt")
def download_txt():

    assessment_data = session.get(
        "assessment_data"
    )

    if not assessment_data:

        flash(
            "Please complete an assessment first.",
            "warning"
        )

        return redirect(url_for("assessment"))

    try:

        text_report = build_text_report(
            assessment_data
        )

        text_file = BytesIO(
            text_report.encode("utf-8")
        )

        return send_file(
            text_file,
            mimetype="text/plain",
            as_attachment=True,
            download_name="health_assessment_report.txt"
        )

    except Exception:

        logger.exception("Text report generation failed.")

        flash(
            "Unable to generate the text report. Please try again.",
            "warning"
        )

        return redirect(url_for("assessment"))


# ---------------- ERROR HANDLERS ----------------

@app.errorhandler(404)
def page_not_found(error):

    return "Page not found.", 404


@app.errorhandler(413)
def file_too_large(error):

    return "Request is too large.", 413


@app.errorhandler(500)
def internal_server_error(error):

    logger.exception("An internal application error occurred.")

    return "Something went wrong. Please try again.", 500


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    # Debug mode is intended for local development only.
    app.run(
        debug=True,
        port=5000
    )

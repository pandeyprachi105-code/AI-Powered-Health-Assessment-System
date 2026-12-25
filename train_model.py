from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer


# ---------------- PROJECT PATHS ----------------

ROOT = Path(__file__).resolve().parent

DATA_FILE = ROOT / "dataset" / "disease_symptoms.csv"

MODEL_DIR = ROOT / "model"

MODEL_FILE = MODEL_DIR / "disease_model.pkl"


# ---------------- MODEL CONFIGURATION ----------------

TARGET_COLUMN = "topic"

IGNORED_COLUMNS = ["id"]

MODEL_VERSION = "1.1"


# ---------------- MODEL TRAINING ----------------

def train_model():

    print("\nStarting educational topic classification training...\n")

    # Check dataset availability

    if not DATA_FILE.exists():

        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    # Load dataset

    data = pd.read_csv(DATA_FILE)

    if data.empty:

        raise ValueError("Dataset is empty.")

    # Validate target column

    if TARGET_COLUMN not in data.columns:

        raise ValueError(
            f"Dataset must contain a '{TARGET_COLUMN}' column."
        )

    # Remove records without target labels

    data = data.dropna(
        subset=[TARGET_COLUMN]
    ).copy()

    data[TARGET_COLUMN] = (
        data[TARGET_COLUMN].astype(str).str.strip()
    )

    data = data[
        data[TARGET_COLUMN] != ""
    ]

    if data.empty:

        raise ValueError(
            "No valid target labels found."
        )

    # Separate features and target

    columns_to_remove = [
        TARGET_COLUMN
    ] + IGNORED_COLUMNS

    X = data.drop(
        columns=columns_to_remove,
        errors="ignore"
    )

    y = data[TARGET_COLUMN]

    if X.empty:

        raise ValueError(
            "No symptom feature columns found."
        )

    # Validate feature names

    if not X.columns.is_unique:

        raise ValueError(
            "Duplicate feature column names found."
        )

    # Validate numeric features

    for column in X.columns:

        if not pd.api.types.is_numeric_dtype(X[column]):

            raise ValueError(
                f"Feature '{column}' must contain numeric values."
            )

    # Remove columns containing only missing values

    X = X.dropna(
        axis=1,
        how="all"
    )

    if X.empty:

        raise ValueError(
            "No usable symptom features found."
        )

    # Validate class distribution

    class_counts = y.value_counts()

    if y.nunique() < 2:

        raise ValueError(
            "At least two educational topic classes are required."
        )

    # Training and testing split

    test_size = 0.25

    test_count = int(
        len(X) * test_size
    )

    train_count = len(X) - test_count

    use_stratification = (
        class_counts.min() >= 2
        and test_count >= y.nunique()
        and train_count >= y.nunique()
    )

    stratify = y if use_stratification else None

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=42,
        stratify=stratify
    )

    # Create machine-learning pipeline

    pipeline = Pipeline([

        (
            "imputer",
            SimpleImputer(
                strategy="most_frequent"
            )
        ),

        (
            "classifier",
            RandomForestClassifier(
                n_estimators=100,
                random_state=42,
                class_weight="balanced"
            )
        )

    ])

    # Train model

    pipeline.fit(
        X_train,
        y_train
    )

    # Evaluate model

    predictions = pipeline.predict(
        X_test
    )

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    # Create model directory

    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Prepare model package

    model_package = {

        "pipeline": pipeline,

        "symptoms": list(X.columns),

        "classes": list(pipeline.classes_),

        "validation_accuracy": float(accuracy),

        "model_version": MODEL_VERSION,

        "model_purpose": (
            "Educational topic classification only"
        ),

        "dataset_type": (
            "Synthetic illustrative data"
        ),

        "clinical_validation": False,

        "excluded_columns": IGNORED_COLUMNS,

        "evaluation_note": (
            "Accuracy is a demonstration metric only. "
            "The dataset is too small and synthetic for "
            "meaningful real-world or clinical evaluation."
        )

    }

    # Save model

    joblib.dump(
        model_package,
        MODEL_FILE
    )

    # Display training summary

    print("Training completed successfully!")

    print("\nDataset Information")
    print("-------------------")

    print(f"Total records: {len(X)}")

    print(f"Training records: {len(X_train)}")

    print(f"Testing records: {len(X_test)}")

    print(f"Symptom features: {list(X.columns)}")

    print(f"Educational classes: {list(pipeline.classes_)}")

    print("\nDemonstration validation accuracy:", f"{accuracy:.2%}")

    print(f"\nModel saved at: {MODEL_FILE}")

    print("\nIMPORTANT:")

    print(
        "This model classifies educational information topics."
    )

    print(
        "It is trained using synthetic illustrative data."
    )

    print(
        "It is not a disease prediction or diagnostic model."
    )


# ---------------- MAIN ----------------

if __name__ == "__main__":

    train_model()

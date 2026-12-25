"""
Safety and educational response module.

This module provides general health education only.
It does not diagnose diseases or recommend treatments.
"""

URGENT_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "shortness of breath",
    "cannot breathe",
    "unconscious",
    "severe bleeding",
    "stroke symptoms",
    "seizure",
    "severe allergic reaction",
    "sudden confusion",
    "fainting",
    "suicidal thoughts"
]


MEDICAL_DISCLAIMER = (
    "This application provides educational health information only. "
    "It does not diagnose diseases, prescribe treatment, or replace "
    "a qualified healthcare professional."
)


# General educational information about common health topics
HEALTH_TOPICS = {

    "water": (
        "Water is essential for several important body functions. "
        "It supports digestion, helps regulate body temperature, "
        "and allows nutrients to circulate throughout the body. "
        "Hydration needs vary depending on activity, environment, "
        "and individual health."
    ),

    "hydration": (
        "Hydration means maintaining an appropriate balance of fluids "
        "in the body. Water supports normal body functions, including "
        "temperature regulation, digestion, and circulation. "
        "Fluid requirements differ between individuals."
    ),

    "sleep": (
        "Sleep is important for physical health, memory, learning, "
        "concentration, and emotional well-being. Regular sleep "
        "routines and a comfortable sleeping environment can support "
        "healthy sleep habits."
    ),

    "nutrition": (
        "Good nutrition supports growth, energy, and normal body "
        "functions. A varied diet containing fruits, vegetables, "
        "whole grains, protein sources, and other nutrient-rich foods "
        "helps provide a range of essential nutrients."
    ),

    "exercise": (
        "Physical activity supports cardiovascular health, muscle "
        "function, mobility, and general well-being. Activities can "
        "include walking, cycling, dancing, sports, and other forms "
        "of movement appropriate to an individual's abilities."
    ),

    "physical activity": (
        "Regular physical activity supports heart health, muscle "
        "function, mobility, and mental well-being. Different forms "
        "of movement can contribute to overall health."
    ),

    "hygiene": (
        "Personal hygiene helps maintain cleanliness and supports "
        "infection prevention. Practices such as regular handwashing, "
        "oral hygiene, and keeping personal items clean are important "
        "parts of everyday health."
    ),

    "handwashing": (
        "Handwashing is an important hygiene practice. Washing hands "
        "with soap and clean running water helps remove germs and "
        "reduces the spread of many infections."
    ),

    "mental health": (
        "Mental health includes emotional, psychological, and social "
        "well-being. It influences how people think, feel, learn, "
        "and interact with others. Supportive relationships and "
        "access to appropriate professional help are important."
    ),

    "stress": (
        "Stress is a response to challenging or demanding situations. "
        "It can affect concentration, sleep, emotions, and general "
        "well-being. Persistent or overwhelming stress may benefit "
        "from support from a qualified professional."
    ),

    "heart health": (
        "Heart health refers to the well-being and functioning of "
        "the cardiovascular system. General health habits, including "
        "balanced nutrition, physical activity, adequate sleep, "
        "and regular healthcare check-ups, support overall health."
    ),

    "immunity": (
        "The immune system is the body's natural defense network. "
        "It helps recognize and respond to harmful microorganisms. "
        "Sleep, balanced nutrition, vaccination, and general "
        "healthcare support immune function."
    ),

    "vaccination": (
        "Vaccination helps the immune system recognize particular "
        "infectious diseases. Vaccines are an important public health "
        "tool for reducing the risk and spread of certain infections. "
        "A qualified healthcare professional can explain recommended "
        "vaccinations."
    )
}


def check_urgent_language(text):

    if not text:
        return False

    normalized_text = text.lower()

    return any(
        keyword in normalized_text
        for keyword in URGENT_KEYWORDS
    )


def educational_response(topic):

    if not topic or not topic.strip():
        return "Please enter a health-related educational question."

    normalized_topic = topic.lower().strip()

    # Check whether the question matches a supported topic.
    for keyword, information in HEALTH_TOPICS.items():

        if keyword in normalized_topic:

            return (
                f"General Health Information: {keyword.title()}\n\n"
                f"{information}\n\n"
                "This information is educational and is not "
                "a personal medical assessment."
            )

    # Fallback for topics not currently supported.
    return (
        f"General health information about: {topic}\n\n"
        "Health is influenced by several factors, including "
        "nutrition, physical activity, sleep, environment, "
        "and individual circumstances.\n\n"
        "This topic is not currently covered in the application's "
        "educational knowledge collection. Please consult reliable "
        "health information sources or a qualified healthcare "
        "professional for further information."
    )


def get_emergency_message():

    return (
        "Your description may indicate an urgent medical concern. "
        "Please seek immediate medical attention or contact "
        "your local emergency service. Do not wait for an "
        "application assessment. This application cannot identify "
        "every emergency."
    )


def get_medical_disclaimer():

    return MEDICAL_DISCLAIMER

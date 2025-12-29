from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def safe_medical_response():
    return (
        "I can’t provide medical diagnosis, prescriptions, or treatment advice. "
        "For personal health concerns, please consult a qualified doctor. "
        "I can explain general health concepts and how Twin Health works."
    )

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").lower()

    # 🚫 Block medical advice
    medical_keywords = [
        "medicine", "tablet", "dose", "dosage", "cure", "treatment",
        "diagnose", "insulin", "prescription", "drug", "injection"
    ]

    if any(word in user_message for word in medical_keywords):
        return jsonify({"reply": safe_medical_response()})

    # ✅ Greetings
    if any(greet in user_message for greet in ["hello", "hi", "hey"]):
        reply = (
            "Hello! 👋 I’m the Twin Health Info Bot. "
            "I can explain Twin Health, metabolism, diabetes, digital twin concepts, "
            "program duration, and cost at a high level."
        )

    # ✅ Twin Health overview
    elif "twin health" in user_message:
        reply = (
            "Twin Health is a digital health company focused on improving metabolic health. "
            "It helps people understand and address root causes of chronic conditions "
            "using technology, clinical science, and lifestyle guidance."
        )

    # ✅ Twin Health location
    elif any(word in user_message for word in ["location", "located", "office", "based", "headquartered"]):
        reply = (
            "Twin Health operates in both India and the United States, "
            "with strong technology and operations teams in India and healthcare partnerships in the U.S."
        )

    # ✅ Program duration
    elif any(word in user_message for word in ["duration", "how long", "time period", "program length"]):
        reply = (
            "The Twin Health program is typically designed as a long-term engagement. "
            "Most members see the program structured over several months, "
            "with continuous monitoring and guidance rather than a short-term course."
        )

    # ✅ Cost / pricing (safe & non-committal)
    elif any(word in user_message for word in ["cost", "price", "pricing", "fee", "charges", "expensive"]):
        reply = (
            "The cost of Twin Health can vary based on factors such as region, employer benefits, "
            "and program structure. Pricing details are usually shared during official enrollment "
            "or through employer-sponsored healthcare plans."
        )

    # ✅ Why Twin Health
    elif "problem" in user_message or "why twin health" in user_message:
        reply = (
            "Many chronic conditions like diabetes and obesity are linked to poor metabolic health. "
            "Traditional care often focuses on managing symptoms, "
            "while Twin Health focuses on improving long-term metabolic health."
        )

    # ✅ Digital Twin
    elif "digital twin" in user_message:
        reply = (
            "A Digital Twin is a virtual, data-driven model of a person’s metabolism. "
            "It helps understand how food, activity, sleep, and stress affect the body."
        )

    # ✅ Whole Body Digital Twin
    elif "whole body digital twin" in user_message or "wbdt" in user_message:
        reply = (
            "The Whole Body Digital Twin represents how different systems in the body work together, "
            "providing personalized insights to support healthier lifestyle choices."
        )

    # ✅ Metabolism
    elif "metabolism" in user_message:
        reply = (
            "Metabolism is how your body converts food into energy. "
            "Healthy metabolism supports stable energy levels, weight balance, "
            "and overall well-being."
        )

    # ✅ Diabetes (safe & educational)
    elif "diabetes" in user_message:
        reply = (
            "Diabetes is a condition where blood sugar regulation is impaired. "
            "Lifestyle factors such as diet, activity, sleep, and stress play a major role. "
            "Twin Health focuses on education and metabolic improvement."
        )

    # ✅ Lifestyle
    elif "lifestyle" in user_message:
        reply = (
            "Lifestyle factors include food habits, physical activity, sleep quality, "
            "stress management, and daily routines. These strongly influence metabolic health."
        )

    # ✅ What makes Twin Health unique
    elif "different" in user_message or "unique" in user_message:
        reply = (
            "Twin Health focuses on personalization. Instead of generic advice, "
            "it looks at how each individual’s body responds to daily habits "
            "and provides tailored guidance."
        )

    # ✅ Bot capability
    elif "help" in user_message or "what can you do" in user_message:
        reply = (
            "I can explain Twin Health, where it operates, digital twin technology, "
            "program duration, cost overview, and lifestyle-related health concepts."
        )

    # ❓ Default fallback
    else:
        reply = (
            "I can help you understand Twin Health, its program duration, cost overview, "
            "metabolism, diabetes basics, and digital twin concepts."
        )

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)

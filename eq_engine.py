from transformers import pipeline

import matplotlib.pyplot as plt
import matplotlib

matplotlib.use('Agg')

import os

# Create charts folder
os.makedirs("charts", exist_ok=True)

# ============================================
# LOAD AI MODEL
# ============================================

print("Loading AI model...")

sentiment_model = pipeline(

    'sentiment-analysis',

    model='distilbert-base-uncased-finetuned-sst-2-english'

)

print("Model Loaded")


# ============================================
# GENERATE SCENARIO
# ============================================

def generate_scenario(profession, age):

    scenarios = {

        'engineer':
        'Your team misses a critical deadline and your manager blames you publicly.',

        'teacher':
        'A student is disruptive and failing and parents refuse to cooperate.',

        'manager':
        'Two teammates have a serious conflict affecting the whole team.',

        'doctor':
        'You must deliver a difficult diagnosis while managing your emotions.',

        'developer':
        'Your code causes a major production outage and the client is furious.',

        'nurse':
        'You are overwhelmed with patients and a family member is aggressive.'

    }

    key = profession.lower().strip()

    base = scenarios.get(

        key,

        'You face a sudden unexpected workplace crisis.'

    )

    if age < 25:

        return base + " As someone early in your career, how do you handle this?"

    elif age < 40:

        return base + " With some experience, how do you handle this professionally?"

    else:

        return base + " As a senior professional, how do you use your experience?"


# ============================================
# QUESTIONS
# ============================================

def get_questions():

    return [

        {

            "id": 1,

            "category": "self_awareness",

            "q": "How did this situation make you feel?"

        },

        {

            "id": 2,

            "category": "empathy",

            "q": "How do you think others involved felt?"

        },

        {

            "id": 3,

            "category": "conflict_resolution",

            "q": "How would you solve this issue?"

        },

        {

            "id": 4,

            "category": "resilience",

            "q": "How would you recover emotionally?"

        },

        {

            "id": 5,

            "category": "motivation",

            "q": "How does this affect your goals?"

        }

    ]


# ============================================
# VALIDATION
# ============================================

def validate(response):

    words = len(response.strip().split())

    if words < 15:

        return False

    fillers = [

        "idk",
        "nothing",
        "n/a",
        "no idea",
        "not sure"

    ]

    if response.lower().strip() in fillers:

        return False

    return True


# ============================================
# EMOTION ANALYSIS
# ============================================

def analyze_emotion(text):

    result = sentiment_model(text[:512])[0]

    label = result["label"]

    score = result["score"]

    intensity = (

        score * 100

        if label == "POSITIVE"

        else (1 - score) * 100

    )

    return {

        "sentiment": label,

        "confidence": round(score, 4),

        "intensity": round(intensity, 2)

    }


# ============================================
# CALCULATE EQ SCORES
# ============================================

def calculate_scores(responses, gender, age):

    category_scores = {}

    for item in responses:

        analysis = analyze_emotion(item["answer"])

        base_score = analysis["intensity"]

        # Gender adjustment
        if gender.lower() == "female":

            if item["category"] == "empathy":

                base_score = min(100, base_score * 1.06)

        # Age adjustment
        if age > 40 and item["category"] == "resilience":

            base_score = min(100, base_score * 1.08)

        if age < 25 and item["category"] == "motivation":

            base_score = min(100, base_score * 1.10)

        category_scores[item["category"]] = round(base_score, 2)

    overall = round(

        sum(category_scores.values()) /
        len(category_scores),

        2

    )

    if overall >= 75:

        level = "HIGH EQ 🟢"

        feedback = "Excellent emotional intelligence."

    elif overall >= 50:

        level = "AVERAGE EQ 🟡"

        feedback = "Good emotional foundation."

    else:

        level = "LOW EQ 🔴"

        feedback = "Focus on emotional development."

    return {

        "categories": category_scores,

        "overall": overall,

        "level": level,

        "feedback": feedback

    }


# ============================================
# SAVE CHART
# ============================================

def save_chart(name, scores):

    labels = [

        c.replace("_", " ").title()

        for c in scores["categories"].keys()

    ]

    values = list(scores["categories"].values())

    plt.figure(figsize=(9, 5))

    plt.barh(labels, values)

    filename = f"charts/{name}.png"

    plt.savefig(filename)

    plt.close()

    return filename
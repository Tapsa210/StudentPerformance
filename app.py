from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# تحميل الموديل
model = joblib.load("student_model_simple.pkl")

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/", methods=["POST"])
def predict():
    try:
        # قراءة البيانات من الفورم
        hours = float(request.form["hours"])
        prev_scores = float(request.form["prev_scores"])
        sleep = float(request.form["sleep"])
        prep = float(request.form["prep"])
        extracurricular = 1 if request.form["extracurricular"].lower() in ["yes", "y"] else 0

        # إنشاء DataFrame بنفس ترتيب أعمدة التدريب
        input_data = pd.DataFrame([{
            "Hours Studied": hours,
            "Previous Scores": prev_scores,
            "Sleep Hours": sleep,
            "Sample Question Papers Practiced": prep,
            "Extracurricular Activities": extracurricular
        }])

        # التنبؤ
        prediction = model.predict(input_data)[0]

        # الحساب الدرجة
        if prediction >= 90:
            grade = "A"
        elif prediction >= 80:
            grade = "B"
        elif prediction >= 70:
            grade = "C"
        elif prediction >= 60:
            grade = "D"
        else:
            grade = "F"

        return render_template("index.html", prediction=prediction, grade=grade)

    except Exception as e:
        return render_template("index.html", prediction=f"Error: {e}", grade="-")

if __name__ == "__main__":
    app.run(debug=True)

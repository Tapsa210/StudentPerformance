import joblib
import pandas as pd

# تحميل المودل الصحيح
model = joblib.load("student_model_simple.pkl")

print("\nWelcome to Student Performance Predictor!")
print("Please enter the following details:\n")

# أخذ المدخلات من المستخدم
hours = float(input("Hours Studied: "))
previous = float(input("Previous Scores: "))
sleep = float(input("Sleep Hours: "))
papers = float(input("Sample Question Papers Practiced: "))
extra = input("Extracurricular Activities (yes/no): ").strip().lower()

# تحويل yes/no إلى 0 أو 1 حسب ما تدرب عليه المودل
extra_val = 1 if extra == "yes" else 0

# إنشاء الداتا بنفس ترتيب تدريب المودل الأصلي
input_data = pd.DataFrame({
    "Hours Studied": [hours],
    "Previous Scores": [previous],
    "Sleep Hours": [sleep],
    "Sample Question Papers Practiced": [papers],
    "Extracurricular Activities": [extra_val]
})

# توقع
prediction = model.predict(input_data)[0]

# تحويل الدرجة إلى حرف
def grade_letter(score):
    if score >= 90: return "A"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    elif score >= 60: return "D"
    else: return "F"

grade = grade_letter(prediction)

print("\n==============================")
print(f"Predicted Performance Index: {round(prediction, 2)}")
print(f"Predicted Grade: {grade}")
print("==============================\n")

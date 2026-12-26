**Student Pass/Fail Predictor**

A small sklearn classification program that predicts whether a student will pass or fail their final exam based on study habits, attendance, GPA, and other factors

Dataset uses `student_performance.csv` (500 synthetic student records)
* Target: 'passed'(`1` = score ≥ 70, `0` = score < 70)
* Dropped to prevent leakage/noise: `student_id`, `final_exam_score`
* Numeric features: `grade_level`, `study_hours_per_week`, `attendance_rate`, `previous_gpa`, `sleep_hours_per_night`, `extracurricular_hours`, `homework_completion_rate`
* Categorical feature: `uses_tutoring`
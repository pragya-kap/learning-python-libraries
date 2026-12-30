import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder

df = pd.read_csv("student_performance.csv")
df = df.drop(columns=["student_id", "final_exam_score"])

#reading the csv and dropping these columns so the model doesn't cheat

X = df.drop(columns=["passed"]) #inputs
y = df["passed"] #ouput
X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.3, random_state=0) #seperating the data
# missing values, scaling, encoding
num_cols = ["grade_level" ,"study_hours_per_week" ,"attendance_rate","previous_gpa" ,"sleep_hours_per_night" ,"extracurricular_hours", "homework_completion_rate"]
cat_col = ["uses_tutoring"]
npipeline = Pipeline([('imputer', SimpleImputer(strategy="mean")), ('scaler', StandardScaler())])
cpipeline = Pipeline([('encoding', OneHotEncoder())])
preprocessor = ColumnTransformer([('num', npipeline, num_cols), ('cat', cpipeline, cat_col)])
pipeline_model = Pipeline([('preprocessor', preprocessor), ('model', LogisticRegression(class_weight="balanced"))])
pipeline_model.fit(X_train, y_train)
y_pred = pipeline_model.predict(X_test)

#main
print(classification_report(y_test,y_pred))
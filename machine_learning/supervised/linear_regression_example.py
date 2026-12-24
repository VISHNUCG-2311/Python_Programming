import numpy as np
from sklearn.linear_model import LinearRegression

# Supervised Learning: labeled data (study hours -> exam score)
study_hours = np.array([[1], [2], [3], [4], [5]])
exam_scores = np.array([30, 45, 60, 75, 90])

model = LinearRegression()
model.fit(study_hours, exam_scores)

predicted_score = model.predict(np.array([[5.5]]))
print("Coefficient:", round(model.coef_[0], 2))
print("Intercept:", round(model.intercept_, 2))
print("Predicted score for 5.5 hours:", round(predicted_score[0], 2))

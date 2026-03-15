import pandas as pd
from sklearn.linear_model import LinearRegression

# load dataset
data = pd.read_csv(r"C:\Users\praty\OneDrive\Desktop\house-price-prediction\database.csv")

# features and target
X = data[["area", "bedrooms"]]
y = data["price"]

# train model
model = LinearRegression()
model.fit(X, y)

print("Model trained successfully!")

area = int(input("Enter house area: "))
bedrooms = int(input("Enter number of bedrooms: "))

prediction = model.predict([[area, bedrooms]])

print("Predicted House Price:", int(prediction[0]))
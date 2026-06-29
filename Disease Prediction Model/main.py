from src.preprocessing import load_data
from src.train_model import train_model
from src.evaluate_model import evaluate_model

df = load_data("dataset/disease_data.csv")

model, X_test, y_test = train_model(df)

evaluate_model(model, X_test, y_test)
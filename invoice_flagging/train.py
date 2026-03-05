from modeling_evaluation import train_random_forest, evaluate_classifier
from data_preprocessing import load_invoce_data, apply_labels, split_data, scale_features
import joblib
import os

FEATURES = [
    "invoice_quantity",
    "invoice_dollars",
    "Freight",
    "total_item_quantity",
    "total_item_dollars"
]

TARGET = "flag_invoice"

MODEL_DIR = "models"
SCALER_PATH = os.path.join(MODEL_DIR,"scaler.pkl")

def main():

    #load data
    df = load_invoce_data()
    df = apply_labels(df)

    #prepare data
    X_train, X_test, y_train, y_test = split_data(df, FEATURES, TARGET)
    X_train_scaled, X_test_scaled = scale_features(
        X_train, X_test, SCALER_PATH
    )

    # Train and evaluate models
    grid_search = train_random_forest(X_train_scaled, y_train)

    evaluate_classifier(
        grid_search.best_estimator_,
        X_test_scaled,
        y_test,
        "Random Forest Classifier"
    )

    #save best model
    os.makedirs("models",exist_ok=True)
    joblib.dump(grid_search.best_estimator_, "models/predict_flag_invoice.pkl")

if __name__ == "__main__":
    main()
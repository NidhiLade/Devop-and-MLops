import mlflow
import mlflow.sklearn
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Dummy dataset
X = np.random.rand(100, 1)
y = 4 * X.squeeze() + np.random.randn(100)

X_train, X_test, y_train, y_test = train_test_split(X.reshape(-1,1), y, test_size=0.2)

with mlflow.start_run():

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    mlflow.log_param("model", "LinearRegression")
    mlflow.log_metric("MAE", mae)
    mlflow.log_metric("RMSE", rmse)

    mlflow.sklearn.log_model(model, "model")

    print("MAE:", mae)
    print("RMSE:", rmse)

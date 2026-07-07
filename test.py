# Quick test for mlflow
import mlflow
import os

mlflow.set_tracking_uri(os.environ["MLFLOW_TRACKING_URI"])
with mlflow.start_run(run_name="dagshub_handshake"):
    mlflow.log_param("project_domain", "energy_grid_forecasting")
    mlflow.log_metric("handshake_status", 1.0)
print("MLflow authentication handshake successful!")
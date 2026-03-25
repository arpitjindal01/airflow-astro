from airflow.sdk import dag, task
from datetime import datetime

@dag(start_date=datetime(2021,1, 1), schedule='@daily', catchup=False)
def ml_pipeline():
    @task
    def ingestion():
        print("ingestion")

    @task
    def feature_engineering():
        print("feature_engineering")

    @task
    def training_model():
        print("training_model")

    @task
    def evaluation_model():
        print("evaluation_model")

    ingestion() >> feature_engineering() >> training_model() >> evaluation_model()

ml_pipeline()
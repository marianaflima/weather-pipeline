from datetime import datetime, timedelta
from airflow.decorators import dag, task
from dotenv import load_dotenv
from pathlib import Path
import sys, os

sys.path.insert(0, '/opt/airflow/src')

from extract_data import extract_weather_data
from load_data import load_weather_data
from transform_data import data_transformations
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / 'config' /'.env'
load_dotenv(env_path)

API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise ValueError("API_KEY not found. Check .env configuration.")

url = f'http://api.openweathermap.org/data/2.5/weather?q=Petrolina&units=metric&appid={API_KEY}'
table_name = f'petrolina_pe_weather'

@dag(
    dag_id='weather_data_pipeline',
    default_args={
        'owner': 'airflow',
        'depends_on_past': False,
        'retries': 2,
        'retry_delay': timedelta(minutes=5)
    },
    description='Pipeline ETL - Clima Petrolina/PE',
    schedule='0 */1 * * *',
    start_date=datetime(2026, 2, 21),
    catchup=False,
    tags=['weather','etl','petrolina']
)

def weather_pipeline():

    @task
    def extract():
        extract_weather_data(url)
    
    @task
    def transform():
        df = data_transformations()
        df.to_parquet('/opt/airflow/data/temp_data.parquet', index=False)
    
    @task
    def load():
        import pandas as pd
        df = pd.read_parquet('/opt/airflow/data/temp_data.parquet')
        load_weather_data('petrolina_pe_weather', df)

    extract() >> transform() >> load()

weather_pipeline()

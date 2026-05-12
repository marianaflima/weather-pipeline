import requests
import json
from pathlib import Path
import logging 

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def extract_weather_data(url:str) -> list:
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        logging.error("Erro na requisição")
        return []

    if not data:
        logging.warning("Nenhum dado encontrado")
        return []
    
    output_dir = Path(__file__).parent.parent / 'data' / 'weather_data.json'
    output_dir.parent.mkdir(parents=True, exist_ok=True)

    with open(output_dir, 'w') as f:
        json.dump(data, f, indent=4)

    logging.info(f"Arquivo salvo em {str(output_dir)}")
    return data

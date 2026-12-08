import os
import requests
from dotenv import load_dotenv
from pathlib import Path


def get_credentials():
    # Definir la ruta: C:\Users\usuario\.vapor\.env
    env_path = Path.home() / ".vapor" / ".env"

    # Se intenta cargar el fichero (si no existe no da error, solo siguie)
    load_dotenv(env_path)
    api_key = os.getenv("STEAM_API_KEY")
    steam_id = os.getenv("STEAM_ID")

    # Si falta alguna de las 2, se le pide al usuario
    if not api_key or not steam_id:
        print("Configuración inicial de Vapor:")
        api_key = input("Ingresa tu Steam API Key: ").strip()
        steam_id = input("Ingresa tu SteamID64: ").strip()

        # Se crea la carpeta .vapor y se guarda el fichero
        env_path.parent.mkdir(parents=True, exist_ok=True)
        env_path.write_text(
            f"STEAM_API_KEY={api_key}\nSTEAM_ID={steam_id}\n",
            encoding="utf-8",
        )


def get_games():
    BASE_DIR = Path(__file__).resolve().parent.parent
    load_dotenv(BASE_DIR / ".env")

    # Extracción de valores:
    

    dominio = "https://api" + ".steampowered.com"
    ruta = "/IPlayerService/GetOwnedGames/v0001/"
    url = dominio + ruta

    # Con el include_appinfo: 1, ese 1 es para obtener los nombres de los juegos y no solo sus códigos
    parametros = {
        "key": api_key,
        "steamid": steam_id,
        "format": "json",
        "include_appinfo": 1,
    }

    response = requests.get(url, params=parametros)
    data = response.json()

    games = sorted(data["response"]["games"], key=lambda game: game["name"].lower())

    # Limpiar datos con indice
    my_games = []
    for index, game in enumerate(games, start=1):
        my_games.append(
            {
                "number": index,
                "name": game["name"],
                "appid": game["appid"],
                "mins": game["playtime_forever"],
            }
        )

    return my_games
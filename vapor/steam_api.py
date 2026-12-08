
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


def get_credentials():
    # Ruta del archivo de configuración del usuario
    env_path = Path.home() / ".vapor" / ".env"

    # Cargar credenciales
    load_dotenv(env_path)

    api_key = os.getenv("STEAM_API_KEY")
    steam_id = os.getenv("STEAM_ID")

    # Solicitar credenciales si no existen
    if not api_key or not steam_id:
        print("Configuración inicial de Vapor:")

        api_key = input("Ingresa tu Steam API Key: ").strip()
        steam_id = input("Ingresa tu SteamID64: ").strip()

        # Crear carpeta y guardar credenciales
        env_path.parent.mkdir(parents=True, exist_ok=True)

        env_path.write_text(
            f"STEAM_API_KEY={api_key}\nSTEAM_ID={steam_id}\n",
            encoding="utf-8",
        )

    return api_key, steam_id


def get_games():
    # Obtener credenciales
    api_key, steam_id = get_credentials()

    # Construir URL
    dominio = "https://api.steampowered.com"
    ruta = "/IPlayerService/GetOwnedGames/v0001/"
    url = dominio + ruta

    # Parámetros de la petición
    parametros = {
        "key": api_key,
        "steamid": steam_id,
        "format": "json",
        "include_appinfo": 1,
    }

    # Consultar API de Steam
    response = requests.get(url, params=parametros)
    response.raise_for_status()

    data = response.json()

    # Ordenar juegos alfabéticamente
    games = sorted(
        data["response"]["games"],
        key=lambda game: game["name"].lower()
    )

    # Preparar datos de nuestra aplicación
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

import os
import requests
from dotenv import load_dotenv


def get_games():
    ENV = ".env"
    load_dotenv(ENV)

    # Extracción de valores:
    api_key = os.getenv("STEAM_API_KEY")
    steam_id = os.getenv("STEAM_ID")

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
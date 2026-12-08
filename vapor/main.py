from vapor.steam_api import get_games
from vapor.ui import show_library, choose_game
import webbrowser

def main():
    games = get_games()
    show_library(games)


    appid = choose_game(games)

    webbrowser.open(f"steam://run/{appid}")

if __name__ == "__main__":
    main()
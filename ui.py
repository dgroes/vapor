def show_library(games):
    # Mostar datos:
    header = f"{'#':<4} |{'Juego':<30} |{'ID APP':<10} |{'Horas Jugadas':<4}"
    line = len(header)
    print(header)
    print("-" * line)

    for g in games:
        name = (
                g["name"][:26] + "..."
                if len(g["name"]) > 28
                else g["name"]
            )
        print(f"{g["number"]:<4} |{name:<30} |{g["appid"]:<10} |{round(g["mins"] / 60):<4}")


def choose_game(games):
    appid = 0
    
    number_games = len(games)

    while True:
        try:
            number = int(input("¿Que juego deseas juagar? "))
            if number <= number_games and number >= 1:
                break
            else:
                print(f"Por favor, elige un número entre el 1 y {number_games}")
        except ValueError:
            print("[ERROR]: Por favor ingresa solo números enteros.")
    for g in games:
        if g["number"] == int(number):
            appid = int(g["appid"])

    return appid
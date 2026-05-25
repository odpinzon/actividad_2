from rules import (
    station_exists,
    get_trunk,
    get_routes,
    is_transfer
)

from search import bfs


def print_route(path):

    print("\n===== RUTA ENCONTRADA =====\n")

    previous_station = None

    for station in path:

        trunk = get_trunk(station)
        routes = ", ".join(get_routes(station))

        print(f"Estación: {station}")
        print(f"Troncal: {trunk}")
        print(f"Rutas sugeridas: {routes}")

        if previous_station:

            if is_transfer(previous_station, station):
                print(">>> TRANSBORDO DETECTADO <<<")

        print("---------------------------")

        previous_station = station

    print(f"\nTotal de estaciones recorridas: {len(path)}")


def main():

    origin = "Perdomo"
    destination = "Ferias"

    print("\nSISTEMA INTELIGENTE TRANSMILENIO\n")

    print(f"Origen: {origin}")
    print(f"Destino: {destination}")

    if not station_exists(origin):
        print("La estación origen no existe.")
        return

    if not station_exists(destination):
        print("La estación destino no existe.")
        return

    path = bfs(origin, destination)

    if path:
        print_route(path)
    else:
        print("No se encontró una ruta.")


if __name__ == "__main__":
    main()
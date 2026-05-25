from knowledge_base import stations

def station_exists(station):
    return station in stations

def get_connections(station):
    return stations[station]["conexiones"]

def get_trunk(station):
    return stations[station]["troncal"]

def get_routes(station):
    return stations[station]["rutas"]

def is_transfer(previous_station, current_station):
    previous_trunk = get_trunk(previous_station)
    current_trunk = get_trunk(current_station)

    return previous_trunk != current_trunk
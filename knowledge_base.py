# Base de conocimiento del sistema TransMilenio

stations = {
    "Portal Sur": {
        "troncal": "Sur",
        "rutas": ["G43", "H15"],
        "conexiones": ["Perdomo"]
    },

    "Perdomo": {
        "troncal": "Sur",
        "rutas": ["G43", "H15"],
        "conexiones": ["Portal Sur", "Madelena"]
    },

    "Madelena": {
        "troncal": "Sur",
        "rutas": ["G43", "H15"],
        "conexiones": ["Perdomo", "Sevillana"]
    },

    "Sevillana": {
        "troncal": "Sur",
        "rutas": ["G43", "H15"],
        "conexiones": ["Madelena", "Venecia"]
    },

    "Venecia": {
        "troncal": "Sur",
        "rutas": ["G43", "H15"],
        "conexiones": ["Sevillana", "General Santander"]
    },

    "General Santander": {
        "troncal": "NQS Sur",
        "rutas": ["B75", "F23"],
        "conexiones": ["Venecia", "Alqueria"]
    },

    "Alqueria": {
        "troncal": "NQS Sur",
        "rutas": ["B75", "F23"],
        "conexiones": ["General Santander", "Comuneros"]
    },

    "Comuneros": {
        "troncal": "NQS Central",
        "rutas": ["B75", "F23"],
        "conexiones": ["Alqueria", "Santa Isabel"]
    },

    "Santa Isabel": {
        "troncal": "NQS Central",
        "rutas": ["B75", "F23"],
        "conexiones": ["Comuneros", "Ricaurte"]
    },

    "Ricaurte": {
        "troncal": "NQS Central",
        "rutas": ["B75", "F23", "D20"],
        "conexiones": ["Santa Isabel", "CAD"]
    },

    "CAD": {
        "troncal": "NQS Central",
        "rutas": ["D20"],
        "conexiones": ["Ricaurte", "Paloquemao"]
    },

    "Paloquemao": {
        "troncal": "NQS Central",
        "rutas": ["D20"],
        "conexiones": ["CAD", "Carrera 43"]
    },

    "Carrera 43": {
        "troncal": "Calle 80",
        "rutas": ["D20"],
        "conexiones": ["Paloquemao", "Escuela Militar"]
    },

    "Escuela Militar": {
        "troncal": "Calle 80",
        "rutas": ["D20"],
        "conexiones": ["Carrera 43", "Carrera 47"]
    },

    "Carrera 47": {
        "troncal": "Calle 80",
        "rutas": ["D20"],
        "conexiones": ["Escuela Militar", "Ferias"]
    },

    "Ferias": {
        "troncal": "Calle 80",
        "rutas": ["D20"],
        "conexiones": ["Carrera 47"]
    }
}
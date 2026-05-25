# Sistema Inteligente de Rutas TransMilenio

## Descripción

Este proyecto implementa un sistema inteligente basado en conocimiento para encontrar rutas dentro del sistema TransMilenio de Bogotá.

El sistema utiliza:

- Representación del conocimiento
- Reglas lógicas
- Búsqueda heurística BFS
- Inteligencia Artificial simbólica

## Caso de estudio

Ruta desde la estación Perdomo hasta la estación Ferias.

## Estructura del sistema

### Base de conocimiento

La red de estaciones fue representada mediante nodos y conexiones entre estaciones.

### Sistema basado en reglas

El sistema utiliza reglas para:

- Validar estaciones
- Identificar conexiones
- Detectar transbordos
- Inferir cambios de troncal

### Algoritmo de búsqueda

Se implementó Breadth First Search (BFS) para encontrar la ruta más corta.

## Tecnologías

- Python 3.12

## Ejecución

python3 main.py
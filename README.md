# 🕹️ Juego de Columnas (Estilo Columns/Tetris) 🕹️

Este es un clon del clásico juego "Columns" desarrollado en Python utilizando la librería Pygame. El objetivo es alinear tres o más gemas del mismo tipo (horizontal, vertical o diagonalmente) para hacerlas desaparecer, sumar puntos y evitar que el tablero se llene.

## ✨ Características Principales

* **Juego Completo:** Incluye un menú principal, pantalla de juego y pantalla de "Game Over".
* **Gráficos Avanzados:**
    * Fondos animados cargados desde múltiples imágenes.
    * Imágenes de gemas personalizadas.
    * Fuente retro ("Creepster") para la interfaz.
    * Efecto de tablero semitransparente.
* **Audio Inmersivo:**
    * Música de fondo diferente para el menú y el juego.
    * Efectos de sonido para rotar, colocar piezas, hacer coincidencias y "Game Over".
* **Mecánicas de Juego Clásicas:**
    * Coincidencias de 3+ gemas en **horizontal, vertical y diagonal**.
    * Sistema de "gravedad" para que las gemas caigan tras una coincidencia.
    * Sistema de "Combos" (las piezas que caen pueden generar nuevas coincidencias).
    * Vista de "Siguiente Pieza".
    * Sistema de puntuación y cronómetro de tiempo de juego.

## 🎮 Controles

* **Flecha Izquierda**: Mover la pieza a la izquierda.
* **Flecha Derecha**: Mover la pieza a la derecha.
* **Flecha Abajo**: Acelerar la caída de la pieza.
* **Tecla Z**: Rotar las gemas (la gema inferior pasa a la parte superior).

## 🚀 Cómo Jugar (Instalación y Ejecución)

Este proyecto depende de Pygame y de una estructura de carpetas específica para los `assets`.

### 1. Prerrequisitos

Asegúrate de tener **Python 3** instalado. Luego, instala la librería `pygame`:

```bash
pip install pygame

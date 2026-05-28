# Brinco Mineral

Juego de plataformas horizontal de escritorio. Una geoda salta por una cantera, recoge fragmentos y esquiva peligros. El recorrido arranca con un tramo de práctica y continúa con plataformas generadas a partir del alcance de salto.

## Abrir el juego

Con Python 3.12, crea un entorno e instala Pygame. Ejecuta los comandos desde este repositorio.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

| Acción | Control |
|---|---|
| Moverte | Flechas izquierda y derecha o A/D |
| Saltar | Espacio, flecha arriba o W |
| Pausar o reanudar | Esc |
| Elegir y confirmar | Flechas, Tab y Enter, o clic |
| Reintentar tras una caída | R o Enter |

Mantén el salto para ganar altura y suéltalo para acortarlo. En Ajustes puedes cambiar el volumen con las flechas, silenciar y reducir el movimiento decorativo.

El récord personal y los ajustes se guardan en `%LOCALAPPDATA%\Brinco Mineral\progreso.json` en Windows. En otros sistemas se usa `~/.local/share/Brinco Mineral/progreso.json` si `LOCALAPPDATA` no está definido.

Ejecuta `python -m unittest discover -s tests -v` para probar el motor. Consulta [la guía de primera ronda](docs/primera-ronda.md).

## Capturas

- [Inicio](docs/capturas/inicio.png)
- [Partida](docs/capturas/partida.png)
- [Resultados](docs/capturas/resultados.png)

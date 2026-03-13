## Instructions
### Setup
0. Auf dem Aufstellschild die 10 zu einer 20 korrigieren. Upps
1. 24V-30V an Schraubklemme anschließen
2. Arduino an USB port anschließen
3. dependencies installieren: `uv sync`
4. venv aktivieren: `source .venv/bin/activate`
5. Serialport in `config.json` eintragen
6. CLI starten: `python cli.py`

### Würfel konfigurieren
1. GUI starten: `java -jar rubiks.jar`
2. Zustand des Würfels eintragen (rechts Farbe auswählen, dann links Felder anklicken)
3. 'Calculate' drücken. Wenn der Zustand valide ist, erscheint ein Buchstabencode. Diesen kopieren
4. In der CLI `load <kopierter code>` eingeben

## Notes
### Transmission Format
clockwise moves:         UDFBLR
counterclockwise moves:  udfblr
180-deg move: UU DD BB LL RR

All consecutive moves along an axis get combined.

Character string, terminated by '!'.

### Cubestate Format
See https://cube-solver.readthedocs.io/en/latest/cube_solver.html

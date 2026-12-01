# Environment Inspection (2026-12-01)

Inspection only; nothing was installed.

| Item | Finding |
|---|---|
| OS | Windows 11 Home 10.0.26200 |
| Git | 2.55.0.windows.3; user `Tony Zhang`; `core.autocrlf=true`; remote `origin` = project GitHub repo |
| Python | 3.14.7, pip 26.2.1 |
| Python packages present | numpy 2.5.5, scipy 1.18.1, pandas 3.1.1, matplotlib 3.11.2, scikit-learn 1.9.1, jupyter_core 5.9.1, jupyter_client 8.10.0 |
| Not found | pyserial, pytest, notebook/jupyterlab (not checked beyond the list above) |
| GitHub CLI (`gh`) | Not installed; visibility checked via the unauthenticated GitHub REST API |
| Arduino | `arduino-cli` not on PATH. `%LOCALAPPDATA%\Arduino15` exists with only `arduino` and `builtin` packages; **ESP32 board core not installed**. Sketchbook at `Documents\Arduino` (`sketch_button*`, unrelated test sketches) |
| E: drive free space | ~95 GB |

## Notes
- The ESP32 core and `pyserial` will be needed at the firmware phase; ask before installing.
- Arduino sketchbook lives on C:; project firmware must stay under `firmware/` on E:.
- A project-local virtual environment (`.venv/`, ignored) is optional; current global packages already cover `requirements.txt`.

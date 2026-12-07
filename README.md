# IPservidorLocal
Programa ligero escrito en python para ir a las ip local de mi servidor Proxmox
# Matrix LAN Node Launcher

Gestor visual con estética **Matrix** en Python para guardar sitios y servicios de tu red local (`nombre`, `IP` y `puerto`), abrirlos en el navegador con un clic o doble clic y mantener los datos en un archivo JSON preparado para codificar o cifrar en el futuro.

## Características

- **Alta rápida de nodos LAN:** añade nombre, dirección IP y puerto (validación de puerto entre `1` y `65535`).
- **Acceso directo al navegador:** abre `http://<ip>:<puerto>` desde el botón **Ir a dirección** o haciendo doble clic sobre un nodo.
- **Eliminación de entradas:** borra nodos seleccionados con confirmación previa.
- **Persistencia local (`matrix_lan_nodes.json`):** guarda la lista en disco dentro de una estructura con `version` y `"encoded": false` pensada para añadir codificación (`base64`) o cifrado (`cryptography.fernet`) más adelante.
- **Interfaz estilo Matrix:** fondo oscuro y tipografía monoespaciada en tonos verdes (`#00FF41`).
## Capturas de pantalla

![Primera captura](Captura%20de%20pantalla_20261207_141105.png)

![Segunda captura](Captura%20de%20pantalla_20261207_141245.png)
## Requisitos

- **Python 3** (compatible con la versión con `tkinter` o la alternativa con `PySide6`).
- Si usas la versión con `tkinter`: soporte Tcl/Tk instalado en el sistema (`python3-tkinter` / `python3-tk` según la distribución).
- Si usas la versión con `PySide6`:
  ```bash
  pip install PySide6

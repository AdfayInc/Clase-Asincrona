Edita mi archivo ToDoList.ui (Qt Designer + PyQt5; se carga con uic.loadUi("ToDoList.ui", self) desde la carpeta del proyecto). Quiero un estilo de "cristal esmerilado" oscuro sobre un fondo de helechos, aplicado como propiedad styleSheet del MainWindow.

REGLAS
- No cambies la estructura de layouts, spacers, textos ni nombres de widgets (editTarea, btnAgregar, btnActualizar, lstTareas, btnEliminar). No agregues widgets.
- Lo único que cambia fuera del styleSheet es el ancho: de 360 a 380 en los 6 lugares donde aparece (geometry, minimumSize y maximumSize del MainWindow; minimumSize y maximumSize del centralwidget; geometry del menubar). El alto se queda en 588.
- Motivo: en el layout original el contenido queda con 20 px a la izquierda y 0 px a la derecha. Con 380 de ancho y margin-right: 20px (en QSS) sobre btnActualizar, lstTareas y btnEliminar, los elementos quedan en las mismas coordenadas y aparece un margen derecho de 20 px.
- Verifica el resultado renderizando la ventana con QT_QPA_PLATFORM=offscreen y window.grab(), con algunas tareas de ejemplo.

1. FONDO -> img/fondo_helechos.jpg
- Foto de Pexels "Close-up of Fern Leaves" de Misho Chachanidze:
  https://images.pexels.com/photos/8551297/pexels-photo-8551297.jpeg?auto=compress&cs=tinysrgb&w=1400
- Procésala a 760x1176 (2x de 380x588), oscurecida con un tinte verde profundo:
  magick helechos.jpg -resize 760x1176^ -gravity center -extent 760x1176 -modulate 78,105 \( -size 760x1176 gradient:'rgba(6,20,13,0.40)'-'rgba(5,14,10,0.66)' \) -compose over -composite -strip -quality 88 img/fondo_helechos.jpg
- QSS: QMainWindow#MainWindow { border-image: url(img/fondo_helechos.jpg) 0 0 0 0 stretch stretch; }

2. EFECTO ESMERILADO (QSS no tiene blur, así que hay que "hornearlo" en imágenes)
- Con el QSS ya aplicado, mide la posición real de cada widget en coordenadas de la ventana (widget.mapTo(ventana, QPoint(0,0))). Usa el área visible, sin el margin-right. Deberían salir aprox.:
  editTarea x=20 y=10 149x36 | btnAgregar x=175 y=11 82x34 | btnActualizar x=263 y=11 97x34 | lstTareas x=20 y=62 340x428 | btnEliminar x=20 y=496 340x34
- Difumina el fondo completo (magick img/fondo_helechos.jpg -blur 0x22). Para cada widget:
  - recorta en coordenadas 2x (x*2, y*2) un área de (w*2+24)x(h*2+24); son 12 px de holgura (a 1x) a la derecha y abajo;
  - aplica -modulate 100,80;
  - compón encima un degradado vertical blanco gradient:'rgba(255,255,255,0.13)'-'rgba(255,255,255,0.08)';
  - redimensiona a la mitad exacta.
- lstTareas -> img/vidrio_lista.jpg y editTarea -> img/vidrio_texto.jpg (JPG opaco, calidad 92).
- Botones -> img/vidrio_agregar.png, img/vidrio_actualizar.png, img/vidrio_eliminar.png (PNG con alfa al 78%: -alpha set -channel A -evaluate set 78% +channel).
- En cada uno de esos widgets: background-image: url(...); background-repeat: no-repeat; background-position: top left; background-origin: border; background-clip: border. En la lista, además, background-attachment: fixed.

3. STYLESHEET
Global:
- * { font-family: "Poppins", "Adwaita Sans", "Inter", "Segoe UI", "Helvetica Neue", sans-serif; font-size: 10pt; color: #ffffff; }
- centralwidget, QMenuBar (y ::item) y QStatusBar (y ::item): transparentes y sin borde. Texto de la barra de estado: rgba(255,255,255,160).
- Oculta el agarre de redimensión: QSizeGrip { image: none; width: 0px; height: 0px; }

editTarea:
- Fondo rgba(255,255,255,24) + vidrio_texto.jpg; borde 1px rgba(255,255,255,40); radio 8px; padding 7px 10px.
- Selección: rgba(242,201,76,190) con texto #1d1604.
- Hover: borde rgba(255,255,255,80). Focus: borde rgba(242,201,76,210) (dorado).

QPushButton (base):
- Texto blanco, font-weight 600, fondo rgba(255,255,255,26), borde 1px rgba(255,255,255,36), radio 8px, padding 7px 12px.
- Hover: fondo rgba(255,255,255,40), borde rgba(255,255,255,70).
- Pressed: fondo rgba(255,255,255,14), borde rgba(255,255,255,50), padding-top 8px, padding-bottom 6px.
- Disabled: texto rgba(255,255,255,90).

Botones de color (solo el contorno lleva color; el interior es el mismo cristal de la lista):
- Los tres: background-color rgb(45,51,49) (el promedio del recorte, para que en reposo se vean igual que la lista), border-width 2px, border-style solid, padding 6px 11px (1 px menos que la base para compensar el borde de 2px y que midan lo mismo).
- Los tres al presionar: padding-top 7px, padding-bottom 5px.
- btnAgregar (verde): borde #34d27f. Hover: fondo #34d27f, borde #7debb0. Pressed: fondo rgb(16,84,50).
- btnActualizar (azul): borde #4c9bff. Hover: fondo #4c9bff, borde #95c4ff. Pressed: fondo rgb(20,56,110).
- btnEliminar (rojo): borde #ff5a5a. Hover: fondo #ff5a5a, borde #ff9a9a. Pressed: fondo rgb(110,24,26).
  Como el PNG al 78% va encima del color, en hover solo se ve un 22% del color: un brillo suave.

lstTareas (tarjeta de cristal):
- Texto #e9ecf2; fondo rgba(255,255,255,24) + vidrio_lista.jpg; borde 1px rgba(255,255,255,34); radio 12px; padding 8px; outline none.
- ::item: fondo transparente, sin borde excepto border-left 3px solid transparent, radio 6px, padding 8px 10px, margin 1px 0px.
- ::item:hover: fondo rgba(255,255,255,16).
- ::item:selected: texto #ffffff, fondo rgba(255,255,255,38), border-left 3px solid #f2c94c (franja dorada).

Scrollbars:
- Fondo transparente, 7px de grosor (vertical: margin 8px 1px 8px 0px; horizontal: margin 0px 8px 1px 8px).
- Handle: rgba(255,255,255,60), radio 3px, mínimo 28px; hover #f2c94c.
- Sin flechas (add-line/sub-line de 0px) y add-page/sub-page sin fondo.

Tooltip: fondo #1c2a22, borde 1px rgba(255,255,255,60), padding 5px 8px.
QMessageBox: fondo #17241c, QLabel blanco, botones con min-width 72px.

Margen simétrico: QPushButton#btnActualizar, QListWidget#lstTareas, QPushButton#btnEliminar { margin-right: 20px; }

Al inicio del QSS, deja un comentario con la tabla de coordenadas de cada recorte y la nota de que hay que regenerarlos si se cambia el fondo o se mueve o redimensiona un widget.

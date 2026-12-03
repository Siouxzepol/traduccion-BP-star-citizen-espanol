# Star Citizen — traducción + BP al español de España

Traducción comunitaria no oficial para Star Citizen. El mismo paquete incluye los archivos para las instalaciones `LIVE` y `PTU`; cada una utiliza su propia carpeta de localización `spanish_(spain)`.

## Compatibilidad y versión de la traducción

**LIVE 4.10.3 · PTU 5.0 · Traducción: v1.0.56** — Actualizado el 03/12/2026. [Descargar el parche](https://github.com/Siouxzepol/traduccion-BP-star-citizen-espanol/releases/latest/download/Traduccion_SC_es-ES_LIVE.zip).

LIVE y PTU ya no comparten exactamente el mismo catálogo: el ZIP instala una variante comprobada para cada rama. El archivo [`global-live.ini`](global-live.ini) corresponde a LIVE 4.10.201.48085 y [`global.ini`](global.ini) a PTU 5.0.203.36261.

La profesión `salvage` se denomina **chatarrería**; el proceso y sus herramientas usan **desguace**, y el material recuperado se denomina **chatarra** cuando corresponde. Las habitaciones, puertas, ascensores, cubiertas y demás interacciones interiores de las naves se muestran en español. Los puertos de atraque se abrevian como **Puerto Dock 01–20** para evitar recortes en sus paneles estrechos. Solo el HUD, los MFD y los mandos compactos visibles mientras se pilota se conservan en inglés.

En la vestimenta, `Undersuit` y `Undersuits` se conservan en inglés. Las piezas y ranuras corporales usan los nombres cortos **Casco**, **Pecho**, **Brazos**, **Piernas** y **Manos** para evitar recortes en la interfaz. Los ajustes de manga de los monos de trabajo se denominan **puños ajustables** para distinguirlos de la armadura.

Los grados de material de construcción se conservan en inglés para no confundir `Construction Rubble`, `Construction Pieces` y `Construction Salvage` entre sí ni con el producto refinado `Construction Materials`.

La localización añade `[BP]` cuando todas las variantes que comparten un título conceden planos y `[BP?]` cuando solo algunas variantes pueden concederlos. El marcador `[REP n]` se añade únicamente cuando la cantidad de reputación es inequívoca para todas las variantes. También se detallan la reputación y los posibles planos en las descripciones que pueden asociarse sin ambigüedad. Los planos pueden ser aleatorios y no se garantiza que se entreguen todos. El número de versión se incrementará con cada nueva publicación del parche.

## Instalación sencilla (LIVE y PTU)

1. Cierra Star Citizen.
2. Descarga el [paquete ZIP de la última versión](https://github.com/Siouxzepol/traduccion-BP-star-citizen-espanol/releases/latest/download/Traduccion_SC_es-ES_LIVE.zip).
3. Extrae su contenido en la carpeta raíz de Star Citizen, la que contiene las carpetas `LIVE` y `PTU` (por ejemplo, `C:\\Program Files\\Roberts Space Industries\\StarCitizen\\`).
4. Si Windows pregunta si quieres reemplazar archivos, confirma después de guardar una copia del archivo anterior.
5. Inicia el juego y selecciona español de España.

El ZIP ya incluye ambas rutas:

```text
LIVE/data/Localization/spanish_(spain)/global.ini
PTU/data/Localization/spanish_(spain)/global.ini
```

No extraigas el ZIP dentro de `LIVE` ni de `PTU`, porque se duplicaría la carpeta. Al extraerlo en la raíz de Star Citizen, se instalará automáticamente el archivo correspondiente a cada versión. Si solo tienes instalada una de las dos versiones, la otra carpeta no afecta al juego.

## Instalación manual

Si prefieres no usar el ZIP, guarda antes una copia del archivo anterior y usa la variante correspondiente:

```text
global-live.ini → LIVE/data/Localization/spanish_(spain)/global.ini
global.ini      → PTU/data/Localization/spanish_(spain)/global.ini
```

Las actualizaciones del juego pueden sobrescribir el archivo o añadir cadenas nuevas; revisa este repositorio después de cada actualización.

## Datos de misiones

Los títulos de misión incluyen `[BP]` si todas las variantes identificadas ofrecen planos y `[REP n]` si todas comparten la misma recompensa de reputación de facción. Las descripciones de ciertas misiones incluyen más detalles de sus recompensas. Los planos de un grupo pueden ser aleatorios; no se garantiza que se entreguen todos. Los catálogos independientes de [PTU](datos/misiones_reputacion_planos.json) y [LIVE](datos/misiones_reputacion_planos_live.json), junto con el [catálogo de componentes de nave](datos/componentes_nave.json), sirven también como referencias complementarias. Consulta [cómo leer y actualizar los catálogos](datos/README.md).

## Comprobación de minerales

Los nombres de los minerales se mantienen en inglés para coincidir con las guías y los terminales del juego. Antes de publicar cambios en `global.ini`, ejecuta `python herramientas/verificar_minerales.py`. La comprobación detecta nombres incorrectos o cruzados en los 26 minerales minables y en los subtipos que usa el gestor de carga.

## Comprobación de refinerías

Los nueve métodos conservan sus nombres originales en inglés. Sus combinaciones de velocidad, coste y rendimiento están contrastadas con pedidos equivalentes dentro del juego y documentadas en la [tabla de verificación](datos/verificacion_metodos_refinado.md). Antes de publicar, ejecuta `python herramientas/verificar_refineria.py` para impedir que los rótulos vuelvan a cruzarse.

## Comprobación de ubicaciones

Los nombres propios de sistemas, estaciones, instalaciones, asentamientos, concesiones mineras, circuitos, puntos de salto y destinos de tránsito se conservan en inglés, igual que los minerales. Ejecuta `python herramientas/verificar_ubicaciones.py RUTA_GLOBAL_INGLES RUTA_GLOBAL_ES` para comprobar que las 1.002 ubicaciones protegidas de LIVE o las 2.419 de PTU coinciden exactamente con el original.

## Criterios para las publicaciones

Las notas de cada release deben describir los cambios en pasado mediante participios como `Corregido`, `Añadida` o `Actualizado`. También deben terminar siempre con este bloque exacto:

```markdown
Únete al Discord de la comunidad: [https://discord.gg/FQTpFjN](https://discord.gg/FQTpFjN)\
Asiste a los directo aquí: [https://www.twitch.tv/norrisplay](https://www.twitch.tv/norrisplay)  
```

## Créditos

Autor y responsable de la traducción: **Sioux_Atreides**  
Clan: **La Colmena**

Este proyecto es comunitario y no está afiliado a Cloud Imperium Games ni a Roberts Space Industries. Star Citizen y sus marcas pertenecen a sus respectivos titulares.

## Comunidad

- [Discord de La Colmena](https://discord.gg/FQTpFjN)
- [Twitch de Norrisplay](https://www.twitch.tv/norrisplay)

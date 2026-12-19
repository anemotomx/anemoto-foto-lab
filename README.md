# Anemoto Foto Lab
**Canon EOS 6D original · Firmware 1.1.6 · Versión experimental 0.7**

Escoge una película en Live View y guarda el JPEG directamente en la cámara. Las 18 recetas combinan estilos de imagen de Canon, contraste, nitidez, color y balance de blancos. Son interpretaciones de película. Puedes disparar también con el visor óptico tras aplicar la receta.

[Descargar módulo 0.7](Anemoto-07-modulo.zip?raw=true) · [Ver controles](ANEMOTO.md) · [Verificar descarga](SHA256SUMS)

> Solo para EOS 6D de primera generación con 1.1.6 y la base de M-Film indicada abajo. Incompatible con 6D Mark II. Software independiente de Canon, sin garantía. Puede provocar bloqueos, pérdida de datos o daños. Usa una tarjeta de prueba y batería cargada. La navegación y la restauración de perfiles de la 0.7 se han probado con servicios simulados y aún requieren validación en cámara.

## Preparar la tarjeta

1. Comprueba el modelo y la versión en el menú de Canon. Si difieren, detente. Haz una copia de tus fotos. El ZIP de Anemoto contiene solo el módulo y documentación.
2. Si ya tienes Anemoto 0.6 funcionando, pasa al punto 3. Para empezar desde cero, consigue [M-Film 0.2.8 para 6D 1.1.6](https://github.com/HNGSeries/mfilm-canon-film-simulation/releases/download/v0.2.8/mfilm-6d-116-0.2.8.zip) y sigue las [instrucciones del proyecto original](https://github.com/HNGSeries/mfilm-canon-film-simulation/releases/tag/v0.2.8). Esa instalación modifica la marca de arranque de la cámara y la tarjeta. Verifica que funciona antes de continuar. El SHA-256 de la base es `edc49df8d13d9d0f56963b1c11e97254efd683c6ed1d30ed4597ace8974c1130`.
3. Apaga la cámara y espera a que termine la actividad de la tarjeta. Con un lector, guarda una copia del archivo original `ML/modules/filmos.mo` en tu computadora. Comprueba la descarga con `Get-FileHash .\Anemoto-07-modulo.zip` y compara con SHA256SUMS. Extrae el ZIP y sustituye únicamente ese archivo. Conserva el resto de la tarjeta y expúlsala de forma segura. Para este cambio de módulo no ejecutes ninguna actualización de firmware.
4. Enciende en foto, Av y JPEG L fina. Si Live View no se activa, pulsa START/STOP. Desde disparo abre el catálogo con la papelera, activa Film keys con INFO y elige un rollo con SET. Prueba una foto y revisa los valores. El perfil automático puede cambiar ajustes persistentes de Canon.
5. Para revertir, restaura el módulo que guardaste y revisa el ISO, estilo y balance de blancos. Restaurar el módulo conserva la instalación de Magic Lantern. Nunca dejes una tarjeta de arranque sin su autoexec.bin.

## En Live View

| Botón | Acción |
|---|---|
| ▲ | Entra en Film y solicita salir del perfil automático activo |
| ◀ / ▶ o rueda trasera | Cambia de receta dentro de Film |
| SET / MENU | Confirma / recupera la película de entrada |
| ▼ y SET | Selecciona y confirma Outdoor, Indoor o Night |
| Papelera desde disparo | Abre el catálogo de rollos |

Fuera del selector, en Av, el dial superior ajusta la apertura y el trasero la compensación de exposición. Consulta las [limitaciones y perfiles](ANEMOTO.md). Si reportas un fallo incluye modelo, firmware, modo y pasos para repetirlo. Evita publicar volcados de memoria, datos personales o fotos con ubicación.

## Fuentes y compilación

Modificación de [M-Film de HNGSeries](https://github.com/HNGSeries/mfilm-canon-film-simulation/tree/192ef5792a28b6432b86a1d74d4fe9de96969c9e) para JPEG en la 6D. Código GPL v2 según [LICENSE](LICENSE). Se conservan los [créditos y licencias de terceros](THIRD_PARTY.md). Las marcas pertenecen a sus titulares.

En Windows coloca este árbol como `mfilm` dentro de una carpeta de trabajo. Junto a él coloca la base 0.2.8 extraída en `base`, [Magic Lantern](https://github.com/reticulatedpines/magiclantern_simplified/tree/ed3e7c0dfacfdeaf3349dee73edf9e3621217462) en `magiclantern_simplified-ed3e7c0dfacfdeaf3349dee73edf9e3621217462` y Arm GNU Toolchain 13.2.Rel1 para Windows en `arm-gnu-toolchain-13.2.Rel1-mingw-w64-i686-arm-none-eabi`. Desde esa carpeta ejecuta `python mfilm/build_windows_6d.py`. La salida es `module07/filmos.mo`. El identificador interno heredado A0.4 se conserva para reproducir la compilación 0.7. Para la prueba de recetas instala Node y Zig y ejecuta `python mfilm/test_anemoto.py RUTA_A_ZIG`. El exportador opcional recetas_xmp.py requiere Pillow e infiere coincidencias de ajustes.

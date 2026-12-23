# Notas técnicas

## Construir
1. Copia tu ROM japonesa Rev 1 en `rom/`.
2. Instala Python 3 y `binutils-arm-none-eabi`.
3. Ejecuta `./construir.sh`. Extrae los textos japoneses en `build/`, inserta el guion y crea el parche.

## Formato de los textos
- 16 bits por carácter, en `0x11000-0x21C00`, con punteros absolutos.
- `FFFF` fin, `FFFE` salto, `80xx` X en píxeles, `81xx` Y, `82xx` variable, `83xx` color.
- Las variables ocupan 36 bytes en RAM: 15 letras como máximo.

## Fuentes (1 bit por píxel)
| Fuente | Dirección |
|:--|:--|
| 8×8 | `0x31580` |
| 8×8 estrecha | `0x32B78` |
| 10×10 (20 bytes por letra) | `0x34170` |
| 10×10 estrecha | `0x3785C` |

## Código
- Pintado de letras: `0x3CE10`. Ancho variable enganchado en `0x3CEDE`, `0x3CEE2`, `0x3CEF4` y `0x3CEF8`.
- Rutinas nuevas en `0x3A0000`; anchos en `0x3A0100` y `0x3A0500`.
- Nombres largos (`tools/nombres.s`) en `0x3A0900`: en RAM viajan como `{2FF0, id, FFFF}`, con la tabla por id en `0x3A1000`.
- Textos nuevos desde `0x3A3000`.

## Guion (`guion/*.txt`)
`id=texto`. `/` es salto de línea, `\` es una barra y `_` al principio es el hueco del cursor.

## Pendiente
- Textos 1300-2040 y el 695 (bestiario).
- Tildes y ñ al escribir nombres, y tildes en las fuentes estrechas.
- Imágenes de la intro.

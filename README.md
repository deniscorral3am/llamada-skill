# Llamada · skill de Claude Code

«Esta llamada la tenía cerrada y se me ha ido.»

Le pasas a Claude una llamada de venta (la transcripción, el vídeo o el enlace de Fathom) y te dice:

1. **El minuto exacto donde se perdió la venta**, con tu frase y la del cliente.
2. **Los momentos en rojo**: precio antes del dolor, objeción mal tratada, señal de compra ignorada, monólogos…
3. **El lenguaje corporal** en los momentos clave, si hay vídeo.
4. **Lo que tendrías que haber preguntado**, en el punto concreto de la llamada.
5. **La siguiente acción**, con fecha y el mensaje listo para mandar.
6. **Nota por fases** y cuánto hablaste tú.

Con varias llamadas, saca los fallos que más se repiten en cada closer y un ejercicio para la semana.

Sale de analizar más de 1.000 llamadas de venta en Sell Your AI.
Hecha por [Denis Corral · Sell Your AI](https://sellyourai.io).

## Qué necesitas
- [Claude Code](https://claude.com/claude-code)
- Para el lenguaje corporal: `ffmpeg` (`brew install ffmpeg` en Mac) y Python 3 (solo librería estándar)
- Opcional: Whisper en local para transcribir vídeos que no traen transcripción

## Instalación
```bash
git clone https://github.com/deniscorral3am/llamada-skill.git ~/.claude/skills/llamada
```
Si no usas git: descarga el zip (botón verde «Code» → «Download ZIP») y deja la carpeta en `~/.claude/skills/llamada`.

## Uso
En Claude Code escribe `/llamada` y pásale la llamada:
«Analiza esta llamada: ~/Descargas/llamada-clinica.mp4. Vendo recepción y seguimiento con IA a clínicas, 1.500 €/mes.
Acabó en "lo pensamos".»

Todo se guarda en `~/Desktop/Llamadas/<fecha>-<cliente>/` (transcripción, fotogramas e `informe.md`).

¿Sin Claude Code? Tienes el prompt para pegar en Claude en [`PROMPT.md`](PROMPT.md).

Hay un ejemplo inventado en [`ejemplo/`](ejemplo/): una transcripción corta y el informe que sale.

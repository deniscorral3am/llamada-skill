---
name: llamada
description: Analiza una llamada de venta (transcripción, vídeo o enlace de Fathom) y te dice en qué minuto se perdió la venta, qué pasó con el lenguaje corporal si hay vídeo, qué tendrías que haber preguntado y cuál es la siguiente acción, con el mensaje listo para mandar. También compara varias llamadas de un mismo closer para sacar sus fallos repetidos. Úsala cuando digan /llamada, «comenta LLAMADA», «analiza esta llamada», «por qué no cerré», «revisa la llamada de venta», «en qué fallé» o peguen una transcripción o un vídeo de una llamada comercial.
---

# Llamada · Claude analiza tus llamadas de venta

Le pasas una llamada de venta y te devuelve un informe con:

1. **El minuto donde se perdió la venta**, con la frase exacta tuya y la del cliente.
2. **Los momentos en rojo**: precio antes de tiempo, objeción mal tratada, monólogo, señal de compra ignorada…
3. **Lenguaje corporal**, solo si hay vídeo, en los momentos clave.
4. **Lo que tendrías que haber preguntado**, en ese punto concreto de la llamada.
5. **La siguiente acción**: una sola, con fecha y el mensaje escrito.
6. **Nota por fases** para ver dónde se te va la llamada.

Habla en castellano de España, directo y sin rodeos. El objetivo es que el que vende mejore en la siguiente llamada,
no que se sienta bien.

## Reglas que no se rompen

- **Nada inventado.** Cada cosa que digas lleva su minuto y la cita literal. Si la transcripción no tiene tiempos,
  usa la posición aproximada («al 60 % de la llamada») y dilo.
- **Lenguaje corporal solo con vídeo y solo lo que se ve** (mira el móvil, se echa hacia atrás, cruza los brazos,
  deja de asentir, sonríe). Nunca leas la mente: «se echa hacia atrás justo al oír el precio» sí; «está enfadado» no.
  Avisa de que es una lectura orientativa: la cámara corta medio cuerpo y cada persona es distinta.
- **No juzgues al cliente.** Lo que se analiza es lo que hizo el que vende y lo que podía controlar.
- **Ninguna cifra que no salga de la llamada.** Si el cliente no dijo cuánto pierde, el fallo es no haberlo preguntado.
- **El mensaje de seguimiento** nunca pide perdón ni dice «no quiero molestarte». Corto, con algo de valor y una
  pregunta fácil de contestar.

## Paso 1. Qué te pasan

Acepta cualquiera de estas cosas:

| Te pasan | Qué haces |
|---|---|
| Transcripción (.txt, .srt, .vtt, .md, .docx copiado) | La lees tal cual |
| Enlace de Fathom | Si tienes la herramienta de Fathom conectada, saca la transcripción con tiempos. Si no, pide que la copien («Copy transcript») |
| Vídeo (.mp4, .mov, .webm) | Busca primero si hay transcripción. Si no, mira si hay Whisper instalado (`which whisper mlx_whisper faster-whisper`) y transcribe en local. Si no hay nada, pide la transcripción a quien te la pasa (Fathom, Zoom, Meet y tl;dv la exportan) |
| Solo audio | Igual que el vídeo, sin la parte de lenguaje corporal |
| Varias llamadas | Analiza cada una y después haz el **modo equipo** (paso 7) |

Pregunta solo lo que falte y solo una vez:
- Qué vende y a qué precio (si no sale en la llamada).
- Quién es quién en la transcripción (si los hablantes no tienen nombre).
- Cómo acabó: cerrada, «lo pienso», no, o segunda llamada.

## Paso 2. Prepara la llamada

1. Pasa la transcripción a líneas `[mm:ss] Nombre: texto`. Guarda el resultado en
   `~/Desktop/Llamadas/<AAAA-MM-DD>-<cliente>/transcripcion.txt`.
2. Calcula cuánto habla cada uno (por número de palabras). Si el que vende pasa del 60 %, es un momento en rojo.
3. Marca las fases con su minuto de inicio:
   **apertura → descubrimiento → dolor → cuánto le cuesta → solución → precio → objeciones → cierre**.
   Si una fase no aparece, apúntalo: muchas veces la venta se pierde por la fase que falta.

## Paso 3. Los momentos en rojo

Recorre la llamada buscando estos fallos. Cada uno con minuto y cita:

- **Precio antes del dolor**: dice el precio antes de que el cliente haya contado cuánto le cuesta el problema.
- **Dolor sin número**: el cliente cuenta un problema y nadie pregunta cuánto le cuesta al mes.
- **Monólogo**: más de 2 minutos seguidos hablando el que vende.
- **Objeción tapada**: responde a una objeción sin preguntar qué hay detrás («es caro» → «¿caro comparado con qué?»).
- **Señal de compra ignorada**: el cliente pregunta por plazos, permanencia, cómo se empieza o forma de pago, y el
  que vende sigue explicando en vez de cerrar.
- **Rebaja sin que la pidan**: baja el precio o regala cosas sin que el cliente lo haya pedido.
- **Decisor ausente**: decide otra persona (socio, pareja, gerente) y no se preguntó al principio ni se le metió en la llamada.
- **Promesas o cifras inventadas**: casos, resultados o experiencia que no se pueden demostrar.
- **Cierre sin paso siguiente**: la llamada acaba sin fecha, sin hora y sin compromiso concreto.
- **Aceptar el marco del cliente**: «mándamelo por correo y lo vemos» sin intentar cerrar la decisión en la llamada.

## Paso 4. El minuto donde se perdió la venta

Elige **un solo momento**: aquel a partir del cual la venta deja de ser probable. Suele ser el primer fallo grave
que el cliente nota (su tono cambia, sus respuestas se acortan, empieza a buscar la salida).

Escríbelo así:

```
⏱ 14:32 · Aquí se perdió
Tú: «…» (cita literal)
Cliente: «…» (cita literal)
Por qué: una o dos frases.
Lo que tenías que haber dicho: la frase exacta, con la voz del que vende.
```

Si de verdad no hay un momento claro (por ejemplo, el lead no tenía dolor desde el minuto uno), dilo: «esta venta
no se perdió en la llamada, se perdió antes: el lead no tenía el problema».

## Paso 5. Lenguaje corporal (solo con vídeo)

1. Saca fotogramas con el script de la skill:
   ```bash
   python3 ~/.claude/skills/llamada/motor/fotogramas.py llamada.mp4 \
     --salida ~/Desktop/Llamadas/<carpeta>/fotogramas --cada 60 --en 14:32,18:05,22:40
   ```
   En `--en` pon los minutos clave que has encontrado: el del paso 4, el precio, la objeción principal y el cierre.
   Saca 3 fotogramas alrededor de cada uno (antes, en el momento y después) para ver la reacción.
2. Mira los fotogramas (con visión) y describe solo lo que se ve, comparando con el resto de la llamada:
   postura, mirada, manos, si deja de asentir, si mira otra pantalla o el móvil, si sonríe o se tensa.
3. Haz lo mismo con el que vende: ¿mira a cámara?, ¿lee?, ¿se acelera al decir el precio?
4. Máximo 5 observaciones, cada una con su minuto. Si no ves nada relevante, dilo.

Si no hay ffmpeg: `brew install ffmpeg` (Mac) o `sudo apt install ffmpeg` (Linux).

## Paso 6. El informe

Guarda `~/Desktop/Llamadas/<carpeta>/informe.md` con esta estructura y enséñalo en el chat:

```
# Llamada con <cliente> · <fecha> · <resultado>

## En una frase
Por qué no se cerró (o por qué sí), sin rodeos.

## ⏱ El minuto donde se perdió la venta
(bloque del paso 4)

## Los momentos en rojo
- 06:10 · Precio antes del dolor · «…» → qué hacer en su lugar
- …

## Lenguaje corporal (si hay vídeo)
- 14:35 · …

## Lo que tenías que haber preguntado
5-8 preguntas, cada una con el minuto donde tocaba hacerla. Ejemplos de tipo:
- ¿Cuántas llamadas o mensajes os entran al mes y cuántos se quedan sin contestar?
- ¿Cuánto os deja de media un cliente?
- Si esto sigue igual 6 meses, ¿qué pasa?
- Además de ti, ¿quién más tiene que dar el sí?
- ¿Qué tendría que pasar para que empezáramos esta semana?
(Adáptalas a lo que dijo el cliente; nunca genéricas si la llamada da para más.)

## Nota por fases (0-10)
| Fase | Nota | Por qué |
Apertura, descubrimiento, dolor, cuánto le cuesta, solución, precio, objeciones, cierre.
Y el reparto de palabras: tú X % · cliente Y %.

## Siguiente acción
Una sola: qué, cuándo (fecha y hora) y por dónde.
El mensaje escrito, listo para copiar, con el tono del que vende.

## Para la próxima llamada
Los 3 cambios que más impacto tendrían, en orden.
```

## Paso 7. Modo equipo (varias llamadas)

Cuando te pasen varias llamadas del mismo closer o de todo el equipo:

1. Analiza cada una con los pasos 2-6 (si son muchas, en paralelo con subagentes, una llamada por agente).
2. Haz `~/Desktop/Llamadas/resumen-<AAAA-MM-DD>.md` con:
   - Los 3 fallos que más se repiten, con cuántas veces aparecen y un ejemplo con minuto de cada uno.
   - El minuto medio en el que se dice el precio y si va antes o después del dolor.
   - Reparto de palabras medio.
   - Qué hace distinto en las que cierra frente a las que no.
   - Un ejercicio de role play para la semana que ataque el fallo número 1.

## Si algo falla

- **Transcripción sin hablantes**: deduce quién es quién por el contenido y confírmalo con una sola pregunta.
- **Transcripción muy mala** (palabras sin sentido): avisa de qué tramos no se pueden analizar y no los uses.
- **Llamada de más de 90 minutos**: trocea por fases y analiza cada trozo; el informe sigue siendo uno.
- **No hay vídeo**: omite el paso 5 y dilo en el informe.

# Nexo (nombre provisional)

Interfaz de chat de Lorenzo Giamborino · [@lologiambo](https://www.instagram.com/lologiambo/). Nexo es una aplicación independiente; no es Gemini ni está afiliada a Google. El modelo Qwen es obra del equipo Qwen; no fue creado por el autor de la interfaz.

## Estado real

- Interfaz adaptable y conversaciones guardadas en el navegador del dispositivo (no hay sincronización, ni protección de cuenta). Al borrar los datos del navegador se pierde el historial.
- Qwen3.6-35B-A3B es el modelo **objetivo** para ejecución local mediante Ollama. No está conectado ni instalado en GitHub Pages, que solo publica la interfaz estática. Hasta que exista un servidor de inferencia la web no genera respuestas.
- No está configurado el inicio de sesión con Google. Imágenes, búsqueda web, voz y agentes no están implementados. No hay equivalencia funcional con Gemini.
- `server.py` es para desarrollo **local exclusivamente**: no tiene autenticación, protección multiusuario, cuota ni controles de producción. No exponerlo en internet. En local sirve la interfaz y llama a Ollama en 127.0.0.1; necesita Ollama y el modelo descargado. Un modelo con 35B parámetros sigue requiriendo mucha memoria aunque use 3B por token. No se descargan modelos automáticamente.
- No colocar claves ni secretos en la interfaz pública, el código, ni `localStorage`. Para desplegar inferencia pública se necesita backend protegido, autenticación, limitación de uso y presupuesto para cómputo.

## Desarrollo local (solo para una persona)

Instalar Ollama y el modelo `qwen3.6:35b-a3b` en una computadora compatible. Con Ollama abierto, ejecutar `python3 server.py` y abrir `http://127.0.0.1:8765/`. Consultar licencia y requisitos en [Qwen](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) y [Ollama](https://ollama.com/library/qwen3.6:35b-a3b). La aplicación y el modelo son proyectos distintos.

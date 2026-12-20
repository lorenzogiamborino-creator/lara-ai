# Lara

Lara es una aplicación de chat creada por Lorenzo Giamborino — [@lologiambo](https://www.instagram.com/lologiambo/). Corre modelos en el navegador mediante [WebLLM](https://github.com/mlc-ai/web-llm) (Apache 2.0). El modelo configurado es [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) (Apache 2.0), en formato distribuido por MLC. El mérito del motor y del modelo pertenece a sus respectivos autores.

## Estado

- Interfaz negra de vidrio y chat local.
- Precisa un navegador con WebGPU, memoria disponible, conexión inicial y descarga del modelo. La calidad de un modelo pequeño es limitada y puede equivocarse. No tiene búsqueda web.
- Los mensajes y el historial permanecen en la sesión del navegador y se pierden al recargar. Se descargan recursos desde terceros (jsDelivr y Hugging Face/MLC).
- **El acceso con Google todavía no está configurado**. No se deben considerar cuentas, sincronización, seguridad de cuentas o almacenamiento como funciones habilitadas.
- La ejecución real depende de la compatibilidad WebGPU del dispositivo; se debe verificar en uno compatible antes de considerarla probada.

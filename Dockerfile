# Imagen base
FROM python:3.11-slim

# Setea el directorio de trabajo
WORKDIR /app

# Copia los archivos necesarios
COPY requirements.txt .
COPY . .

# Instala dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Expone el puerto por default (Railway lo ignora pero ayuda en local)
EXPOSE 8000

# Comando para arrancar el servidor en modo producción
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]

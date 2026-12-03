# Imagen base oficial de Python
FROM python:3.14-slim

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias primero (aprovecha la caché de Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código de la aplicación
COPY . .

# Exponer el puerto en el que corre Flask
EXPOSE 5000

# Ejecutar la aplicación escuchando en todas las interfaces (0.0.0.0)
CMD ["python", "-m", "flask", "run", "--host=0.0.0.0", "--port=5000"]
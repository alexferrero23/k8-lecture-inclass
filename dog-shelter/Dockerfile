# Descargo la imagen de python. 3 14 de docker hub
FROM python:3.14-slim

# Establezco el directorio de trabajo dentro del contenedor
WORKDIR /src

# Copio el fichero de dependencias dentro del contenedor
COPY requirements.txt .

# Instalo dependencias
RUN pip install -r requirements.txt

# Copio le resto de ficheros dentro del contenedor
COPY . .

CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
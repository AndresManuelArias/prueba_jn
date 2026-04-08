
# 1. Crear el entorno virtual (usualmente llamado .venv o venv)
```sh
python3 -m venv .venv
``
# 2. Activar el entorno virtual
```sh

source .venv/bin/activate



# Actualizar pip e instalar librerías
```sh

pip install --upgrade pip
pip install -r requirements.txt

``


# Levantar el contenedor de Postgres en segundo plano
```sh

docker compose up -d db
``


# Comando para iniciar el servidor
# Formato: uvicorn <archivo_principal>:<instancia_app> --options
```sh

cd enterprise-api
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
``

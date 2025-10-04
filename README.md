# Mini ERP Flask

Aplicación web tipo mini-ERP (estilo Odoo) hecha con Flask + SQLAlchemy, lista para ejecutar localmente y desplegar en Render.

## 🚀 Instalación local

```bash
# Clonar el repo
git clone <URL_REPOSITORIO>
cd mini_erp

# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate   # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp EXAMPLE_ENV.txt .env
# Edita .env para tus datos (SECRET_KEY, DB, ADMIN_EMAIL, ADMIN_PW)

# Inicializar base de datos
flask --app app init-db

# Insertar datos de demo (opcional)
python demo_seed.py

# Ejecutar aplicación
flask --app app run

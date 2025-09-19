from flask import Flask
from flask_cors import CORS

from pony.orm import Database
import os

# 🧠 Banco de dados selecionado via variável de ambiente
MY_DB = "SQLITE"
try:
    db_env = os.environ['MY_DB']
    if db_env == "MYSQL":
        MY_DB = "MYSQL"
except KeyError:
    print("MY_DB environment variable is not set, considering default database: SQLITE.")

# 📁 Caminho do banco SQLite (se usado)
DATABASE_URL = ""
if MY_DB == "SQLITE":
    this_path = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(this_path, 'database.db')
    DATABASE_URL = f"sqlite:///{file_path}"

elif MY_DB == "MYSQL":
    # Formato: mysql+<driver>://<usuario>:<senha>@<host>/<nome_do_banco>
    DATABASE_URL = "mysql://sira:minhasenha@localhost/database"

# 🌐 App Flask + CORS
app = Flask(__name__)
CORS(app)

# 🐴 Pony ORM database setup
db = Database()

if MY_DB == "SQLITE":
    db.bind(provider='sqlite', filename=file_path, create_db=True)
elif MY_DB == "MYSQL":
    db.bind(
        provider='mysql',
        host='localhost',
        user='sira',
        passwd='minhasenha',
        database='database'
    )

# ⚠️ Importante: Após definir as entidades, é necessário chamar db.generate_mapping()
# Isso deve ser feito fora deste arquivo, **após todas as classes serem definidas**.

print("Pony ORM configuration loaded successfully.")

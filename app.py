import os
import hvac
import psycopg2

# Connexion à Vault
vault = hvac.Client(
    url=os.environ["VAULT_ADDR"],
    token=os.environ["VAULT_TOKEN"]
)

# Récupération des secrets
response = vault.secrets.kv.v2.read_secret_version(
    path="eshop/dev/database",
    mount_point="secret"
)

credentials = response["data"]["data"]

# print("[OK] Secrets récupérés depuis Vault")
# print(credentials)

# Connexion à PostgreSQL
conn = psycopg2.connect(
    host=credentials["host"],
    port=credentials["port"],
    database=credentials["database"],
    user=credentials["username"],
    password=credentials["password"]
)

print("[OK] Connexion PostgreSQL réussie")

with conn.cursor() as cursor:
    cursor.execute("SELECT current_database(), current_user;")
    database, user = cursor.fetchone()

    print(f"Database : {database}")
    print(f"User     : {user}")

conn.close()

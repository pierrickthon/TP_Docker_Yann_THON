FROM python:3.11-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# Sécurité : création d'un utilisateur non-root
RUN useradd -m appuser

# Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# On copie le CONTENU du dossier 'app' local vers le '.' (le /app du conteneur)
COPY app/ ./app/

# On donne la propriété des fichiers à l'utilisateur
RUN chown -R appuser:appuser /app
USER appuser

# Lancement : on pointe sur main:app car main.py est à la racine de /app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
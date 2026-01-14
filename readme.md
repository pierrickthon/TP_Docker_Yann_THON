# Secure ToDo - Mini application micro-services avec Docker et Kubernetes

Secure ToDo est une application très basique pour débutant, mais avec une vraie architecture Docker/Kubernetes propre.

Fonctionnel :

Un utilisateur peut :

Ajouter une tâche

Lister ses tâches

Supprimer une tâche

Authentification simple par token (JWT)

Architecture de 3 services : Frontend, API ( gateway ) et base de donnée 

 Frontend : HTML / CSS avec Nginx
 Backend : pyhton puis flask 
 Base de donnée : PostgreSQL 

Chaque service à :
- son propre Dockerfile. Et une image légère. 
- son Docker Compose pour le développement 
- Kubernetes pour le déploiement 

## Backend Initialisation 

Problème : 
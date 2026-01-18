# 📝 SecureTodo – Mini application To-Do multi-profils avec Docker & Kubernetes

SecureTodo est une mini-application de To-Do List multi-utilisateurs (multi-profils) développée dans un objectif pédagogique pour comprendre :
- les bases du développement Full-Stack,
- la conteneurisation avec Docker,
- l’orchestration avec Kubernetes,
- et les principes de sécurité et d’architecture modernes.

Chaque utilisateur choisit son profil (comme Netflix) et ne voit que ses propres tâches.

---

## 🚀 Fonctionnalités

- Choix de profil utilisateur (sans authentification lourde)
- Ajout d’une tâche
- Modification d’une tâche
- Suppression d’une tâche
- Horodatage de création
- Séparation des données par utilisateur (`owner`)
- Backend REST API avec FastAPI
- Frontend simple avec HTML, Bootstrap et JavaScript
- Notifications en arrière-plan (console) pour tâches en retard
- Conteneurisation Docker
- Déploiement Kubernetes
- Architecture prête pour sécurisation avancée (SecurityContext, PV, etc.)

---

## 🛠 Stack Technique

### Backend
- Python 3.11
- FastAPI
- SQLAlchemy
- Pydantic
- PostgreSQL
- Uvicorn

### Frontend
- HTML5
- CSS / Bootstrap 5
- JavaScript (Vanilla)

### Infrastructure
- Docker
- Docker Compose
- Kubernetes (kubectl, deployments, services)
- PostgreSQL

---

## Explication  

### 🐳 Docker

### Construction des images

```bash
docker build -t securetodo-backend ./backend
docker build -t securetodo-frontend ./frontend 
```
Pour vérifier la construction des images on fait : docker images

Ensuite, on lance avec Docker Compose avec la commande : 

```bash 
docker compose up --build 
```
Et pour arreter 

```bash
docker compose down
```

J'oublie pas de vérifier avec la commande : docker ps 

### Kubernetes 

Initialisation : 

```bash 
minikube start 
```

```bash
kubectl apply -f backend-deployment.yaml
kubectl apply -f frontend-deployment.yaml
kubectl apply -f postgres-deployment.yaml
kubectl apply -f services.yaml
```
Je vérifie la liste des pods avec : kubectl get pods

Et pour les services (obtenir l'adresse IP par exemple ) : kubectl get svc 

Redémarrer un déploiement : 

```bash 
kubectl rollout restart deployment backend
kubectl rollout restart deployment frontend
```
## Sécurité (bases mises en place)

Conteneurs isolés
Backend sans privilèges root (à venir avec securityContext)
CORS configuré
Séparation frontend / backend
Préparation pour :
SecurityContext
PersistentVolume pour PostgreSQL
NetworkPolicy

## Problèmes rencontrés 

Je les ai rassemblés sous forme de tableau : 

![(Erreurs_du_TP)](images/Erreurs.png)

                                        Tableau résumant les erreurs. 


Docker est utilisé pour construire les images et tester l’application localement.
Kubernetes est utilisé pour orchestrer ces mêmes images dans un environnement plus réaliste et scalable.
Les Dockerfile décrivent comment construire chaque service, et docker-compose décrit comment ils fonctionnent ensemble

### Backend/ Dockerfile 

Rôle :
Construire l’image du backend FastAPI
Installer les dépendances Python
Lancer l’API avec Uvicorn
Fonctions principales :
Image de base : python:3.x-slim
Copie du code
Installation des dépendances depuis requirements.txt
Exposition du port 8000
Démarrage du serveur FastAPI

Commande utilisée :
```bash
docker build -t securetodo-backend 
```
### Frontend – frontend/Dockerfile

Rôle :

Servir les fichiers HTML/JS/CSS
Généralement via Nginx ou un serveur web simple
Fonctions principales :
Image de base : nginx:alpine
Copie des fichiers du frontend
Exposition du port 80

Commande utilisée :
```bash
docker build -t securetodo-frontend 
```

### Le fichier docker-compose.yml permet de lancer toute l’application en une seule commande en local.
Il décrit l’architecture complète :
Backend
Frontend
PostgreSQL
Leurs ports
Leurs dépendances
Leur réseau commun

## Très important : le dossier k8s 

Le dossier k8s/ contient tous les manifests Kubernetes nécessaires pour déployer l’application SecureTodo sur un cluster Kubernetes.
Il permet de séparer clairement la logique applicative (code) de la logique d’orchestration (infrastructure).

Chaque fichier a un rôle précis : 

### backend-deployment.yaml

Déploie l’API FastAPI dans un Pod Kubernetes.

Contient :
l’image Docker du backend
le port exposé (8000)
les variables d’environnement (connexion à PostgreSQL)
le nombre de réplicas
les ressources CPU/RAM (si ajoutées)
Exemple de commande utilisée :

```bash
kubectl apply -f k8s/backend-deployment.yaml
```

# Conclusion

À travers ce projet SecureTodo, j’ai pu mettre en pratique de manière concrète les concepts fondamentaux du DevOps et du Cloud Native. En partant d’une application simple de To-Do List, j’ai construit une architecture complète et réaliste, basée sur la séparation des services, la conteneurisation et l’orchestration.

Ce projet m’a permis d’apprendre à :

- créer des images Docker propres à l’aide de Dockerfile,
- orchestrer plusieurs services avec Docker Compose,
- déployer une application complète sur Kubernetes,
- comprendre le fonctionnement des pods, des services et des déploiements,
- relier efficacement un frontend et un backend,
- résoudre des problèmes concrets liés au CORS, aux requêtes HTTP, au JSON et aux erreurs de configuration.
- J’ai pu construire une application fonctionnelle, multi-utilisateur et bien structurée, tout en respectant les bonnes pratiques d’architecture.
SecureTodo représente pour moi une première expérience complète dans la mise en œuvre d’une application Cloud Native moderne, combinant développement, conteneurisation et orchestration.



Annexe : Photos des écrans de fonctionnement 

![conteneurs](images/conteneurs.png)

![deployments](images/deployments.png)

![images1](images/images1_docker.png)

![images2](images/images2_docker.png)

![miniube](images/k8s_kubernetes.png)

![services](images/kubectl_services.png)

![pdp](images/photo_du_profil.png)

![pods](images/pods.png)

![profils](images/profils.png)
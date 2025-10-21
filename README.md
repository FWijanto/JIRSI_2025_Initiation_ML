# Initiation à l'utilisation du *Machine Learning*  pour la recherche en soins

## Un atelier présenté par Florent Wijanto au JIRSI 2025 au Pan Piper à Paris

---

# Présentation

Bienvenue! Le but de ce dépôt est de servir de référence pour l'atelier ci-dessus présenté le 16 Octobre 2025 lors du JIRSI 2025 à destination du personnel paramédical engagé dans la recherche en soins.

Dans ce dépôt, vous trouverez le support de tout ce qui a été présenté lors de l'atelier, avec les données nécessaires pour reproduire l'exercice présenté lors de l'atelier.

Dans une démarche de reproductibilité, je vous fournis également des guides, inédits lors de l'atelier, qui devraient vous permettre d'installer ce qu'il faut pour lancer les modèles présentés durant la session.

Lors de l'atelier, j'ai présenté un jeu de données issu de services d'urgence Sud-Coréens (publié en open access dans PlosOne: [https://doi.org/10.1371/journal.pone.0216972](article)) qui présente les données médicales de patients à leur arrivée aux urgences, ainsi qu'un score de triage qui les oriente dans leur prise en charge en fonction du dégré d'urgence évalué. Le but de l'exercice était de prédire, avec des données démographiques, des constantes vitales chiffrées, etc... Le degré d'urgence de la condition du patient via le score de triage. Notez bien que nous ne traitons pas du tout l'information médicale contenue dans la colonne diagnostic en texte libre. En l'absence de diagnostic médical et avec une paramétrisation la plus basique possible des modèles, on obtient le bon score de triage dans \~61% des cas, contre \~85% pour les infirmier.es urgentistes...

Je vous donne enfin également des conseils sur les outils et les modèles à utiliser pour approfondir votre pratique. Ces conseils doivent être pris comme une recommandation personnelle d'un artisan du domaine, et pas comme une doctrine rigide! :innocent:

N'hésitez pas à partager directement vos suggestions et améliorations pour ce dépôt en ouvrant un fil de discussion ou une *Pull Request* directement.

# Contenu

## 1. Supports_Présentation

Vous trouverez ici la présentation LibreOffice Impress qui a servi de support à la présentation orale, sa copie en version PDF, ainsi que le notebook Marimo (voir le guide de lancement pour en savoir plus) qui contient le code de l'exercice de démonstration et qui vous permettra d'entraîner et d'exécuter les modèles.

## 2. Données_Atelier

Ce dossier contient les données utilisées dans l'exercice présenté en atelier. Vous trouverez l'article PlosOne en PDF et les données brutes en format csv.

## 3. Guides_Complémentaires

Vous trouverez ici quelques guides qui vous permettront de vous lancer dans la pratique du *machine learning*. Le dossier contient notamment le guide de lancement (A venir!), les outils recommandés (A venir!) et la liste rapide des modèles recommandés (A venir!).

# Licence

Ce travail est disponible sous une licence Creative Commons CC BY 4.0 (voir le fichier LICENCE.md). Vous êtes libres de le réutiliser sous condition d'attribution à l'auteur. Une portion de ce travail contient également du contenu sous licence CC BY 4.0 attribué aux auteurs respectifs dans le fichier LICENCE.md

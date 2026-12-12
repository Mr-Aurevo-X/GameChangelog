Confidentialité — GameChangelog
Éditeur : Mr-Aurevo-X · Produit : GameChangelog

Pas de compte, pas d’analytics, pas de télémétrie, pas de serveur Mr-Aurevo-X. Mr-Aurevo-X ne
reçoit rien de l’application. Ce qu’elle conserve reste sur votre PC.

Réseau (chaque requête envoie votre adresse IP et un User-Agent au service concerné) :
- store.steampowered.com (Valve) : recherche de jeu (le texte saisi), noms de jeux et événements de
  mise à jour (AppID Steam, langue, code pays FR pour la recherche), vérification d’état.
- api.steampowered.com (Valve) : actualités de vos jeux, liste des noms de jeux (cache de 7 jours),
  vérification d’état.
- steamcommunity.com, login.steampowered.com (Valve) : vérification d’état uniquement.
- Serveurs d’images Steam et hébergeurs d’images utilisés dans une annonce : icônes et images.
- api.github.com (GitHub, Microsoft) : au démarrage, si « Vérifier les nouvelles versions sur
  GitHub » est activé (À propos, activé par défaut). Rien n’est téléchargé.
Aucun compte Steam, mot de passe, SteamID ni clé d’API n’est envoyé.
Les liens cliqués (Steam, SteamDB, Downdetector, steamstat.us, GitHub, Discord) s’ouvrent dans
votre navigateur, sous la politique de ces sites.

Lu sur votre PC, jamais envoyé : votre installation Steam locale (dossier Steam lu dans le
registre, bibliothèques, manifestes des jeux installés, liste des comptes Steam du PC servant
uniquement à trouver leur cache de bibliothèque, et noms des fichiers de ce cache). Seuls les AppID
obtenus quittent le PC. Les noms et identifiants de compte ne sont ni conservés ni envoyés.

Conservé sur votre PC :
- %LOCALAPPDATA%\ChangeLog-Central\gamechangelog.db : liste suivie, annonces en cache, état
  lu / non lu, vos notes de bugs, chemin de votre dossier Steam.
- %LOCALAPPDATA%\ChangeLog-Central\steam_names.json, steam_applist.json : cache des noms de jeux.
- %LOCALAPPDATA%\Mr-Aurevo-X\user-settings.json : langue et choix de vérification des versions
  (partagé par les apps Mr-Aurevo-X).
- GameChangelog.exe.WebView2 à côté de l’application : données temporaires, supprimées à la
  fermeture.

Tout supprimer : désinstallez l’application, supprimez %LOCALAPPDATA%\ChangeLog-Central, puis
user-settings.json si vous n’utilisez plus d’autres apps Mr-Aurevo-X.

Les dons copient seulement une adresse dans le presse-papiers. Le bouton Discord ouvre votre
navigateur.

Contact : https://github.com/Mr-Aurevo-X/GameChangelog/issues

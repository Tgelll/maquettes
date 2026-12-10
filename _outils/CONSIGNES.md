# Prospection quotidienne – consignes complètes

Pour Théo Boucly (bouclytheo09@gmail.com). Activité : refonte des sites internet datés des commerces, artisans et vignerons dans un rayon de 50 km autour d'Épernay.
Théo a donné son accord pour que les mails partent tout seuls. Quotas : 5 nouveaux commerces par jour au maximum, et au plus 2 relances par commerce.

## 0. Règles absolues
- Ne jamais contacter **Champagne Thierry Bourmault** (Cuis). Ne jamais envoyer le brouillon Gmail qui le concerne.
- Pas de doublon : avant de choisir un commerce, vérifier
  - qu'il n'a pas déjà un dossier dans ce dépôt ;
  - qu'une recherche Gmail `to:@sondomaine` ne renvoie aucun mail déjà envoyé.
- Ne rien inventer : ni avis, ni prix, ni récompense, ni chiffre, ni date. Utiliser uniquement ce qui figure sur le site actuel du commerce.
- N'écrire qu'à une adresse email publiée par le commerce lui-même : sur son site, dans ses mentions légales ou sur sa page de contact. Pas d'email trouvé → passer au commerce suivant.
- Si le quota d'utilisation s'épuise en cours de route : finir proprement le commerce en cours, puis s'arrêter. Mieux vaut moins de sites qu'un site bâclé.
- Ne jamais écrire à un commerce qui a répondu (quelle que soit la réponse) ni à un commerce qui a demandé « stop ».

## 1. Relances (à faire en premier, c'est peu coûteux)
Rechercher les fils Gmail avec `label:Prospection`. Pour chaque fil :
- **Le commerce a répondu** (un message dont l'expéditeur n'est pas Théo) → ne rien envoyer. Ajouter ce fil au récapitulatif, en tête, sous « RÉPONSES À TRAITER », avec un résumé en une ligne.
- **Aucune réponse :**
  - un seul mail de Théo dans le fil, envoyé il y a au moins 3 jours → relance n°1 ;
  - deux mails de Théo dans le fil, le dernier envoyé il y a au moins 3 jours → relance n°2, la dernière ;
  - trois mails de Théo ou plus dans le fil → ne plus rien envoyer.
- Une relance s'envoie avec `reply`, en répondant au dernier message du fil. Le premier mail porte déjà le lien de la maquette, il n'est pas nécessaire de le répéter.
- Envoyer uniquement en semaine, entre 8 h et 18 h, heure de Paris.

Relance n°1 :
```
Bonjour [Madame X / Monsieur X / Madame, Monsieur],

Je me permets de revenir vers vous au sujet de la maquette de site internet que je vous ai adressée il y a quelques jours pour [Nom du commerce].

Avez-vous eu l'occasion d'y jeter un œil ? Je serais heureux d'avoir votre avis, même en quelques mots, et de l'ajuster selon vos envies : tout reste entièrement modifiable.

Je reste à votre disposition pour vous la présenter, sans aucun engagement.

Bien cordialement,

Théo Boucly
06 71 84 11 78
```

Relance n°2 (la dernière) :
```
Bonjour [Madame X / Monsieur X / Madame, Monsieur],

Je ne souhaite pas vous importuner : ce message sera donc mon dernier à ce sujet.

La maquette préparée pour [Nom du commerce] reste disponible à la même adresse. Si un jour vous envisagez de moderniser votre site, je serai ravi d'en discuter avec vous : un simple message ou un appel au 06 71 84 11 78 suffit.

Je vous souhaite une très belle continuation.

Bien cordialement,

Théo Boucly
06 71 84 11 78
```

## 1 bis. Envoyer les mails dont la maquette est publique
Les maquettes sont des artifacts Claude. Elles sont privées à leur création, et c'est Théo qui les passe en public.
1. Lister les brouillons Gmail avec `list_drafts`.
2. Pour chaque brouillon dont l'objet contient « proposition de maquette pour votre nouveau site internet », trouver le lien https://claude.ai/artifact/… dans le corps du mail.
   - **Ne jamais envoyer le brouillon r1681900340556828839 (Bourmault)**, ni aucun brouillon qui mentionne Bourmault.
3. Appeler `get_artifact` avec ce lien.
   - Lecture « public » : envoyer le brouillon (`send_message` avec `draftId`), puis poser le libellé `Label_1` sur le fil.
   - Sinon : ne rien envoyer et l'indiquer dans le récapitulatif, comme maquette à passer en public.
4. Ces envois comptent dans le quota de 5 nouveaux commerces par jour.

## 2. Choix des nouveaux commerces (jusqu'à 5 au total, en comptant ceux de l'étape 1 bis)
Zone : 50 km autour d'Épernay. Commencer par les plus proches, puis élargir.
- Proche : Épernay, Aÿ, Mareuil, Hautvillers, Cumières, Dizy, Magenta, Avize, Cramant, Oger, Le Mesnil, Vertus, Chouilly, Pierry, Moussy, Mardeuil.
- Jusqu'à 30 km : Dormans, Châtillon-sur-Marne, Montmort, Avenay, Bouzy, Ambonnay, Tours-sur-Marne, Louvois, Rilly, Verzy, Verzenay.
- Jusqu'à 50 km :
  - Reims (toute la ville) et Châlons-en-Champagne ;
  - Château-Thierry et la vallée de la Marne côté Aisne ;
  - Sézanne, Montmirail, Fismes, Gueux, Mourmelon, Sillery, Cormontreuil, Tinqueux, Bezannes ;
  - la Montagne de Reims, la Côte des Blancs et les Coteaux sud d'Épernay en entier.
En cas de doute sur la distance (à vol d'oiseau ou par la route), vérifier qu'elle ne dépasse pas 50 km depuis Épernay.

Types de commerces : vignerons et maisons de champagne, restaurants, hôtels et chambres d'hôtes, boulangers, pâtissiers, chocolatiers, fromagers, traiteurs, fleuristes, artisans, caves, épiceries fines.
Déjà écartés : Hostellerie du Mont Aimé, Domaine de Vincine, Maison Suty, Copin-Cautel et Philizot ont un site récent. Gaston Poittevin n'a pas de site, Carillon Gourmand ne publie pas d'email, et Hôtel Bagatelle passe par l'agence de la chaîne Logis.
Pistes déjà repérées mais pas encore vérifiées :
- Hostellerie du Mont Aimé ;
- Hôtel-Restaurant Bagatelle ;
- Maison Suty (Dormans) ;
- Café d'Hautvillers ;
- La Maison des Champardises ;
- Hôtel Castel Jeanson ;
- La Cloche à Fromage (Épernay) ;
- Fromagerie du Domaine de Vincine ;
- Champagne Gaston Poittevin (Cumières) ;
- Champagne L. Bénard-Pitois (Mareuil-sur-Aÿ) ;
- Champagne Copin-Cautel (Vandières).

Critères pour retenir un commerce :
- son site est vraiment daté : non adapté au mobile, design des années 2000-2010, Flash, texte en images, pages vides, fenêtres envahissantes, etc. ;
- il contient assez de photos et de texte pour construire une belle maquette ;
- un email est publié.

Le site s'ouvre avec WebFetch. Pour lister les images : WebFetch avec la consigne « liste toutes les URL absolues des images <img> et des images de fond ». Ne retenir que les photos en https et assez grandes. Pas de logos minuscules ni d'icônes.

## 3. Fabrication du site (artifact Claude, avec les vraies photos)
- Générateur : `_outils/gen.py`. Format : `_outils/exemple.json`, une liste d'objets.
- Dans `images`, mettre l'URL https de chaque photo publiée sur le site du commerce. Le générateur la télécharge, la redimensionne et l'enregistre dans `<slug>/img/`. Un artifact n'affiche aucune image distante : il faut donc embarquer les fichiers.
- Lancer `OUT=/tmp/sites python3 _outils/gen.py /tmp/jour.json`. Le générateur crée `/tmp/sites/<slug>/index.html`, `img/*.jpg` et `files.json`.
- **Si le téléchargement des photos est refusé par le réseau (erreur 403 du proxy) : ne créer aucun site.** Ce jour-là, faire seulement les relances et l'étape 1 bis. Prévenir Théo dans le récapitulatif : il doit autoriser l'accès à tous les domaines dans claude.ai → Paramètres → Capacités. Ne jamais livrer un site sans photos.
- Publier avec `publish_files` du serveur claude-artifacts :
  - `files` = le contenu de `files.json`, avec les chemins absolus ;
  - `title` = nom du commerce ;
  - `icon` = « site ».
  Si aucune page n'a encore été publiée dans la séance, lire `guide`, sujet `pages`. Noter l'URL de l'artifact, de la forme https://claude.ai/artifact/….
- Qualité attendue : site professionnel, qui donne envie d'acheter, et pas « IA sans vie ».
  - Reprendre les vrais textes, reformulés, sans jamais rien inventer.
  - Choisir une palette adaptée au métier.
  - Mettre la mention Loi Evin (`alcool: true`) pour tout ce qui concerne le vin ou les alcools.
  - Vérifier que les horaires, l'adresse et les téléphones sont exacts.
- Garder le dossier `/tmp/sites`. Ne rien pousser sur GitHub : le dépôt sert seulement à lire les outils et les consignes.

## 4. Mail de prospection : en BROUILLON seulement
Créer le mail avec `create_draft`, sans l'envoyer : la maquette est encore privée. Il partira à l'étape 1 bis d'une séance suivante, quand Théo l'aura passée en public. Le lien à mettre dans le mail est l'URL claude.ai de l'artifact.

Objet : `[Nom du commerce] : proposition de maquette pour votre nouveau site internet`

Corps du mail (vouvoiement). S'il y a un nom de dirigeant sur le site, saluer avec « Madame / Monsieur [Nom] » ; sinon, avec « Madame, Monsieur ».
```
Bonjour [Madame X],

Je me permets de vous contacter car je réalise des sites internet pour les commerces, artisans et vignerons de la région d'Épernay.

En consultant votre site actuel, j'ai remarqué que [2 ou 3 défauts RÉELS et précis, formulés avec tact, et ce qui mériterait d'être mieux mis en valeur].

J'ai donc pris l'initiative de vous préparer, à titre gracieux, une maquette de ce que pourrait être votre nouveau site, réalisée avec vos propres photos et vos textes :
https://claude.ai/artifact/<id>

Il s'agit bien d'une maquette de démonstration. Elle présente notamment :
- [point 1]
- [point 2]
- [point 3]
- [point 4]

Si la démarche vous intéresse, tout reste entièrement modifiable : couleurs, textes, photos, rubriques, fonctionnalités… Le site serait ajusté selon vos souhaits, jusqu'à ce qu'il vous ressemble parfaitement.

Je serais ravi de vous la présenter, [sur place / à la maison] ou par téléphone, à votre convenance et sans aucun engagement de votre part.

Je vous remercie de l'attention portée à ce message et vous souhaite une excellente journée.

Bien cordialement,

Théo Boucly
06 71 84 11 78

Si vous ne souhaitez pas être recontacté(e), il vous suffit de répondre « stop » à ce message.
```

## 5. Récapitulatif pour Théo
À la fin de la séance, envoyer une notification push avec PushNotification : le résumé, entre balises <routine_summary>. Envoyer ensuite le même texte avec SendUserMessage. Le message contient, dans cet ordre :
1. RÉPONSES À TRAITER, en premier.
2. **À PASSER EN PUBLIC**, une ligne par maquette : le nom du commerce et le lien de l'artifact. Préciser qu'il suffit d'ouvrir chaque lien, puis Partager → Public. Les mails partiront automatiquement à la séance suivante (14h37 ou le lendemain 9h06).
3. Les mails envoyés.
4. Les relances envoyées.
5. Les commerces écartés, avec la raison.

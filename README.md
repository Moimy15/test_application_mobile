# Modèle Kivy — compilation Android et iOS avec GitHub Actions

Ce dépôt est un modèle pour une application **Python + Kivy**. Le code de l'application et ses ressources se trouvent dans `app/`.

## Où placer ton application ?

- Le fichier de démarrage doit être `app/main.py`.
- Images : `app/assets/images/`
- Sons : `app/assets/sounds/`
- Polices : `app/assets/fonts/`
- Fichiers de données : `app/assets/data/`
- Fichiers Kivy `.kv` : `app/`
- Modules Python supplémentaires : `app/` ou ses sous-dossiers.

Tu peux remplacer le `app/main.py` d'exemple par ton propre `main.py` et copier tes ressources dans `app/assets/`.

**Important :** les chemins des ressources dans ton code doivent être relatifs au dossier de l'application, par exemple :
```python
from pathlib import Path
ASSETS = Path(__file__).parent / "assets"
IMAGE = ASSETS / "images" / "logo.png"
```

## Compilation

1. Décompresse ce dossier.
2. Place ton application dans `app/` (en conservant `main.py` à cet emplacement).
3. Envoie tout le contenu du dossier sur un dépôt GitHub.
4. Ouvre l'onglet **Actions** du dépôt.
5. Lance `Android APK` ou `iOS (appareil)` avec **Run workflow**.

Les fichiers produits seront disponibles dans les artefacts de l'exécution GitHub Actions.

### Android
Le workflow `Android APK` utilise Buildozer et produit un APK de débogage. Il est destiné aux tests et à l'installation manuelle sur un appareil Android. Pour une publication sur Google Play, il faudra préparer une version signée adaptée à la publication.

### iOS
Le workflow `iOS (appareil)` utilise `kivy-ios` et Xcode sur un runner macOS. Il compile une application pour l'architecture iPhone, mais le fichier `.app` obtenu est **non signé** : il ne peut pas être installé tel quel sur un iPhone et ce n'est pas une IPA.

Pour installer cette application sur un vrai iPhone ou publier sur l'App Store, il faut ensuite créer une archive signée/une IPA avec un certificat Apple valide, un profil de provisioning et un bundle identifier configuré. GitHub documente l'ajout du certificat et du profil dans les secrets du dépôt :
https://docs.github.com/en/actions/how-tos/deploy/deploy-to-third-party-platforms/sign-xcode-applications

## Ce qui peut nécessiter une adaptation

Ce modèle est prêt pour une application Kivy simple utilisant `python3` et `kivy`. Il ne peut pas garantir la compilation automatique de n'importe quelle application sans connaître ses dépendances :
- Si ton code utilise d'autres bibliothèques Python, elles doivent être compatibles avec Android **et** iOS.
- Android : ajoute les dépendances Python nécessaires dans `buildozer.spec`, ligne `requirements`.
- iOS : `kivy-ios` doit avoir une recette compatible pour chaque bibliothèque native nécessaire.
- Les chemins vers les ressources doivent être corrects et les extensions des fichiers doivent être incluses.

Ne mets jamais de certificat, mot de passe, clé privée ou secret Apple dans les fichiers du dépôt.

## Arborescence

```text
Modele_Kivy_GitHub_Android_iOS/
├── .github/
│   └── workflows/
│       ├── android.yml
│       └── ios-device.yml
├── app/
│   ├── main.py
│   ├── assets/
│   │   ├── images/
│   │   ├── sounds/
│   │   ├── fonts/
│   │   └── data/
│   ├── kv/
│   └── modules/
├── .gitignore
├── buildozer.spec
├── requirements-dev.txt
└── README.md
```

## Références officielles

- Kivy — packaging Android : https://kivy.org/doc/stable/guide/packaging-android.html
- Kivy — packaging iOS : https://kivy.org/doc/stable/guide/packaging-ios.html
- Projet officiel kivy-ios : https://github.com/kivy/kivy-ios
- Buildozer — documentation : https://buildozer.readthedocs.io/en/stable/

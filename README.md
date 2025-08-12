# Transcription Audio

Ce projet permet de transcrire des fichiers audio en utilisant l'API Albert. Source : [Colab Notebook](https://colab.research.google.com/github/etalab-ia/opengatellm/blob/main/docs/tutorials/audio_transcriptions.ipynb#scrollTo=3f700cab-e53f-4a4c-8cbc-be9bdf96a7d7)

- en cas de question sur l'utilisation de l'API Albert : le Forum Tchap https://www.tchap.gouv.fr/index.html#/room/!gnHrNiKdlrgzfQqiyN:agent.dinum.tchap.gouv.fr

## Prérequis

- Python 3.x installé sur votre système.
- Obtenir une clé d'API pour Albert https://www.numerique.gouv.fr/offre-accompagnement/expertise-albert-ia-etat/
- Un fichier `.env` configuré avec votre clé API Albert.

## Installation de l'environnement virtuel
0. clonez le dépôt
   ```bash
   git clone https://github.com/scenaristeur/transcript_albert.git
   cd transcript_albert
   ```

1. Créez un environnement virtuel :
   ```bash
   python -m venv .venv
   ```

2. Activez l'environnement virtuel :
   - Sur Linux/MacOS :
     ```bash
     source .venv/bin/activate
     ```
   - Sur Windows :
     ```bash
     .venv\Scripts\activate
     ```
3. Installez les modules python nécessaires
```
pip install -r requirements.txt
``` 

## Configuration du fichier `.env`

Créez un fichier `.env` dans le répertoire racine du projet et ajoutez votre clé API OpenAI :
```plaintext
ALBERT_API_BASE=https://albert.api.etalab.gouv.fr/v1
ALBERT_API_KEY=votre_clé_api_albert
```
# quelques exemples de fichiers mp3
## jeu de données 
>> les droits d'utilisation ne sont pas précisés, mais cela semble en libre partage. si ce n'est pas le cas, merci de nous le signaler pour que nous puissions corriger.
- https://audio-lingua.ac-versailles.fr/spip.php?rubrique1
- https://audio-lingua.ac-versailles.fr/spip.php?article8705
- https://audio-lingua.ac-versailles.fr/spip.php?article8980


- https://huggingface.co/datasets/facebook/multilingual_librispeech/viewer/french


## Utilisation en ligne de commande avec `cli.py`

Pour transcrire un fichier audio en ligne de commande, utilisez la commande suivante :
```bash
python cli.py chemin/vers/votre/fichier_audio.mp3
```

Cette commande créera un fichier dans le dossier data fichier_audio.txt  

## Utilisation de l'interface web `app.py`

Pour transcrire un fichier audio via une interface web, suivez ces étapes :

1. Lancez le serveur Flask :
   ```bash
   python app.py
   ```

2. Ouvrez votre navigateur et allez à l'adresse suivante :
   ```
   http://127.0.0.1:5000/
   ```

3. Téléchargez le fichier audio que vous souhaitez transcrire et cliquez sur "Transcrire".

Le texte transcrit s'affichera sur la page.
Le fichier mp3 se retrouve dans uploads et les transcriptions dans data, avec le même nom que le fichier mp3.

![alt text](image.png)



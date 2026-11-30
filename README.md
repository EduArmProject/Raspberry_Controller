# EduArm - contrôleur Raspberry Pi

Base Python pour vérifier le HAT de la carte socle EduArm avec une Raspberry Pi 4B. Ce dépôt ne contient pas encore ROS : il regroupe le brochage, un utilitaire de LED et des outils génériques pour construire et échanger des trames CAN.

## Prérequis

- Raspberry Pi OS sur Raspberry Pi 4B
- Git et Python 3.9 ou plus récent
- Accès au HAT et à ses périphériques

## Cloner et installer

```bash
git clone <URL_DU_DEPOT>
cd Raspberry_Controller

sudo apt update
sudo apt install python3-venv python3-lgpio
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Le dossier `.venv/` est local à chaque machine et n'est pas versionné. Après l'installation, réactivez-le dans chaque nouveau terminal :

```bash
cd Raspberry_Controller
source .venv/bin/activate
```

## CAN

Le module eduarm.CAN fournit un modèle de trame CAN/CAN-FD et une conversion vers python-can. Le code ne choisit pas le protocole applicatif des moteurs.

L'interface Linux (par exemple can0) doit être activée et configurée séparément selon le contrôleur CAN réellement monté et son pilote. Le HAT prévoit MCP2518FD ou un adaptateur USB-CAN : ne supposez pas que can0 existe avant d'avoir configuré et vérifié le pilote.

Pour découvrir comment configurer le bus CAN, installer les outils nécessaires et utiliser les fonctionnalités CAN/CAN-FD, consultez [CAN.md](src/CAN/CAN.md).

## Vérification d'une LED

Les numéros dans le code sont les numéros **BCM GPIO**, pas les numéros physiques de broche. Consultez [GPIO.md](src/GPIO/GPIO.md) avant de brancher un périphérique.

```bash
# Allumer la LED rouge du HAT (BCM GPIO16)
eduarm led 16 on --duration 5

# Maintenir la sortie à l'état bas pendant 1 seconde
eduarm led 16 off
```

La commande `on` allume la LED pendant une seconde par défaut, puis libère la broche. `--duration` permet de choisir la durée du test. La commande `python -m eduarm.app.main led 16 on` est également disponible après l'installation.

## Arborescence

```text
.
├── .gitignore
├── pyproject.toml
├── README.md
├── src/
│   └├── GPIO/
│    │   ├── GPIO.md
│    │   └── pins.py
│    ├── CAN/
│    │   └── frames.py
│    ├── app/
│    │   └── main.py
│    └── core/
│        └── led.py
└── tests/
```

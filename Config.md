# EduArm – Configuration du serveur DHCP sur l'Ethernet

Configuration de la Raspberry Pi 4 (Ubuntu Server) pour qu'elle distribue automatiquement une adresse IP à tout appareil branché sur son port Ethernet (`eth0`). Le Wi-Fi (`wlan0`) reste configuré normalement et sert à l'accès Internet et au SSH.

## Vue d'ensemble

| Élément | Valeur |
|---|---|
| OS | Ubuntu Server (netplan + systemd-networkd) |
| Interface serveur | `eth0` |
| Adresse fixe du Pi | `192.168.1.1/24` |
| Plage DHCP | `192.168.1.10` → `192.168.1.254` (bail de 12 h) |
| Passerelle / DNS annoncés | `192.168.1.1` (le Pi) |
| Serveur DHCP/DNS | `dnsmasq` |
| Wi-Fi | inchangé (`50-cloud-init.yaml`) |

```
  PC (Windows / Linux / Mac)                Raspberry Pi (EduArm)
  ┌──────────────────────┐   Ethernet   ┌──────────────────────────┐
  │ DHCP automatique     │◄────────────►│ eth0 : 192.168.1.1       │
  │ → 192.168.1.x        │              │ dnsmasq (DHCP + DNS)     │
  └──────────────────────┘              │ wlan0 : Wi-Fi (Internet) │
                                        └──────────────────────────┘
```

---

## 1. Installer les paquets

À faire pendant que le Pi a Internet par le Wi-Fi :

```bash
sudo apt update
sudo apt install -y dnsmasq
```

Une erreur de dnsmasq juste après l'installation est normale : le port DNS est déjà occupé par `systemd-resolved`. La configuration de l'étape 4 règle ce problème.

## 2. Empêcher cloud-init de réécrire le réseau

Sans cette étape, cloud-init peut régénérer la configuration réseau au démarrage.

```bash
echo "network: {config: disabled}" | sudo tee /etc/cloud/cloud.cfg.d/99-disable-network-config.cfg
```

Le fichier existant `/etc/netplan/50-cloud-init.yaml`, qui contient la configuration Wi-Fi, n'est **pas modifié**.

## 3. Adresse fixe sur eth0 (netplan)

On ajoute un fichier dédié à `eth0`. Netplan lit les fichiers par ordre de numéro : pour `eth0`, les réglages du `60-…` remplacent ceux du `50-…`. Le Wi-Fi n'est pas touché.

`/etc/netplan/60-eth0-serveur.yaml` :

```yaml
network:
  version: 2
  ethernets:
    eth0:
      dhcp4: false
      dhcp6: false
      addresses: [192.168.1.1/24]
      ignore-carrier: true
      optional: true
```

| Option | Rôle |
|---|---|
| `dhcp4/dhcp6: false` | le Pi ne cherche pas d'adresse, c'est lui le serveur |
| `addresses` | adresse fixe du Pi sur le réseau Ethernet |
| `ignore-carrier: true` | l'adresse reste présente même sans câble branché |
| `optional: true` | le démarrage n'attend pas que le câble soit branché |

Pour l'appliquer :

```bash
sudo tee /etc/netplan/60-eth0-serveur.yaml > /dev/null << 'EOF'
network:
  version: 2
  ethernets:
    eth0:
      dhcp4: false
      dhcp6: false
      addresses: [192.168.1.1/24]
      ignore-carrier: true
      optional: true
EOF
sudo chmod 600 /etc/netplan/*.yaml
sudo netplan apply
ip -br addr
```

Résultat attendu : `eth0` affiche `192.168.1.1/24`, même avec l'état `DOWN` (sans câble).

> Le Wi-Fi peut se couper quelques secondes pendant `netplan apply`. Attendre puis vérifier avec `ip -br addr show wlan0`.

## 4. Serveur DHCP (dnsmasq)

`/etc/dnsmasq.d/eduarm.conf` :

```ini
# Écoute uniquement sur eth0 (n'interfère ni avec le Wi-Fi ni avec systemd-resolved)
interface=eth0
bind-dynamic

# DHCP : plage d'adresses, masque, durée du bail
dhcp-range=192.168.1.10,192.168.1.254,255.255.255.0,12h
# Option 3 = passerelle, option 6 = serveur DNS
dhcp-option=3,192.168.1.1
dhcp-option=6,192.168.1.1

# Portail captif (pour la future page de guide) :
# tous les noms de domaine pointent vers le Pi
address=/#/192.168.1.1
# Annonce de l'URL du portail (RFC 8910) aux OS récents
dhcp-option=114,"http://192.168.1.1/"
```

| Option | Rôle |
|---|---|
| `interface=eth0` | dnsmasq ne répond que sur l'Ethernet |
| `bind-dynamic` | évite le conflit avec `systemd-resolved` et supporte un `eth0` qui apparaît après dnsmasq au démarrage |
| `dhcp-range` | adresses distribuées aux appareils connectés |
| `address=/#/…` | toutes les requêtes DNS des clients renvoient l'adresse du Pi (portail captif) |
| `dhcp-option=114` | URL du portail captif annoncée aux clients |

> Les deux dernières lignes servent au portail captif. Tant que la page web n'est pas en place, les appareils branchés n'ont pas d'accès Internet par le Pi, ce qui est voulu. Pour un simple DHCP sans portail, il suffit de supprimer ces deux lignes.

Pour l'appliquer :

```bash
sudo tee /etc/dnsmasq.d/eduarm.conf > /dev/null << 'EOF'
interface=eth0
bind-dynamic
dhcp-range=192.168.1.10,192.168.1.254,255.255.255.0,12h
dhcp-option=3,192.168.1.1
dhcp-option=6,192.168.1.1
address=/#/192.168.1.1
dhcp-option=114,"http://192.168.1.1/"
EOF
sudo systemctl enable dnsmasq
sudo systemctl restart dnsmasq
sudo systemctl status dnsmasq --no-pager
```

Résultat attendu : `active (running)` et la ligne `DHCP, sockets bound exclusively to interface eth0`.

## 5. Empêcher dnsmasq de devenir le DNS du Pi

Au démarrage, dnsmasq essaie de s'enregistrer comme DNS du système. Si ça réussissait, le Pi enverrait aussi **ses propres** requêtes DNS à dnsmasq. À cause de `address=/#/`, il perdrait alors Internet (`apt update` ne fonctionnerait plus, par exemple).

```bash
echo 'DNSMASQ_EXCEPT="lo"' | sudo tee -a /etc/default/dnsmasq
sudo systemctl restart dnsmasq
```

---

## Vérifications

**Sur le Pi :**

```bash
ip -br addr                          # eth0 = 192.168.1.1/24, wlan0 = adresse Wi-Fi
sudo systemctl status dnsmasq        # active (running)
cat /var/lib/misc/dnsmasq.leases     # appareils ayant reçu une adresse
sudo journalctl -u dnsmasq -f        # suivi en direct (DHCPDISCOVER / DHCPOFFER / DHCPACK)
```

**Sur le PC (Windows) :**

```
ipconfig /renew Ethernet
ipconfig
```

La carte Ethernet doit afficher une adresse en `192.168.1.x`, avec `192.168.1.1` comme passerelle.

**Connexion au Pi par le câble :**

```
ssh eduarm@192.168.1.1
```

---

## Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| PC en `169.254.x.x` | le PC demande une adresse mais ne reçoit pas de réponse | vérifier `systemctl status dnsmasq` et suivre `journalctl -u dnsmasq -f` pendant un `ipconfig /renew` |
| `L'adaptateur Ethernet n'est pas activé pour DHCP` (Windows) | carte Ethernet restée en IP fixe, parfois masquée dans les Paramètres | PowerShell **administrateur** : `Set-NetIPInterface -InterfaceAlias "Ethernet" -AddressFamily IPv4 -Dhcp Enabled` puis `ipconfig /renew Ethernet` |
| `Accès refusé` sur les commandes PowerShell | fenêtre non administrateur | `Start-Process powershell -Verb RunAs`, invite attendue : `PS C:\Windows\system32>` |
| `wlan0` sans adresse après `netplan apply` | reconnexion Wi-Fi en cours | attendre 10 à 15 s, sinon `sudo netplan apply` et `systemctl status netplan-wpa-wlan0` |
| dnsmasq ne démarre pas (`address already in use`) | conflit avec `systemd-resolved` sur le port 53 | vérifier la présence de `interface=eth0` et `bind-dynamic` |
| Le Pi n'a plus d'accès Internet (DNS) | dnsmasq est devenu le DNS système | vérifier `DNSMASQ_EXCEPT="lo"` dans `/etc/default/dnsmasq` |

## À savoir

- **Conflit de sous-réseau :** `192.168.1.x` est la plage de nombreuses box Internet. Si le PC ou le Pi se connecte à un Wi-Fi qui utilise aussi `192.168.1.x`, les deux réseaux entrent en conflit. Il faut alors changer d'adresse (par exemple `192.168.50.1`) dans les **deux** fichiers : `60-eth0-serveur.yaml` et `eduarm.conf`.
- **Double passerelle côté PC :** si le PC a aussi le Wi-Fi, il reçoit une deuxième passerelle par l'Ethernet. Avec la configuration portail captif, l'Ethernet ne donne pas accès à Internet.
- **Fichiers modifiés / créés :**
  - `/etc/cloud/cloud.cfg.d/99-disable-network-config.cfg`
  - `/etc/netplan/60-eth0-serveur.yaml`
  - `/etc/dnsmasq.d/eduarm.conf`
  - `/etc/default/dnsmasq` (ligne `DNSMASQ_EXCEPT`)

## Revenir en arrière

```bash
sudo systemctl disable --now dnsmasq
sudo rm /etc/dnsmasq.d/eduarm.conf /etc/netplan/60-eth0-serveur.yaml
sudo netplan apply
```

`eth0` repasse alors en client DHCP, comme défini dans `50-cloud-init.yaml`.

## Suite prévue

- Page web de guide servie par nginx sur `http://192.168.1.1` (portail captif).

# Communication CAN

## Sommaire

1. [Configuration du bus CAN](#configuration-du-bus-can)
2. [CAN & Python](#can--python)
3. [Trames CAN](#trames-can)


## Configuration du bus CAN

### 1. Activer le contrôleur (device tree)

Dans `/boot/firmware/config.txt` :

```ini
dtparam=spi=on
dtoverlay=mcp251xfd,spi0-0,oscillator=40000000,interrupt=25
```
- spi0-0 : SPI0, chip select CE0
- oscillator=40000000 : quartz de 40 MHz.
- interrupt=25 : numéro du GPIO relié à la broche INT du MCP2518FD.

Puis il faut redemarer la raspi :

```bash
sudo reboot
```

### 2. Installer les outils

```bash
sudo apt update
sudo apt install can-utils python3-can
```
### 3. Monter l'interface

- CAN classique à 1 Mbit/s :

```bash
sudo ip link set can0 up type can bitrate 1000000
```

- CAN-FD (1 Mbit/s en arbitrage, 5 Mbit/s en données) :

```bash
sudo ip link set can0 down
sudo ip link set can0 up type can bitrate 1000000 dbitrate 5000000 fd on
sudo ip link set can0 up
```
### 4. Test rapide sans Python :

```bash
cansend can0 123#DEADBEEF
candump can0
```

## CAN & Python

## Trames CAN
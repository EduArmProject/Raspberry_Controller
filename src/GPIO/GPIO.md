# Brochage GPIO du HAT

Les valeurs `GPIO` ci-dessous utilisent la numérotation **BCM**. La colonne `Broche physique` correspond au numéro sur le connecteur 40 broches de la Raspberry Pi 4B.

## Signaux affectés

| Signal | GPIO BCM | Broche physique |
|---|---:|---:|
| `BTN_NO` | 0 | 27 |
| `BTN_NC` | 1 | 28 |
| `BTN_LED` | 5 | 29 |
| `BTN1` | 6 | 31 |
| `LED_V` | 4 | 7 |
| `LED_R` | 16 | 36 |
| `LED_J` | 21 | 40 |
| `BANDEAU_LED` | 12 | 32 |
| `SPI_MOSI` | 10 | 19 |
| `SPI_MISO` | 9 | 21 |
| `SPI_SCLK` | 11 | 23 |
| `SPI_CE0` | 8 | 24 |
| `SPI_CE1` | 7 | 26 |
| `INT_MCP` | 25 | 22 |
| `I2C_SDA` | 2 | 3 |
| `I2C_SCL` | 3 | 5 |
| `UART_TX` | 14 | 8 |
| `UART_RX` | 15 | 10 |
| `A` | 13 | 33 |
| `B` | 19 | 35 |
| `C` | 27 | 13 |
| `D` | 18 | 12 |
| `E` | 17 | 11 |
| `F` | 26 | 37 |
| `G` | 20 | 38 |
| `H` | 24 | 18 |
| `I` | 23 | 16 |
| `J` | 22 | 15 |

## Alimentation et masse

| Signal | Broches physiques |
|---|---|
| `+3,3 V` | 1, 17 |
| `+5 V` | 2, 4 |
| `GND` | 6, 9, 14, 20, 25, 30, 34, 39 |

## Connecteurs du HAT

| Connecteur | Broches / signaux |
|---|---|
| `UART1` | `+3,3 V`, `GND`, `UART_TX`, `UART_RX` |
| `I2C1` | `+3,3 V`, `GND`, `I2C_SDA`, `I2C_SCL` |
| `SPI1` | `+3,3 V`, `GND`, `SPI_MOSI`, `SPI_MISO`, `SPI_SCLK`, `SPI_CE0`, `SPI_CE1` |
| `Connector_GPIO1` | `+3,3 V`, `GND`, `A`, `B` |
| `Connector_GPIO2` | `+3,3 V`, `GND`, `J`, `I`, `H` |
| `Connector_GPIO3` | `+5 V`, `GND`, `F`, `G` |
| `Connector_GPIO4` | `+5 V`, `GND`, `E`, `D`, `C` |

Les GPIO de la Raspberry Pi sont en logique **3,3 V** : ne leur appliquez pas directement du 5 V. Vérifiez le schéma et le câblage du HAT avant tout essai. Les lignes SPI, I2C, UART et les GPIO affectés à des fonctions du HAT ne sont pas libres lorsqu'elles sont utilisées par ces périphériques.

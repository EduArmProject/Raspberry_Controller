"""
Arbitration Field 

Bits[3:0] Addresse du moteurs ou de la rapsb

x0 (0000) : Add réserver à la rasp
x1 (0001) : moteur 1 
...

Bits[10:4] de l'id correspond à la fonction à lancer donc 128 possibilités 
Plus c'est petit plus le message sera prioritaire sur la ligne

Donc pour l'instant

x0 --> stop moteur
x1 --> Desactiver les moteurs 
x2 --> faire tourner un moteur de x degres à y fréquence
x3 --> allumer la led en focntion de la payload (led bleu, led verte ou blink)
x127 --> heartbeat 

---------------------------------
Playload Field 

x0 : /
x1 : /
x2:
    10 octets par moteurs (x6) + 4 octets à 0:
    -4 octets angle
    -4 octets vitesse
    -2 octets à 0
x3:
    1 seul octet  trois options
    - 0000 0000  Allummer led verte
    - 0000 0001  Allumer led bleue
    - 1111 1111  Blink leds

"""
import struct

#-----------------------------------------------
# ID 
#-----------------------------------------------

id_broadcast = {
    "stop"        : 0x0F,
    "desactivate" : 0x01F,
    "set_angle"   : 0x02F,
    "led"         : 0x03F,
}

id_individual = {
    "motor_1_stop"        : 0x001,
    "motor_2_stop"        : 0x002,
    "motor_3_stop"        : 0x003,
    "motor_4_stop"        : 0x004,
    "motor_5_stop"        : 0x005,
    "motor_6_stop"        : 0x006,
    "motor_1_desactivate" : 0x011,
    "motor_2_desactivate" : 0x012,
    "motor_3_desactivate" : 0x013,
    "motor_4_desactivate" : 0x014,
    "motor_5_desactivate" : 0x015,
    "motor_6_desactivate" : 0x016,
    "motor_1_set_angle"   : 0x021,
    "motor_2_set_angle"   : 0x022,
    "motor_3_set_angle"   : 0x023,
    "motor_4_set_angle"   : 0x024,
    "motor_5_set_angle"   : 0x025,
    "motor_6_set_angle"   : 0x026,
    "motor_1_leds"        : 0x031,
    "motor_2_leds"        : 0x032,
    "motor_3_leds"        : 0x033,
    "motor_4_leds"        : 0x034,
    "motor_5_leds"        : 0x035,
    "motor_6_leds"        : 0x036,
}

#-----------------------------------------------
# PLAYLOAD 
#-----------------------------------------------

playload_led = {
    "green" : 0x00,
    "blue"  : 0x01,
    "blink" : 0xFF
}


MOTOR_COUNT = 6
SLOT_SIZE = 10
MOVE_SIZE = 12
MOVE_ALL_SIZE = 64

# Playload for motors
# angle int32 + speed uint32 + 2 byte at 0
def format_playload_motor(angle_deg, speed_sps):
    angle_mdeg = int(round(angle_deg * 1000))
    return struct.pack("<iI2x", angle_mdeg, int(speed_sps))

"""
angles_deg = range(-180, 181, 5)
speeds_sps = [250, 500, 1000, 2000, 4000]


def build_move_payload(angle_deg, speed_sps):
    return struct.pack("<iI4x", angle_deg * 1000, speed_sps)


playload_move = {
    f"{angle}deg_{speed}sps": build_move_payload(angle, speed)
    for angle in angles_deg
    for speed in speeds_sps
}

slot_20deg_1000ps = struct.pack("<iI2x", 180 * 1000, 4000)
playload_move["all_20deg_1000ps"] = slot_20deg_1000ps * 6 + bytes(4)

"""
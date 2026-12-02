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

x0 : 
x1 :
x2:
x3:
    1 seul octet  trois options
    - 0000 0000  Allummer led verte
    - 0000 0001  Allumer led bleue
    - 1111 1111  Blink leds

"""


#-----------------------------------------------
# ID 
#-----------------------------------------------

id_broadcast = {
    "stop"        : 0x000,
    "desactivate" : 0x001,
    "set_angle"   : 0x002,
    "led"         : 0x003,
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
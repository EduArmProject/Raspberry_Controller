
import can 
from CAN.Trames_CAN import id_individual, id_broadcast
from CAN.Trames_CAN import playload_led, playload_move

def get_arbitration_field(id):
    if id in id_broadcast:
        return id_broadcast[id]
    elif id in id_individual:
        return id_individual[id]
    else:
        print("ID inconnu : ", id)
        return None

def get_playload_field(playload):
    if playload in playload_led:
        return  [playload_led[playload]]
    elif playload in playload_move:
        return playload_move[playload]
    else:
        print("Playload inconnu : ", playload)
        return None

def trame_can(id, playload):
    id_field = get_arbitration_field(id)
    data = get_playload_field(playload)
    if id_field is not None and data is not None:

        return can.Message(
            arbitration_id=id_field,
            data=data,
            is_extended_id=False,
            is_fd = True
        )
    return None

def send_trame_can(id, playload):
    msg = trame_can(id, playload)
    print(f"Trame CAN : {msg} \n")
    if msg is None:
        print("Erreur : trame invalide")
        return
    # fd = True
    with can.Bus(interface='socketcan', channel='can0', fd=True) as bus:
        try:
            bus.send(msg)
            print(f"Message sent on {bus.channel_info} : {msg}")
        except can.CanError:
            print("Message NOT sent")


def recept_trame_can():
    with can.Bus() as bus:
        for msg in bus:
            print(msg.data)


if __name__ == "__main__":

    id = "led"
    data = "blink"
    send_trame_can(id, data)
    #send_trame_can("set_angle", "all_20deg_1000ps")

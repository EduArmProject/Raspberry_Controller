import can 
from communication_can.message import Message

CHANNEL = 'can0'
INTERFACE = 'socketcan'


class CanBus:
    def __init__(self, channel=CHANNEL, interface=INTERFACE):
        self.channel = channel
        self.interface = interface

    def send_message(self, msg):
        with can.Bus(interface=self.interface, channel=self.channel, fd=True) as bus:
            try:
                bus.send(msg)
                print(f"Message sent on {bus.channel_info} : {msg}")
            except can.CanError:
                print("Message NOT sent")

    def receive_message(self):
        for msg in self.bus:
            print(msg.data)


if __name__ == "__main__":

    
    msg = Message("led", color="blink")
    msg.print_message_can()
    
    c = CanBus()

    c.send_message(msg.message)

    moves = {
    1: (20, 1000),
    2: (-45, 2000),
    3: (90, 1500),
    4: (10, 1000),
    5: (-10, 1000),
    6: (30, 2500),
    }
    #Message("set_angle", moves=moves).print_message_can()
    #c.send_message(Message("set_angle", moves=moves).message)
    
    #send_trame_can(id, data)
    #send_trame_can("set_angle", "all_20deg_1000ps")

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

    id = "led"
    data = "blink"
    
    msg = Message(id, data)
    msg.print_message_can()
    
    c = CanBus()
    c.send_message(msg.message)
    #send_trame_can(id, data)
    #send_trame_can("set_angle", "all_20deg_1000ps")

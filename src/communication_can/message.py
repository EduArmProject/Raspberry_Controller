import can 
from communication_can.Trames_CAN import id_individual, id_broadcast
from communication_can.Trames_CAN import playload_led, playload_move


class Message:
    def __init__(self, raw_id, raw_data):
        self.raw_id = raw_id
        self.raw_data = raw_data
        
        self.id = self.get_id()
        self.data = self.get_data()
        self.message = self.message_can()
        
    def get_id(self):
        if self.raw_id in id_broadcast:
            return id_broadcast[self.raw_id]
        elif raw_id in id_individual:
            return id_individual[self.raw_id]
        else:
            print("ID inconnu : ", self.raw_id)
            return None

    def get_data(self):
        if self.raw_data in playload_led:
            return [playload_led[self.raw_data]]
        elif self.raw_data in playload_move:
            return playload_move[self.raw_data]
        else:
            print("Playload inconnu : ", self.playload)
            return None

    def message_can(self):
        if self.id is not None and self.data is not None:

            return can.Message(
                arbitration_id=self.id,
                data=self.data,
                is_extended_id=False,
                is_fd = True
            )
        return None
    
    def print_message_can(self):
        if self.message is None:
            print("Erreur message :", self.message)
            return

        print(f"Message CAN : {self.message}")

if __name__ == "__main__":
    id = "led"
    data = "blink"
    
    msg = Message(id, data)
    msg.print_message_can()

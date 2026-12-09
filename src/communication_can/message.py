import can 
from communication_can.Trames_CAN import id_individual, id_broadcast
from communication_can.Trames_CAN import playload_led
from communication_can.Trames_CAN import format_playload_motor
from communication_can.Trames_CAN import MOTOR_COUNT, SLOT_SIZE, MOVE_SIZE, MOVE_ALL_SIZE

class Message:
    def __init__(self, action, motor=None, angle=None, speed=None, color=None, moves=None):
        self.action = action # "stop" / "desactivate" / "led" / "set_motors""
        self.motor = motor
        self.angle = angle
        self.speed = speed 
        self.color = color
        self.moves = moves

        self.raw_id = self.get_raw_id()
        self.id = self.get_id()
        self.data = self.get_data()
        self.message = self.message_can()

    def get_raw_id(self):
        if self.motor is None:
            return self.action
        return f"motor_{self.motor}_{self.action}".replace("_led", "_leds")

    def get_id(self):
        if self.raw_id in id_broadcast:
            return id_broadcast[self.raw_id]
        elif self.raw_id in id_individual:
            return id_individual[self.raw_id]
        else:
            print("ID unknown : ", self.raw_id)
            return None

    def get_data(self):
        if self.action == "stop":
            return "Try again"

        if self.action == "desactivate":
            return "Try again"

        if self.action == "led":
            if self.color in playload_led:
                return bytes([playload_led[self.color]])
            print("Playload unknown : ", self.color)
            return None

        if self.action == "set_angle":
            if self.motor is not None:
                return self.get_data_one_motor()
            return self.get_data_all_motors()

        print("Action inconnue : ", self.action)
        return None

    def get_data_one_motor(self):
        if self.angle is None or self.speed is None:
            print("angle et speed sont obligatoires")
            return None
        return format_playload_motor(self.angle, self.speed) + bytes(MOVE_SIZE - SLOT_SIZE)

    def get_data_all_motors(self):
        if not self.moves:
            print("moves est obligatoire en broadcast")
            return None

        payload = bytearray(MOVE_ALL_SIZE)
        for motor in self.moves:
            if not 1 <= motor <= MOTOR_COUNT:
                print("Moteur invalide : ", motor)
                return None
            angle = self.moves[motor][0]
            speed = self.moves[motor][1]
            offset = (motor - 1) * SLOT_SIZE
            payload[offset:offset + SLOT_SIZE] = format_playload_motor(angle, speed)
        return bytes(payload)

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
    #Message("set_angle", motor=1, angle=20, speed=1000).print_message_can()
    Message("set_angle", moves={1: (20, 1000), 2: (-45, 2000)}).print_message_can()

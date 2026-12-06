import secrets
import string



class RoomManager:

    def __init__(self):
        self.rooms = {}
        
    def create_room(self):

        while True:    
            code = self.generate_code()
            if code not in self.rooms:
                break

        self.rooms[code] = {'users':[],'messages':[]}

        return code

    def get_room(self,code):

        if code not in self.rooms:
            return False

        else:
            return self.rooms.get(code)

    def can_join_room(self,code):
        if (code in self.rooms) and (len(self.rooms[code]['users']) < 2 ):
            return True
        return False

    def leave_room(self):
        pass

    def generate_code(self):
        characters = string.ascii_uppercase + string.digits
        room_code = ''.join(secrets.choice(characters) for _ in range(6))
        return room_code

manager = RoomManager()


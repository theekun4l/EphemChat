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

    def leave_room(self):
        pass

    def generate_code(self):
        characters = string.ascii_uppercase + string.digits
        room_code = ''.join(secrets.choice(characters) for _ in range(6))
        return room_code

manager = RoomManager()

while True:
    user = input("1/2:" )
    if user  == "1":
        code  = manager.create_room()
        print("Room created successfully!! room code:",code)
    else:
        while True:
            c = input(":")
            if flag := manager.get_room(c):
                print("Room joined  successfully")
                break
            else:

                print("try again")                

import json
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

        self.rooms[code] = {'users':{},'messages':[]}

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

    async def leave_room(self, code):
        print("Destroying room:", code)
        room = self.rooms.pop(code, None)

        if room is None:
            return

        print("Room removed successfully")

        for user in room['users'].values():
            try:
                await user.send_text(json.dumps({
                "type": "room",
                "status": "destroyed",
                "message": "Your partner has left. Room destroyed."
            }))

                await user.close(code=1000, reason="Room destroyed")

            except Exception:
                pass

    def generate_code(self):
        characters = string.ascii_uppercase + string.digits
        room_code = ''.join(secrets.choice(characters) for _ in range(6))
        return room_code

    async def broadcast(self, code, message, sender):
        room = self.rooms.get(code)

        if room is None:
            return

        for user in room["users"].values():
            if user != message.sender:
                await user.send_text(message)

manager = RoomManager()
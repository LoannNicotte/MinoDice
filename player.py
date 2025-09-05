class Player:

    def __init__(self, player_id, client):
        self.client = client
        self.id = player_id
        self.pseudo = ""


    def to_Json(self):
        return {
                "id": self.id,
                "pseudo": self.pseudo,
                }

    def from_Json(self, json):
        self.id = json["id"]
        self.pseudo = json["pseudo"]

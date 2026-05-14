class User:
    def __init__(self, id, name, friends):
        self.id = id
        self.name = name
        self.friends = friends

class FriendSuggestionEngine:
    def __init__(self, users):
        self.users = users

    def suggest_friends(self, user_id):
        user = next((u for u in self.users if u.id == user_id), None)
        if user is None:
            return []
        suggested_friends = []
        for other_user in self.users:
            if other_user.id != user_id and other_user not in user.friends:
                mutual_friends = len(set(user.friends) & set(other_user.friends))
                suggested_friends.append((other_user, mutual_friends))
        suggested_friends.sort(key=lambda x: x[1], reverse=True)
        return [u[0] for u in suggested_friends]

class SocialNetwork:
    def __init__(self):
        self.users = []
        self.engine = None

    def add_user(self, id, name, friends=None):
        if friends is None:
            friends = []
        self.users.append(User(id, name, friends))
        self.engine = FriendSuggestionEngine(self.users)

    def suggest_friends(self, user_id):
        return self.engine.suggest_friends(user_id)

network = SocialNetwork()
network.add_user(1, "John", [2, 3])
network.add_user(2, "Alice", [1, 3, 4])
network.add_user(3, "Bob", [1, 2, 4])
network.add_user(4, "Charlie", [2, 3])
print([u.name for u in network.suggest_friends(1)])
print([u.name for u in network.suggest_friends(2)])
print([u.name for u in network.suggest_friends(3)])
print([u.name for u in network.suggest_friends(4)])
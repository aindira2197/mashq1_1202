class User:
    role = "member"  # Class atribut

    def __init__(self, username):
        self.username = username

u1 = User("a")
u2 = User("b")
print(u1.role, u2.role)  # member member

User.role = "vip"
print(u1.role, u2.role)  # vip vip


class User:
    def __init__(self, username):
        self.username = username  # Instance atribut

u1 = User("alim")
u2 = User("sara")
u1.username = "alim007"
print(u1.username)  # alim007
print(u2.username)  # sara

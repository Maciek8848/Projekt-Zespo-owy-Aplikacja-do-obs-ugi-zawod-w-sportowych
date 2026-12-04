import database as db
# from database import user

# a:db.statusCode = db.user.add("a", "aaa")

# b = db.user.add("b", "aaa")
# b = db.user.add("c", "aaa")
# b = db.user.add("d", "aaa")

# db.user.alter(2, newPassword="!!!", newLogin="a")
# db.user.delete(3)
# print(db.user.get(None))

# c = db.team.add("team1", 1)
# db.team.alter(1, "aaa")
# db.team.add_user(1, [3,4])
# print(db.team.get_allUser(1))
# db.team.del_user(1, [1,4,3,2])
# db.team.delete(1)
# db.user.delete(1)
# print(c)
def a(a,b):
    print(a+b)

def aa(**arg):
    a(**arg)

aa(a=1, b=3, c=3)
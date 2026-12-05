from . import user
from . import team
from . import tournament
from ._admin import statusCode
from ._admin import reset

# Musisz zmienieć us siebie bo login i password musi być
# ta funkcja przykrywa wszyskie błędy None, 
# więc jak chcesz wiecieć co nie poszło to urzywaj `user.add()`
def add_player(login:str, name:str, password:str):
    try: addRet = user.add(login, name, password)
    except TypeError: return None
    if addRet[1] != statusCode.SUCCESS: return None
    return {"id":addRet[0], "name": name}

# get_player(player_id) -> zawodnik  albo  None jeśli nie istnieje
def get_player(player_id:int):
    getRet = user.get(player_id)
    if not getRet: return None
    return {"id":getRet[0], "name": getRet[2]}

def get_tournament(tournament_id): #-> turniej o podanym id  albo  None jeśli nie istnieje
    getVal = tournament.get(tournament_id)
    if not getVal: return None
    return {
        "id": getVal[0],
        "name": getVal[1],
        "format": getVal[2],
        "state": getVal[3],
        "current_round": getVal[4]
    }

# add_tournament(name, format, state) - tworzy w bazie nowy turniej -> utworzony turniej
def add_tournament(name:str, format:str, state:str, participant_type:str):
    i = tournament.add(name, format, state, participant_type)
    return get_tournament(i[0])

def update_tournament(tournament_id, **fields):
    tournament.alter(tournament_id, **fields)

def add_participant(tournament_id, player_id):
    tournament.add_participant(tournament_id, player_id)

def get_participants(tournament_id):
    l = tournament.get_participants(tournament_id)
    return [
        {"id":id, "name":name} 
        for id, name in l
    ]
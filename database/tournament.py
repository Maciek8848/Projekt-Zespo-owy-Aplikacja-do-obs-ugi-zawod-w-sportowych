from . import _admin
from ._admin import statusCode
import sqlite3

TABLENAME = "tournament"

# participant_type TEXT CHECK (participant_type in ("user", "team"))
def add(name:str, format:str, state:str, participant_type:str) -> tuple[int, statusCode]:
    name = _admin.parseStr(name)
    return _admin.add(
        TABLENAME, 
        ["name", "format", "state", "current_round", "participant_type"],
        [name, format, state, 1, participant_type]
    )

def get(id:int) -> list: 
    return _admin.get(TABLENAME, id, ["name", "format", "state", "current_round", "participant_type"])

def alter(
    id:int,
    name:str|None=None,
    state:str|None=None,
    current_round:int|None = None
): 
    updates = []
    values = []

    if name is not None:
        updates.append("name = ?")
        values.append(_admin.parseStr(name))
    if state is not None:
        updates.append("state = ?")
        values.append(state)
    if current_round is not None:
        updates.append("current_round = ?")
        values.append(current_round)

    if len(values) == 0: return statusCode.SUCCESS

    return _admin.alter(TABLENAME, id, updates, values)
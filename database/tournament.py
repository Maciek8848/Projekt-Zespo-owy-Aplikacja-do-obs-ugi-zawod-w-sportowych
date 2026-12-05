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

def get(id:int) -> tuple: 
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

def add_participant(tournament_id:int, participant_id:int) -> tuple[int, statusCode]:
    retTor = _admin.get(TABLENAME, tournament_id, ["participant_type"])
    if not retTor: return statusCode.NOT_EXIST
    part_type = retTor[1]
    if part_type == "user": 
        return _admin.add("tournament_user", ["id_tournament", "id_user"], [tournament_id, participant_id])
    elif part_type == "team":
        return _admin.add("tournament_teams", ["id_tournament", "id_team"], [tournament_id, participant_id])

def get_participants(id:int) -> list:
    retTor = _admin.get(TABLENAME, id, ["participant_type"])
    if not retTor: []
    part_type = retTor[1]

    tables = {
        "user": ("tournament_user", "id_user"),
        "team": ("tournament_team", "id_team")
    }

    if part_type not in tables: return []

    table, participant_id = tables[part_type]

    query = f"""
        SELECT {participant_id}, name
        FROM tournament
        JOIN {table} ON id = id_tournament
        WHERE id_tournament = ?
    """

    with sqlite3.connect(_admin.databaseName) as conn:
        cursor = conn.cursor()

        cursor.execute(query, [id])
        data = cursor.fetchall()

    return data
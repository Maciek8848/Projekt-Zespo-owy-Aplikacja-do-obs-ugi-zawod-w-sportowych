from . import _admin
from . import tournament
from ._admin import statusCode
import sqlite3

def add(id_tournament:int, round:int) -> tuple[int, statusCode]:
    return _admin.add("math", ["id_tournament","round"], [id_tournament, round])

def add_participant(id:int, participant_id:list[int]) -> statusCode:
    id_tournament = _admin.get("math", id, ["id_tournament"])
    if not id_tournament: return statusCode.NOT_EXIST
    id_tournament = id_tournament[0]

    alowId = tournament.get_participants(id_tournament)
    if not (set(participant_id) <= set(alowId)): return statusCode.NOT_EXIST

    retCode = statusCode.SUCCESS
    with sqlite3.connect(_admin.databaseName) as conn:
        cursor = conn.cursor()
        try:
            conn.execute("PRAGMA foreign_keys = ON")
            val = [(id, i) for i in participant_id]
            query = f"INSERT INTO match_list (id_match, id_participant) VALUES {','.join(["(?,?)"]*len(participant_id))}"
            cursor.execute(query, val)
            conn.commit()
        except sqlite3.IntegrityError as e:
            conn.rollback()
            if e.sqlite_errorname == "SQLITE_CONSTRAINT_UNIQUE": retCode = statusCode.EXIST
            elif e.sqlite_errorname == "SQLITE_CONSTRAINT_FOREIGNKEY": retCode = statusCode.NOT_EXIST
            else: raise

    return retCode

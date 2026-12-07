import pytest
import app

PRINT_SIMULATION = True # trzeba pytest -s żeby wypisywało

def test_simulated_tournament():
    db = app.DatabaseMock()
    service = app.TournamentService(db, app.ROUND_GENERATORS)

    tournament = service.create_tournament("Drabinka testowa", "knockout")
    t_id = tournament["id"]
    assert db.get_tournament(t_id)["state"] == app.STATE_REGISTRATION

    for name in ["A", "B", "C", "D", "E"]:
        player = db.add_player(name)
        service.register_player(t_id, player["id"])

    service.start_tournament(t_id)
    assert db.get_tournament(t_id)["state"] == app.STATE_IN_PROGRESS

    while db.get_tournament(t_id)["state"] == app.STATE_IN_PROGRESS:
        current_round = db.get_tournament(t_id)["current_round"]

        if PRINT_SIMULATION: 
            print(f"Runda {current_round}:")

        for match in db.get_matches(t_id):
            if match["round"] == current_round:
                if not match["finished"]:
                    service.submit_result(match["id"], [0, 2]) #każdemu meczowi wynik 0:2
                    match = db.get_match(match["id"])

                if PRINT_SIMULATION:
                    print(f"  mecz id={match['id']}: p_ids={match['player_ids']}, wynik {match['scores']}")
                if current_round == 3: #wyniki są hardcoded więc wiemy kto powinien dojść do finału
                    assert match["player_ids"] == [db.get_participants(t_id)[3]["id"], db.get_participants(t_id)[4]["id"]]
                    
        service.advance_round(t_id)

    if PRINT_SIMULATION: 
        print("Stan turnieju:", db.get_tournament(t_id)["state"])
    assert db.get_tournament(t_id)["state"] == app.STATE_FINISHED
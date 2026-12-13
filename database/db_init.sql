PRAGMA foreign_keys = ON;

CREATE TABLE user (
    id       INTEGER PRIMARY KEY,
    login    TEXT UNIQUE,
    password TEXT,
    name     TEXT
);

CREATE TABLE team (
    id   INTEGER PRIMARY KEY,
    name TEXT UNIQUE
);

CREATE TABLE team_user (
    id_user   INTEGER,
    id_team   INTEGER,
    permition INTEGER not NULL,
    FOREIGN KEY(id_user) REFERENCES user(id),
    FOREIGN KEY(id_team) REFERENCES team(id),
    UNIQUE (id_user, id_team)
);

CREATE TABLE tournament (
    id               INTEGER PRIMARY KEY,
    name             TEXT UNIQUE,
    format           TEXT,
    state            TEXT,
    current_round    INTEGER,
    participant_type TEXT CHECK (participant_type in ("user", "team"))
);

CREATE TABLE tournament_user (
    id_tournament INTEGER,
    id_user       INTEGER,
    FOREIGN KEY(id_tournament) REFERENCES tournament(id),
    FOREIGN KEY(id_user)       REFERENCES user(id),
    UNIQUE (id_user, id_tournament)
);

CREATE TABLE tournament_team (
    id_tournament INTEGER,
    id_team       INTEGER,
    FOREIGN KEY(id_tournament) REFERENCES tournament(id),
    FOREIGN KEY(id_team)       REFERENCES team(id),
    UNIQUE (id_team, id_tournament)
);

CREATE TABLE match (
    id            INTEGER PRIMARY KEY,
    id_tournament INTEGER,
    finished      BOOLEAN DEFAULT FALSE,
    round         INTEGER,
    FOREIGN KEY(id_tournament) REFERENCES tournament(id)
);

CREATE TABLE match_list (
    id_match       INTEGER,
    id_participant INTEGER, -- !!! niebezbieczne python musi zabezpieczyć to
    score          REAL DEFAULT 0.0,
    FOREIGN KEY(id_match) REFERENCES match(id),
    UNIQUE (id_match, id_participant)
);

-- TODO zrobić poprawne treegery do czyszczenia

CREATE TRIGGER validate_tournament_user
BEFORE INSERT ON tournament_user
FOR EACH ROW
WHEN (
    SELECT participant_type
    FROM tournament
    WHERE id = NEW.id_tournament
) != 'user'
BEGIN
    SELECT RAISE(ABORT, 'Tournament accepts teams, not users');
END;

CREATE TRIGGER validate_tournament_team
BEFORE INSERT ON tournament_team
FOR EACH ROW
WHEN (
    SELECT participant_type
    FROM tournament
    WHERE id = NEW.id_tournament
) != 'team'
BEGIN
    SELECT RAISE(ABORT, 'Tournament accepts users, not teams');
END;

CREATE TRIGGER delete_team
AFTER DELETE ON team
FOR EACH ROW
BEGIN
    DELETE FROM team_user
    WHERE id_team = OLD.id;
END;

CREATE TRIGGER delete_user
AFTER DELETE ON user
FOR EACH ROW
BEGIN
    DELETE FROM team_user
    WHERE id_user = OLD.id;
END;
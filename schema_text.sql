CREATE TABLE messages (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    author      TEXT    NOT NULL,
    source      TEXT    NOT NULL,
    date        TEXT    NOT NULL,
    information TEXT    NOT NULL,
    UNIQUE (
        author,
        source,
        date,
        information
    )
);

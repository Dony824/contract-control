-- Логическая схема базы данных

CREATE TABLE counterparty (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    inn TEXT
);

CREATE TABLE contract (
    id INTEGER PRIMARY KEY,
    number TEXT NOT NULL,
    counterparty INTEGER REFERENCES counterparty(id),
    sign_date DATE NOT NULL,
    due_date DATE NOT NULL,
    amount NUMERIC(15,2),
    status TEXT CHECK (
        status IN ('active', 'done', 'overdue')
    )
);
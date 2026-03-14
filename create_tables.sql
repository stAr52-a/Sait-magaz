
CREATE TABLE PaymentType (
    Id INTEGER PRIMARY KEY,
    Name TEXT
);

CREATE TABLE Product (
    Id INTEGER PRIMARY KEY,
    Name TEXT,
    Photos TEXT,
    Type TEXT,
    Cost REAL,
    Description TEXT
);

-- ... и так далее для всех таблиц

CREATE TABLE IF NOT EXISTS investidor (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(30) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha VARCHAR(255) NOT NULL
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_investidor_username_unique
    ON investidor(username);

CREATE UNIQUE INDEX IF NOT EXISTS idx_investidor_email_unique
    ON investidor(email);

CREATE TABLE IF NOT EXISTS operacao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    investidor_id INTEGER NOT NULL,
    data DATE NOT NULL,
    ativo VARCHAR(6) NOT NULL,
    quantidade INTEGER NOT NULL,
    valor_unitario DECIMAL(12,2) NOT NULL,
    tipo_operacao VARCHAR(10) NOT NULL,
    valor_bruto DECIMAL(12,2) NOT NULL,
    taxas DECIMAL(12,2) NOT NULL,
    valor_liquido DECIMAL(12,2) NOT NULL,

    FOREIGN KEY (investidor_id) REFERENCES investidor(id)
);

UPDATE sqlite_sequence
SET seq = 999999999
WHERE name = 'operacao' AND seq < 999999999;

INSERT INTO sqlite_sequence (name, seq)
SELECT 'operacao', 999999999
WHERE NOT EXISTS (
    SELECT 1 FROM sqlite_sequence WHERE name = 'operacao'
);

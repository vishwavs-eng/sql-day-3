-- pgvector in PostgreSQL
CREATE EXTENSION IF NOT EXISTS vector;

DROP TABLE IF EXISTS items;
CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    embedding vector(3)
);

INSERT INTO items (name, embedding) VALUES
('Item A', '[1,1,1]'),
('Item B', '[1,2,3]'),
('Item C', '[5,5,5]'),
('Item D', '[2,2,2]');

-- Nearest row to [1,2,3] using <->
SELECT name, embedding <-> '[1,2,3]' AS distance
FROM items
ORDER BY embedding <-> '[1,2,3]'
LIMIT 1;

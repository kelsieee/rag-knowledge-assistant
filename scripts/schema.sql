CREATE TABLE IF NOT EXISTS chunks (
    id SERIAL PRIMARY KEY,
    chapter INT NOT NULL,
    section_title TEXT NOT NULL,
    url TEXT NOT NULL,
    chunk_index INT NOT NULL,
    content TEXT NOT NULL,
    embedding vector(384) NOT NULL
);

-- Enable the pgvector extension for vector similarity search
CREATE EXTENSION IF NOT EXISTS vector;

-- Create the documents table
CREATE TABLE IF NOT EXISTS documents (
    document_id UUID PRIMARY KEY,
    content TEXT NOT NULL,
    source_path TEXT NOT NULL,
    document_type VARCHAR(50) NOT NULL,
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb
);

-- Create the chunks table
CREATE TABLE IF NOT EXISTS chunks (
    chunk_id UUID PRIMARY KEY,
    document_id UUID NOT NULL,
    content TEXT NOT NULL,
    chunk_index INTEGER NOT NULL,
    embedding VECTOR(768),
    metadata JSONB NOT NULL DEFAULT '{}'::jsonb,

    -- Link every chunk to its source document
    CONSTRAINT fk_chunks_document
        FOREIGN KEY (document_id)
        REFERENCES documents(document_id)
        ON DELETE CASCADE,

    -- Prevent duplicate chunk positions within one document
    CONSTRAINT unique_document_chunk_index
        UNIQUE (document_id, chunk_index)
);

-- Create an index for faster document-to-chunks lookup
CREATE INDEX IF NOT EXISTS chunks_document_id_idx
ON chunks (document_id);

-- Create an HNSW index for cosine distance search
CREATE INDEX IF NOT EXISTS chunks_embedding_hnsw_idx
ON chunks
USING hnsw (embedding vector_cosine_ops);
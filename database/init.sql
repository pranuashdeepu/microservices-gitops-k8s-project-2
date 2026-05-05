CREATE TABLE IF NOT EXISTS users (
    id    SERIAL PRIMARY KEY,
    name  VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    role  VARCHAR(50)  DEFAULT 'user'
);

INSERT INTO users (name, email, role) VALUES
    ('Praneeth Reddy', 'praneeth@example.com', 'admin'),
    ('Demo User',      'demo@example.com',     'user'),
    ('Test User',      'test@example.com',      'user')
ON CONFLICT (email) DO NOTHING;

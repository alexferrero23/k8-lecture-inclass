CREATE TABLE dogs (
    id UUID PRIMARY KEY,
    name TEXT,
    sex TEXT,
    birthdate TIMESTAMP,
    condition TEXT,
    breed TEXT,
    color TEXT,
    weight JSONB,
    feeding JSONB,
    activity JSONB,
    is_vaccinated BOOLEAN
);

-- Create pipeline database for project data (runs on first init)
SELECT 'CREATE DATABASE pipeline_db'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'pipeline_db')\gexec

-- 01_create_db.sql
IF DB_ID('FitnessAnalytics') IS NULL
BEGIN
    CREATE DATABASE FitnessAnalytics;
END
GO

-- 02_create_tables.sql
USE FitnessAnalytics;
GO

IF OBJECT_ID('dbo.FitnessDaily','U') IS NOT NULL DROP TABLE dbo.FitnessDaily;
CREATE TABLE dbo.FitnessDaily (
    user_id INT NOT NULL,
    date DATE NOT NULL,
    steps INT NOT NULL,
    active_minutes INT NOT NULL,
    calories_burned INT NOT NULL,
    workouts INT NOT NULL,
    workout_type NVARCHAR(20) NOT NULL,
    weight_kg DECIMAL(5,1) NOT NULL,
    height_cm INT NOT NULL,
    age INT NOT NULL,
    gender CHAR(1) NOT NULL,
    resting_hr INT NOT NULL,
    vo2_estimate DECIMAL(4,1) NOT NULL,
    recommendation_click BIT NOT NULL
);
GO

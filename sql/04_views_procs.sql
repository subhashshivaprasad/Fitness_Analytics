-- 04_views_procs.sql
USE FitnessAnalytics;
GO

IF OBJECT_ID('dbo.vw_UserWeek','V') IS NOT NULL DROP VIEW dbo.vw_UserWeek;
GO
CREATE VIEW dbo.vw_UserWeek AS
SELECT
    user_id,
    DATEADD(DAY, - (DATEPART(WEEKDAY, date) - 1), CAST(date AS DATETIME)) AS week_start,
    AVG(CAST(steps AS FLOAT)) AS steps_avg,
    AVG(CAST(active_minutes AS FLOAT)) AS active_minutes_avg,
    AVG(CAST(calories_burned AS FLOAT)) AS calories_burned_avg,
    SUM(workouts) AS workouts_sum,
    AVG(CAST(resting_hr AS FLOAT)) AS resting_hr_avg,
    AVG(CAST(vo2_estimate AS FLOAT)) AS vo2_estimate_avg,
    AVG(CAST(recommendation_click AS FLOAT)) AS recommendation_click_rate
FROM dbo.FitnessDaily
GROUP BY user_id, DATEADD(DAY, - (DATEPART(WEEKDAY, date) - 1), CAST(date AS DATETIME));
GO

-- Example KPI proc
IF OBJECT_ID('dbo.usp_TopUnderEngaged','P') IS NOT NULL DROP PROCEDURE dbo.usp_TopUnderEngaged;
GO
CREATE PROCEDURE dbo.usp_TopUnderEngaged @TopN INT = 50 AS
BEGIN
    SET NOCOUNT ON;
    SELECT TOP(@TopN) *
    FROM dbo.vw_UserWeek
    ORDER BY active_minutes_avg ASC, steps_avg ASC;
END
GO

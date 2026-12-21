WITH bus AS(
    SELECT
    person_name, 
    SUM(weight) OVER(ORDER BY turn) AS total_weight
    FROM 
    Queue
)
SELECT 
 person_name
FROM 
 bus
WHERE total_weight <= 1000
ORDER BY total_weight DESC
LIMIT 1;
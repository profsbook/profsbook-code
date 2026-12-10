-- 1. Look at the first rows
SELECT * FROM passengers LIMIT 5;

-- 2. Pick columns and filter rows
SELECT passenger_id, sex, age, fare FROM passengers WHERE age < 10 AND pclass = 1;

-- 3. Sort: the five highest fares
SELECT passenger_id, pclass, fare FROM passengers ORDER BY fare DESC LIMIT 5;

-- 4. Summary numbers in one query
SELECT COUNT(*) AS passengers, ROUND(AVG(age), 1) AS avg_age, ROUND(AVG(fare), 2) AS avg_fare, SUM(survived) AS survivors FROM passengers;

-- 5. Missing values
SELECT COUNT(*) - COUNT(age) AS missing_age, COUNT(*) - COUNT(deck) AS missing_deck FROM passengers;

-- 6. GROUP BY: survival rate by sex
SELECT sex, COUNT(*) AS passengers, ROUND(100.0 * AVG(survived), 1) AS survival_pct FROM passengers GROUP BY sex;

-- 7. GROUP BY two columns
SELECT pclass, sex, ROUND(100.0 * AVG(survived), 1) AS survival_pct FROM passengers GROUP BY pclass, sex ORDER BY pclass, sex;

-- 8. HAVING: filter groups, not rows
SELECT deck, COUNT(*) AS passengers FROM passengers WHERE deck IS NOT NULL GROUP BY deck HAVING COUNT(*) >= 30 ORDER BY passengers DESC;

-- 9. CASE WHEN: make your own categories
SELECT CASE WHEN age IS NULL THEN 'unknown' WHEN age < 18 THEN 'child' WHEN age < 60 THEN 'adult' ELSE 'senior' END AS age_group,
       COUNT(*) AS passengers, ROUND(100.0 * AVG(survived), 1) AS survival_pct
FROM passengers GROUP BY age_group ORDER BY survival_pct DESC;

-- 10. JOIN: add the port name from a second table
SELECT ports.town, ports.country, COUNT(*) AS passengers, ROUND(100.0 * AVG(survived), 1) AS survival_pct
FROM passengers JOIN ports ON passengers.embarked = ports.code GROUP BY ports.town ORDER BY passengers DESC;

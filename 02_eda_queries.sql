-- =============================================================================
-- NHIS 2024 EDA SQL Queries - WORKING VERSION
-- All column names use UPPERCASE with double quotes
-- =============================================================================

-- Query 1: Basic Overview
SELECT 
    'Total Records' as metric,
    COUNT(*) as value
FROM nhis_adult_2024
UNION ALL
SELECT 
    'Total Columns' as metric,
    COUNT(*) as value
FROM information_schema.columns 
WHERE table_name = 'nhis_adult_2024';

-- Query 2: Target Variable Distribution
SELECT 
    "CHDEV_A" as chd_status,
    COUNT(*) as count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage
FROM nhis_adult_2024
WHERE "CHDEV_A" IS NOT NULL
GROUP BY "CHDEV_A"
ORDER BY "CHDEV_A";

-- Query 3: Age Distribution with CHD Prevalence
SELECT 
    CASE 
        WHEN "AGEP_A" < 30 THEN '18-29'
        WHEN "AGEP_A" BETWEEN 30 AND 39 THEN '30-39'
        WHEN "AGEP_A" BETWEEN 40 AND 49 THEN '40-49'
        WHEN "AGEP_A" BETWEEN 50 AND 59 THEN '50-59'
        WHEN "AGEP_A" BETWEEN 60 AND 69 THEN '60-69'
        WHEN "AGEP_A" >= 70 THEN '70+'
        ELSE 'Unknown'
    END as age_group,
    COUNT(*) as count,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as chd_prevalence_pct
FROM nhis_adult_2024
WHERE "AGEP_A" IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- Query 4: Sex Distribution
SELECT 
    CASE 
        WHEN "SEX_A" = 1 THEN 'Male'
        WHEN "SEX_A" = 2 THEN 'Female'
        ELSE 'Unknown'
    END as sex,
    COUNT(*) as count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as chd_prevalence_pct
FROM nhis_adult_2024
WHERE "SEX_A" IS NOT NULL
GROUP BY "SEX_A"
ORDER BY "SEX_A";

-- Query 5: Regional Distribution
SELECT 
    CASE 
        WHEN "REGION" = 1 THEN 'Northeast'
        WHEN "REGION" = 2 THEN 'Midwest'
        WHEN "REGION" = 3 THEN 'South'
        WHEN "REGION" = 4 THEN 'West'
        ELSE 'Unknown'
    END as region,
    COUNT(*) as count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as chd_prevalence_pct
FROM nhis_adult_2024
WHERE "REGION" IS NOT NULL
GROUP BY "REGION"
ORDER BY "REGION";

-- Query 6: Health Status Distribution
SELECT 
    CASE 
        WHEN "PHSTAT_A" = 1 THEN 'Excellent'
        WHEN "PHSTAT_A" = 2 THEN 'Very Good'
        WHEN "PHSTAT_A" = 3 THEN 'Good'
        WHEN "PHSTAT_A" = 4 THEN 'Fair'
        WHEN "PHSTAT_A" = 5 THEN 'Poor'
        ELSE 'Unknown'
    END as health_status,
    COUNT(*) as count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as chd_prevalence_pct
FROM nhis_adult_2024
WHERE "PHSTAT_A" IS NOT NULL
GROUP BY "PHSTAT_A"
ORDER BY "PHSTAT_A";

-- Query 7: Chronic Conditions Prevalence
SELECT 
    'Diabetes' as condition,
    SUM(CASE WHEN "DIBEV_A" = 1 THEN 1 ELSE 0 END) as count,
    ROUND(100.0 * SUM(CASE WHEN "DIBEV_A" = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as prevalence_pct
FROM nhis_adult_2024
UNION ALL
SELECT 
    'Hypertension' as condition,
    SUM(CASE WHEN "HYPEV_A" = 1 THEN 1 ELSE 0 END) as count,
    ROUND(100.0 * SUM(CASE WHEN "HYPEV_A" = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as prevalence_pct
FROM nhis_adult_2024
UNION ALL
SELECT 
    'Asthma' as condition,
    SUM(CASE WHEN "ASEV_A" = 1 THEN 1 ELSE 0 END) as count,
    ROUND(100.0 * SUM(CASE WHEN "ASEV_A" = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as prevalence_pct
FROM nhis_adult_2024
UNION ALL
SELECT 
    'Coronary Heart Disease' as condition,
    SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END) as count,
    ROUND(100.0 * SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as prevalence_pct
FROM nhis_adult_2024
ORDER BY prevalence_pct DESC;

-- Query 8: Comorbidity Analysis
SELECT 
    (CASE WHEN "DIBEV_A" = 1 THEN 1 ELSE 0 END +
     CASE WHEN "HYPEV_A" = 1 THEN 1 ELSE 0 END +
     CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END +
     CASE WHEN "ASEV_A" = 1 THEN 1 ELSE 0 END) as num_chronic_conditions,
    COUNT(*) as count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER(), 2) as percentage
FROM nhis_adult_2024
GROUP BY 1
ORDER BY 1;

-- Query 9: Comorbidity: CHD Co-occurrence with Other Conditions
SELECT 
    'CHD & Diabetes' as comorbidity,
    SUM(CASE WHEN "CHDEV_A" = 1 AND "DIBEV_A" = 1 THEN 1 ELSE 0 END) as count,
    ROUND(100.0 * SUM(CASE WHEN "CHDEV_A" = 1 AND "DIBEV_A" = 1 THEN 1 ELSE 0 END) / 
          NULLIF(SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END), 0), 2) as pct_of_chd_patients
FROM nhis_adult_2024
UNION ALL
SELECT 
    'CHD & Hypertension' as comorbidity,
    SUM(CASE WHEN "CHDEV_A" = 1 AND "HYPEV_A" = 1 THEN 1 ELSE 0 END) as count,
    ROUND(100.0 * SUM(CASE WHEN "CHDEV_A" = 1 AND "HYPEV_A" = 1 THEN 1 ELSE 0 END) / 
          NULLIF(SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END), 0), 2) as pct_of_chd_patients
FROM nhis_adult_2024;

-- Query 10: Age-Stratified Risk Analysis
SELECT 
    CASE 
        WHEN "AGEP_A" < 40 THEN 'Under 40'
        WHEN "AGEP_A" BETWEEN 40 AND 59 THEN '40-59'
        WHEN "AGEP_A" >= 60 THEN '60+'
        ELSE 'Unknown'
    END as age_category,
    COUNT(*) as total_count,
    SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END) as chd_count,
    ROUND(100.0 * SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as chd_prevalence_pct,
    ROUND(AVG(CASE WHEN "DIBEV_A" = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as diabetes_pct,
    ROUND(AVG(CASE WHEN "HYPEV_A" = 1 THEN 1.0 ELSE 0.0 END) * 100, 2) as hypertension_pct
FROM nhis_adult_2024
WHERE "AGEP_A" IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- Query 11: Summary Statistics by CHD Status
SELECT 
    'Mean Age' as metric,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 THEN "AGEP_A" END), 2) as chd_positive,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 2 THEN "AGEP_A" END), 2) as chd_negative
FROM nhis_adult_2024
WHERE "AGEP_A" IS NOT NULL AND "CHDEV_A" IN (1, 2)
UNION ALL
SELECT 
    'Diabetes Prevalence (%)' as metric,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 AND "DIBEV_A" = 1 THEN 100.0 ELSE 0 END), 2) as chd_positive,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 2 AND "DIBEV_A" = 1 THEN 100.0 ELSE 0 END), 2) as chd_negative
FROM nhis_adult_2024
WHERE "DIBEV_A" IS NOT NULL AND "CHDEV_A" IN (1, 2)
UNION ALL
SELECT 
    'Hypertension Prevalence (%)' as metric,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 1 AND "HYPEV_A" = 1 THEN 100.0 ELSE 0 END), 2) as chd_positive,
    ROUND(AVG(CASE WHEN "CHDEV_A" = 2 AND "HYPEV_A" = 1 THEN 100.0 ELSE 0 END), 2) as chd_negative
FROM nhis_adult_2024
WHERE "HYPEV_A" IS NOT NULL AND "CHDEV_A" IN (1, 2);

-- Query 12: Overall Summary
SELECT 
    COUNT(*) as total_respondents,
    SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END) as chd_cases,
    ROUND(100.0 * SUM(CASE WHEN "CHDEV_A" = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as chd_prevalence_pct,
    ROUND(AVG("AGEP_A"), 1) as avg_age,
    SUM(CASE WHEN "SEX_A" = 1 THEN 1 ELSE 0 END) as male_count,
    SUM(CASE WHEN "SEX_A" = 2 THEN 1 ELSE 0 END) as female_count
FROM nhis_adult_2024;
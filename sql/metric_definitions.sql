-- BigQuery-style user-level metric definitions for a fintech campaign experiment.
-- Replace project, dataset, and table names with production equivalents.

with raw_marketing_ab as (
    select
        cast(`user id` as string) as user_id,
        lower(cast(`test group` as string)) as test_group,
        cast(converted as bool) as converted,
        cast(`total ads` as int64) as total_ads,
        cast(`most ads day` as string) as most_ads_day,
        cast(`most ads hour` as int64) as most_ads_hour
    from `project.raw.marketing_ab`
),

experiment_users as (
    select
        user_id,
        case
            when test_group = 'psa' then 'control'
            when test_group = 'ad' then 'treatment'
        end as variant_role,
        test_group,
        converted,
        total_ads,
        most_ads_day,
        most_ads_hour,
        case
            when total_ads = 0 then '00_none'
            when total_ads between 1 and 5 then '01_1_to_5'
            when total_ads between 6 and 20 then '02_6_to_20'
            when total_ads between 21 and 50 then '03_21_to_50'
            when total_ads > 50 then '04_51_plus'
        end as exposure_bucket
    from raw_marketing_ab
)

select
    user_id,
    variant_role,
    test_group,
    converted,
    total_ads,
    exposure_bucket,
    most_ads_day,
    most_ads_hour
from experiment_users;

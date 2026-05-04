with staged as (
    select *
    from {{ ref('stg_marketing_ab_events') }}
),

bucketed as (
    select
        user_id,
        case
            when test_group = 'psa' then 'control'
            when test_group = 'ad' then 'treatment'
        end as variant_role,
        test_group,
        converted,
        total_ads,
        case
            when total_ads = 0 then '00_none'
            when total_ads between 1 and 5 then '01_1_to_5'
            when total_ads between 6 and 20 then '02_6_to_20'
            when total_ads between 21 and 50 then '03_21_to_50'
            when total_ads > 50 then '04_51_plus'
        end as exposure_bucket,
        most_ads_day,
        most_ads_hour
    from staged
)

select *
from bucketed

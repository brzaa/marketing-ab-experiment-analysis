with experiment_user as (
    select *
    from {{ ref('mart_campaign_experiment_user') }}
),

group_metrics as (
    select
        'overall' as segment_type,
        'all_users' as segment_value,
        test_group,
        count(distinct user_id) as users,
        countif(converted) as conversions,
        avg(cast(converted as int64)) as conversion_rate,
        avg(total_ads) as avg_total_ads
    from experiment_user
    group by test_group
),

day_metrics as (
    select
        'most_ads_day' as segment_type,
        most_ads_day as segment_value,
        test_group,
        count(distinct user_id) as users,
        countif(converted) as conversions,
        avg(cast(converted as int64)) as conversion_rate,
        avg(total_ads) as avg_total_ads
    from experiment_user
    group by most_ads_day, test_group
),

hour_metrics as (
    select
        'most_ads_hour' as segment_type,
        cast(most_ads_hour as string) as segment_value,
        test_group,
        count(distinct user_id) as users,
        countif(converted) as conversions,
        avg(cast(converted as int64)) as conversion_rate,
        avg(total_ads) as avg_total_ads
    from experiment_user
    group by most_ads_hour, test_group
),

exposure_metrics as (
    select
        'exposure_bucket' as segment_type,
        exposure_bucket as segment_value,
        test_group,
        count(distinct user_id) as users,
        countif(converted) as conversions,
        avg(cast(converted as int64)) as conversion_rate,
        avg(total_ads) as avg_total_ads
    from experiment_user
    group by exposure_bucket, test_group
)

select * from group_metrics
union all
select * from day_metrics
union all
select * from hour_metrics
union all
select * from exposure_metrics

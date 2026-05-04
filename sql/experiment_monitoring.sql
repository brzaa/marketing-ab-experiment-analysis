-- BigQuery-style monitoring queries for a fintech marketing A/B experiment.
-- These queries assume a user-level table shaped like sql/metric_definitions.sql.

-- 1. Assignment counts
select
    test_group,
    count(distinct user_id) as users,
    safe_divide(count(distinct user_id), sum(count(distinct user_id)) over ()) as allocation_share
from `project.analytics.campaign_experiment_user`
group by test_group
order by test_group;

-- 2. Primary conversion rate by group
select
    test_group,
    count(distinct user_id) as users,
    countif(converted) as conversions,
    avg(cast(converted as int64)) as conversion_rate,
    avg(total_ads) as avg_total_ads,
    approx_quantiles(total_ads, 100)[offset(50)] as median_total_ads
from `project.analytics.campaign_experiment_user`
group by test_group
order by test_group;

-- 3. Conversion by highest-exposure day
select
    most_ads_day,
    test_group,
    count(distinct user_id) as users,
    countif(converted) as conversions,
    avg(cast(converted as int64)) as conversion_rate
from `project.analytics.campaign_experiment_user`
group by most_ads_day, test_group
order by most_ads_day, test_group;

-- 4. Conversion by highest-exposure hour
select
    most_ads_hour,
    test_group,
    count(distinct user_id) as users,
    countif(converted) as conversions,
    avg(cast(converted as int64)) as conversion_rate
from `project.analytics.campaign_experiment_user`
group by most_ads_hour, test_group
order by most_ads_hour, test_group;

-- 5. Exposure bucket metrics
select
    exposure_bucket,
    test_group,
    count(distinct user_id) as users,
    countif(converted) as conversions,
    avg(cast(converted as int64)) as conversion_rate,
    avg(total_ads) as avg_total_ads
from `project.analytics.campaign_experiment_user`
group by exposure_bucket, test_group
order by exposure_bucket, test_group;

-- 6. SRM input table
select
    test_group,
    count(distinct user_id) as observed_users,
    case
        when test_group = 'ad' then 0.96
        when test_group = 'psa' then 0.04
    end as expected_share,
    sum(count(distinct user_id)) over () * case
        when test_group = 'ad' then 0.96
        when test_group = 'psa' then 0.04
    end as expected_users
from `project.analytics.campaign_experiment_user`
group by test_group
order by test_group;

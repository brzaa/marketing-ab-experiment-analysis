with source as (
    select *
    from {{ source('raw', 'marketing_ab') }}
),

renamed as (
    select
        cast(`user id` as string) as user_id,
        lower(cast(`test group` as string)) as test_group,
        cast(converted as bool) as converted,
        cast(`total ads` as int64) as total_ads,
        cast(`most ads day` as string) as most_ads_day,
        cast(`most ads hour` as int64) as most_ads_hour
    from source
)

select *
from renamed

FROM {{ ref('stg_calls') }} c
LEFT JOIN {{ ref('stg_internet') }} i
    ON c.user_id = i.user_id
    AND c.month = i.month
LEFT JOIN {{ ref('stg_messages') }} m
    ON c.user_id = m.user_id
    AND c.month = m.month
LEFT JOIN {{ source('megaline', 'megaline_users') }} u
    ON c.user_id = u.user_id
LEFT JOIN {{ source('megaline', 'megaline_plans') }} p
    ON u.plan = p.plan_name
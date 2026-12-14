{{ config(materialized='incremental', unique_key='id', incremental_strategy='delete+insert', pre_hook='{{ guard_cutoff() }}') }}

with visible as (
    select id, event_time, observed, version, value,
           row_number() over (partition by id order by observed desc, version desc) as ordinal
    from {{ ref('input_events') }}
    where observed <= {{ var('cutoff') | int }}
)
select id, event_time, observed, version, value, {{ var('cutoff') | int }} as _cutoff
from visible where ordinal = 1

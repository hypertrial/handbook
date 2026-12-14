{% macro guard_cutoff() %}
  select case
    when not exists (select 1 from {{ ref('input_events') }} where observed <= {{ var('cutoff') | int }})
      then error('cutoff must include at least one event')
    {% if is_incremental() %}
    when (select coalesce(max(_cutoff), 0) from {{ this }}) > {{ var('cutoff') | int }}
      then error('incremental cutoff must not decrease')
    when exists (
      select 1 from {{ this }} as current
      where not exists (
        select 1 from {{ ref('input_events') }} as input
        where input.id = current.id
          and input.observed = current.observed
          and input.version = current.version
          and input.event_time = current.event_time
          and input.value = current.value
      )
    ) then error('prior materialized source version is missing')
    {% endif %}
    else true end
{% endmacro %}

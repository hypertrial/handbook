---
id: watermark
term: Watermark
family: data
see: [late-arriving-data, freshness]
---
Definition: A stream processor's running threshold of event-time progress, used to decide when a window is complete and events with earlier event times are treated as late.

Example: With 10 minutes of allowed lateness, a `clicks` event stamped 12:50 sets the watermark to 12:40, so a click stamped 12:25 that arrives at 13:02 is dropped from the closed 12:00-12:30 window.

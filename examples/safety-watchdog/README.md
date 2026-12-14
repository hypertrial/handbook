# Simulated sensor-loss watchdog

Hazard H1 is continued operation after the sensor signal is lost. Control C1 is intended to enter a safe state no later than 1,000 ms after the loss. In this toy model, `True` means the safe-state command is due, while `False` means it is not yet due. Requirement S1 states that the function returns `False` at 999 ms and `True` at 1,000 and 1,001 ms. The clock is simulated as a supplied integer. The function does not issue a command or observe a physical safe state. [Report](report.md)

```sh
python3 -m unittest discover -s examples/safety-watchdog -v
```

The hypothetical system safety owner reviews the result alongside timing and hardware evidence before authorizing a deployment. An intentionally late control is rejected at the deadline. Actual scheduling, sensor detection, hardware and a physical safe state require separate checks. See the [safety track](../../guide/tracks/safety-critical.md).

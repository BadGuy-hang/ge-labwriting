"""Post-freeze stress tests, separate from calibration."""
from challenge import main

if __name__ == "__main__":
    main("probe.psv","probe_negative.psv","probe.csv")

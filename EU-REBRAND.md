# SkyFleet EU (EU rebrand of `xoolive/traffic`)

- **Product name:** SkyFleet EU
- **Fork:** `ashwinsriramoju296/traffic-eu`
- **Upstream:** https://github.com/xoolive/traffic
- **Buyer value:** Turns raw ADS-B tracks into flight-phase evidence for EU air traffic management and airport operations.
- **Licence:** MIT. Notice kept: Copyright (c) 2018 Xavier Olive. Upstream licence file is unchanged. This fork does not claim original authorship of the upstream code.
- **Licence class:** closed-allowed (MIT: closed service allowed, notice kept, no original authorship claimed)
- **What changed versus upstream:** Added EU-REBRAND.md, a standalone flight-phase classifier in eudeploy/flight_phase.py with phase rules (ground, climb, cruise, descent, approach) and a unittest suite in eudeploy/test_flight_phase.py, plus a Dockerfile. Upstream traffic code and licence are unchanged.
- **EU selling note:** Sold to EU ANSPs, airport operators and aviation-data teams that must keep trajectory evidence inside the EU; the image is self-contained and runs offline with no third-party data transfer.

## Upgrade and test
- Module: `eudeploy/` (see file list in the commit).
- Run the test locally: `python3 -m unittest discover -s eudeploy -p "test_*.py" -v`
- `Dockerfile` is committed. It was NOT built here: no Docker daemon is available in this environment.

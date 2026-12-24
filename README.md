# Task 01: Inventory lab assets
Simulated, fictional practice case. No real systems or accounts were accessed.

## Files
- practice-data.csv: supplied data, transcribed from a screenshot
- synthetic-owners.csv: SYNTHETIC owners
- asset-register.csv: the deliverable
- validation-results.csv, T01.log to T03.log: test evidence
- empty-data.csv, unsupplied-asset-owners.csv: deliberately bad test inputs
- build_register.py: the build script

## Workflow (original to output)
practice-data.csv + synthetic-owners.csv -> validate -> group events by asset -> asset-register.csv

## Reproduce
Requires Python 3, standard library only. From this folder run:

    python3 build_register.py

For T02 and T03, run the command shown at the top of each log.

## Assumptions
- The supplied data has no owner field. The brief allows clearly labeled synthetic inputs, so owners are placeholders.
- An asset is each distinct value in the `asset` column.
- services_observed means services that appear in that asset's events, not a confirmed configuration.
- Severity values are counted as supplied. The data has no units.
- No missing values are filled in; the script rejects them.

## Limitations
- Only assets that appear in the event data can be listed.
- Owners are not real and must not be treated as verified.
- Asset type, location and criticality were not supplied, so they are omitted.
- The script does not check severity, event_type or decision against an allowed list.
- The decision column is not analyzed; it is outside an inventory's scope.

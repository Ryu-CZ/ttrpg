"""Phase 3 (key version v3, work in progress; proposal, not canon). Runs etapy_vez.py (v2) first.
Executed by draw.py when ETAPY points here.

Task 004, section 0: no new buildings yet, the geometry equals v2; only the plan title differs.
Brief: work/004-etapa-3/build-brief.md."""
import os
exec(open(os.path.join(os.path.dirname(os.environ['ETAPY']) or '.', 'etapy_vez.py')).read())

PLAN_TITLE = "Svícov – návrh půdorysu v3: etapa 3 (1 jednotka náčrtu = 0,12 m)"

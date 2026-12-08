# Requires: Python 3.9+
# PEP 615: zoneinfo brings the IANA time zone database to the standard library.
# On Windows install the tzdata package: pip install tzdata
from datetime import datetime
from zoneinfo import ZoneInfo

meeting = datetime(2026, 12, 8, 15, 30, tzinfo=ZoneInfo("Asia/Kolkata"))
for zone in ("UTC", "Europe/London", "America/New_York", "Asia/Tokyo"):
    print(f"{zone:18}", meeting.astimezone(ZoneInfo(zone)).strftime("%Y-%m-%d %H:%M %Z"))

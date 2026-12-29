"""extra import"""
from datetime import datetime, timezone

"""time values"""
SECONDS_PER_MINUTE = 60
SECONDS_PER_HOUR = 3600
SECONDS_PER_DAY = 86400

# origin of the timestamps
UTC_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)

# texts of the datetimes made to be read by a user, and the iso text of the same datetime
# the text is in the local time of the computer: it changes from a computer to another, the iso text (in UTC) never changes
LOCAL_DATETIME_KEYS = {
    "strInstantiationDatetime": "instantiationDatetimeIsoFormat",
    "strLastModificationDatetime": "lastModificationDatetimeIsoFormat",
    "strEventDatetime": "eventDatetimeIsoFormat",
    "strMessageDatetime": "messageDatetimeIsoFormat"
}

# formats of the texts made to be read by a user, from the shortest to the longest
TEXT_FORMATS = ["short", "medium", "long", "full"]

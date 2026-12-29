# Référence : Temps

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`TimeTool`](#timetool)

## TimeTool

Fichier : [`classes/tools/timeTools/timeTool.py`](../../../classes/tools/timeTools/timeTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a time tool:
```

**Méthodes ajoutées par cette classe**

#### `get_current_datetime` *(statique)*

```python
get_current_datetime()
```

```text
get the current datetime, in the local time of the computer, without timezone: used for show a datetime to a user
```

Renvoie : datetime

#### `get_current_utc_datetime` *(statique)*

```python
get_current_utc_datetime()
```

```text
get the current datetime in UTC, with its timezone, like all the datetime kept by the core (the same on all the computers of the world)
```

Renvoie : datetime

#### `get_current_timestamp` *(statique)*

```python
get_current_timestamp()
```

```text
get the current timestamp: number of seconds since the 1970-01-01 in UTC
```

Renvoie : float

#### `get_timezone` *(statique)*

```python
get_timezone(timezoneName: str)
```

```text
get a timezone from its name
(Windows does not contain the list of the timezones: without the "tzdata" package of python, only "UTC" is known)
```

Renvoie : timezone (None if the timezone is unknown)

#### `get_available_timezones` *(statique)*

```python
get_available_timezones()
```

```text
get the sorted names of the timezones known by the computer, "UTC" is always known
```

Renvoie : list

#### `get_standard_timezone` *(statique)*

```python
get_standard_timezone()
```

```text
get the timezone of the computer without the summer time
(only used for the dates refused by the system: Windows refuses the dates before 1970)
```

Renvoie : timezone

#### `get_utc_offset` *(statique)*

```python
get_utc_offset(value: datetime = None)
```

```text
get the number of seconds between UTC and the local time of the computer, at a given datetime
(3600 for Paris in winter, 7200 in summer), the current datetime is used by default
```

Renvoie : int (None if the datetime is not usable)

#### `convert_to_utc` *(statique)*

```python
convert_to_utc(value: datetime)
```

```text
convert a datetime to UTC, a datetime without timezone is in the local time of the computer
```

Renvoie : datetime with the UTC timezone (None if the value is not usable)

#### `normalize_datetime` *(statique)*

```python
normalize_datetime(value: datetime)
```

```text
get a datetime in the local time of the computer, without timezone: used for show a datetime to a user
(python can't compare a datetime with a timezone and a datetime without timezone)
```

Renvoie : datetime (None if the value is not usable)

#### `convert_to_timezone` *(statique)*

```python
convert_to_timezone(value: datetime, timezoneName: str)
```

```text
know the date and the hour of an other timezone at a given datetime
(a datetime without timezone is in the local time of the computer)
```

Renvoie : datetime with the timezone (None if the datetime or the timezone is not usable)

#### `convert_from_timezone` *(statique)*

```python
convert_from_timezone(value: datetime, timezoneName: str)
```

```text
know the local datetime of the computer when it is a given date and hour in an other timezone
(the timezone already contained by the datetime is ignored: only its date and its hour are used)
```

Renvoie : datetime (None if the datetime or the timezone is not usable)

#### `datetime_to_timestamp` *(statique)*

```python
datetime_to_timestamp(value: datetime)
```

```text
convert a datetime to a timestamp: number of seconds since the 1970-01-01 in UTC
```

Renvoie : float (None if the value is not usable)

#### `timestamp_to_datetime` *(statique)*

```python
timestamp_to_datetime(timestamp: float)
```

```text
convert a timestamp to a datetime, in the local time of the computer
(the dates before 1970 have a negative timestamp)
```

Renvoie : datetime (None if the value is not usable)

#### `timestamp_to_utc_datetime` *(statique)*

```python
timestamp_to_utc_datetime(timestamp: float)
```

```text
convert a timestamp to a datetime in UTC, with its timezone, like all the datetime kept by the core
(the dates before 1970 have a negative timestamp)
```

Renvoie : datetime with the UTC timezone (None if the value is not usable)

#### `datetime_to_iso_format` *(statique)*

```python
datetime_to_iso_format(value: datetime, useUtc: bool = False)
```

```text
convert a datetime to an iso text, in local time or in UTC
("2026-12-26T14:30:00" in local time, "2026-12-26T13:30:00+00:00" with useUtc: to choose for exchange a datetime with an other computer)
```

Renvoie : str ("" if the value is not usable)

#### `iso_format_to_datetime` *(statique)*

```python
iso_format_to_datetime(isoFormat: str)
```

```text
convert an iso text to a datetime, in the local time of the computer
(without hour in the text, the hour is midnight)
```

Renvoie : datetime (None if the text is not usable)

#### `datetime_to_custom_format` *(statique)*

```python
datetime_to_custom_format(value: datetime, customFormat: str)
```

```text
convert a datetime to a text with a format chosen by the user ("%d/%m/%Y %H:%M")
(a UTC datetime, like all the datetime of the core, is written in the local time of the computer, a datetime of another timezone keeps its hour)
```

Renvoie : str ("" if the value or the format is not usable)

#### `custom_format_to_datetime` *(statique)*

```python
custom_format_to_datetime(text: str, customFormat: str)
```

```text
convert a text to a datetime with a format chosen by the user ("%d/%m/%Y %H:%M")
```

Renvoie : datetime (None if the text does not follow the format)

#### `datetime_to_text` *(statique)*

```python
datetime_to_text(value: datetime, textFormat: str = 'long', language: str = 'fr')
```

```text
get a datetime in a text made to be read by a user: "26 décembre 2026, 14:30:00 +0100"
(a UTC datetime, like all the datetime of the core, is written in the local time of the computer, a datetime of another timezone keeps its hour)
(the difference with UTC is only written by the formats "long" and "full")
```

Renvoie : str ("" if a value is not usable)

#### `get_day_name` *(statique)*

```python
get_day_name(value: datetime, language: str = 'fr')
```

```text
get the name of the day of a datetime: "samedi" (a UTC datetime is read in the local time of the computer)
```

Renvoie : str ("" if a value is not usable)

#### `get_month_name` *(statique)*

```python
get_month_name(value: datetime, language: str = 'fr')
```

```text
get the name of the month of a datetime: "décembre" (a UTC datetime is read in the local time of the computer)
```

Renvoie : str ("" if a value is not usable)

#### `duration_to_text` *(statique)*

```python
duration_to_text(seconds: float, language: str = 'fr')
```

```text
get a duration in a text made to be read by a user: "1 jour, 2 heures, 5 secondes"
(the number and its unit are separated by a non-breaking space)
(the duration is rounded to the second, a negative duration begins by "-")
```

Renvoie : str ("" if a value is not usable)

#### `get_relative_text` *(statique)*

```python
get_relative_text(value: datetime, referenceDatetime: datetime = None, language: str = 'fr')
```

```text
get the approximate position of a datetime from an other one: "il y a 3 heures", "dans 2 jours"
(the current datetime is used by default)
```

Renvoie : str ("" if a value is not usable)

#### `get_seconds_between` *(statique)*

```python
get_seconds_between(startDatetime: datetime, endDatetime: datetime)
```

```text
get the real number of seconds between two datetime, the changes of hour are counted
(negative if the end is before the start)
```

Renvoie : float (None if a datetime is not usable)

#### `split_duration` *(statique)*

```python
split_duration(seconds: float)
```

```text
split a number of seconds in days, hours, minutes and seconds
```

Renvoie : dict (isNegative, days, hours, minutes, seconds) ({} if the value is not usable)

#### `add_duration` *(statique)*

```python
add_duration(value: datetime, days: float = 0, hours: float = 0, minutes: float = 0, seconds: float = 0)
```

```text
add a duration to a datetime, a negative duration is subtracted
(the days keep the same hour even if the summer time begins or ends, the hours, minutes and seconds are really elapsed)
```

Renvoie : datetime in the local time of the computer (None if a value is not usable)

#### `add_months` *(statique)*

```python
add_months(value: datetime, months: int)
```

```text
add months to a datetime, a negative number is subtracted
(the last day of the month is used if the day does not exist: 31 january + 1 month = 28 or 29 february)
```

Renvoie : datetime in the local time of the computer (None if a value is not usable)

#### `is_past` *(statique)*

```python
is_past(value: datetime)
```

```text
know if a datetime is before the current datetime
```

Renvoie : bool (False if the value is not usable)

#### `is_future` *(statique)*

```python
is_future(value: datetime)
```

```text
know if a datetime is after the current datetime
```

Renvoie : bool (False if the value is not usable)

#### `is_between` *(statique)*

```python
is_between(value: datetime, startDatetime: datetime, endDatetime: datetime)
```

```text
know if a datetime is in a period, the start and the end are included
```

Renvoie : bool (False if a value is not usable)

#### `is_same_day` *(statique)*

```python
is_same_day(firstDatetime: datetime, secondDatetime: datetime)
```

```text
know if two datetime are the same day, in the local time of the computer
```

Renvoie : bool (False if a value is not usable)

#### `is_leap_year` *(statique)*

```python
is_leap_year(year: int)
```

```text
know if a year has 366 days
```

Renvoie : bool (False if the year is not usable)

#### `get_days_in_month` *(statique)*

```python
get_days_in_month(year: int, month: int)
```

```text
get the number of days of a month (python knows the years 1 to 9999)
```

Renvoie : int (0 if the year or the month is not usable)

#### `get_week_number` *(statique)*

```python
get_week_number(value: datetime)
```

```text
get the iso number of the week (the weeks begin the monday, the first days of january can be in the week 52 or 53)
```

Renvoie : int (0 if the value is not usable)

#### `get_start_of_day` *(statique)*

```python
get_start_of_day(value: datetime)
```

```text
get the first moment of the day of a datetime, in the local time of the computer
```

Renvoie : datetime (None if the value is not usable)

#### `get_end_of_day` *(statique)*

```python
get_end_of_day(value: datetime)
```

```text
get the last moment of the day of a datetime, in the local time of the computer
```

Renvoie : datetime (None if the value is not usable)

#### `start_chronometer` *(statique)*

```python
start_chronometer()
```

```text
start the measure of a duration
(this value has no meaning alone: it must be given to read_chronometer, a change of hour of the computer never modifies it)
```

Renvoie : float

#### `read_chronometer` *(statique)*

```python
read_chronometer(chronometerStart: float)
```

```text
get the number of seconds since start_chronometer, it can be read several times
```

Renvoie : float (None if the value is not usable)

#### `wait` *(statique)*

```python
wait(seconds: float)
```

```text
wait a number of seconds (the program is stopped during this time)
```

Renvoie : bool (False if the value is not usable: nothing was waited)

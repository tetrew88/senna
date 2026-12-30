# Référence : Temps et tâches programmées

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`ProgrammedTask`](#programmedtask) · [`DailyProgrammedTask`](#dailyprogrammedtask) · [`IntervalProgrammedTask`](#intervalprogrammedtask) · [`ProgrammedTaskTool`](#programmedtasktool) · [`TimeTool`](#timetool)

## ProgrammedTask

Fichier : [`classes/programmedTasks/programmedTask.py`](../../../classes/programmedTasks/programmedTask.py) · Hérite de : `MainClass`

```text
class mother of all the programmed tasks: an action launched by itself at the right moment (close the shutters at 22:00, save the files every hour...)

    the task knows what to launch (the name of an action) and when, but it launches nothing by itself:
        the program which manages the tasks looks at is_due, calls start_execution, launches the action, then calls end_execution

    daughters, one by way of planning:
        DailyProgrammedTask: every day at the same hour
        IntervalProgrammedTask: repeated regularly, for example every 10 minutes

    a daughter only writes get_next_execution_datetime, all the rest is written here

    example of mod, a new way of planning (the cron text is kept in extraData: no attribute to add):
        class CronTask(ProgrammedTask):
            def get_next_execution_datetime(self, afterDatetime):
                return ProgrammedTaskTool.get_next_cron_datetime(self.extraData.get("cron", ""), afterDatetime)

        task = CronTask(programmedTaskName="poubelles", programmedTaskAction="sendReminder", extraData={"cron": "0 19 * * tue"}, readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `programmedTaskName: str = ''`
- `programmedTaskAction: str = ''`
- `programmedTaskActionParameters: dict = None`
- `programmedTaskIsCaughtUp: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `programmedTaskName` | oui | name of the task, chosen by the user, "" if it is unknown (str) |
| `programmedTaskAction` | oui | name of the action to launch, the program gives the function which has this name: a function can not be saved, its name can (str) |
| `programmedTaskActionParameters` | oui | values given to the action, only values which can be saved in json (dict) |
| `programmedTaskIsCaughtUp` | oui | True: a missed execution (computer off) is done as soon as possible, False: it is forgotten (bool) |
| `programmedTaskState` | non | state of the task (str: waiting, running, crashed, finished) |
| `programmedTaskExecutionsCount` | non | number of executions started (int) |
| `programmedTaskLastErrorName` | non | name of the class of the error of the last execution, "" if it has succeeded (str, example: "ZeroDivisionError") |
| `programmedTaskLastExecutionDatetime` | non | datetime of the start of the last execution, in UTC (datetime (None: never executed)) |
| `programmedTaskLastExecutionDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime, "" if it is None (str) |
| `strProgrammedTaskLastExecutionDatetime` | non | text in the local time of the computer, "" if it is None (str) |
| `programmedTaskNextExecutionDatetime` | non | datetime of the next execution, in UTC (datetime (None: no more execution)) |
| `programmedTaskNextExecutionDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime, "" if it is None (str) |
| `strProgrammedTaskNextExecutionDatetime` | non | text in the local time of the computer, "" if it is None (str) |

**Méthodes ajoutées par cette classe**

#### `get_iso_format` *(statique)*

```python
get_iso_format(value: datetime)
```

```text
get the iso text of an optional datetime
```

Renvoie : str ("" if there is no datetime)

#### `get_current_datetime` *(statique)*

```python
get_current_datetime(value: datetime = None)
```

```text
method used by the class for get in UTC the datetime given to its methods, or the current datetime if there is none
```

Renvoie : datetime

#### `get_next_execution_datetime`

```python
get_next_execution_datetime(afterDatetime: datetime)
```

```text
calculate the next execution, always after afterDatetime
(written by each daughter: the mother has no planning, it is never executed)
```

Renvoie : datetime (None: no more execution)

#### `is_missed`

```python
is_missed(currentDatetime: datetime = None)
```

```text
know if the next execution is too late: the computer was off, or the program was stopped, at the planned hour
(always False if programmedTaskIsCaughtUp is True: the execution is done late)
(currentDatetime: None for the current datetime)
```

Renvoie : bool

#### `is_due`

```python
is_due(currentDatetime: datetime = None)
```

```text
know if the task must be executed now
(currentDatetime: None for the current datetime)
```

Renvoie : bool

#### `start_execution`

```python
start_execution(currentDatetime: datetime = None)
```

```text
tell that the action is launched: the state becomes running, and the next execution is planned
(it does not look at the planned hour: a user can also launch a task by hand)
(currentDatetime: None for the current datetime)
```

Renvoie : bool (False if the task is locked, disabled, or already in progress)

#### `end_execution`

```python
end_execution(errorName: str = '')
```

```text
tell that the action is ended
(errorName: name of the class of the error, "" if the action has succeeded, never the message of the error: it can contain a secret)
```

Renvoie : bool (False if the task is locked, not in progress, or if the name is not usable)

#### `cancel_execution`

```python
cancel_execution()
```

```text
forget an execution which will never end
(example: a task saved during its action, then the computer was turned off: it is still running when it is loaded, without this method it would never be launched again)
```

Renvoie : bool (False if the task is locked or not in progress)

#### `skip_execution`

```python
skip_execution(currentDatetime: datetime = None)
```

```text
forget the planned execution and plan the next one (example: a missed execution)
(currentDatetime: None for the current datetime)
```

Renvoie : bool (False if the task is locked, or if no execution is planned)

#### `update_next_execution_datetime`

```python
update_next_execution_datetime(afterDatetime: datetime = None)
```

```text
method used by the class for plan the next execution, after afterDatetime (None: the current datetime)
(a planning which crashes, in a mod, must not stop the program: the task has only no more execution)
```

#### `restore_execution_informations`

```python
restore_execution_informations(data: dict)
```

```text
restore the informations of the executions from a dict: a loaded task still knows its last and its next executions
(the next execution is not calculated again: it is how the program knows that an execution was missed while it was stopped)
```

Renvoie : bool (an exception is raised if a data is bad)

**Méthodes de ses mères réécrites par cette classe** : `update`, `restore_informations`, `to_dict`, `from_dict`

## DailyProgrammedTask

Fichier : [`classes/programmedTasks/dailyProgrammedTask.py`](../../../classes/programmedTasks/dailyProgrammedTask.py) · Hérite de : `ProgrammedTask`

```text
class which describes a task executed every day at the same hour (close the shutters at 22:00...)

    the hour is the one of the clock of the house: 22:00 stays 22:00 in summer and in winter

    example:
        task = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskName="volets du soir", programmedTaskAction="closeShutters", programmedTaskActionParameters={"floor": 0}, readOnly=False)
        print(task.strProgrammedTaskNextExecutionDatetime) -> "30 décembre 2026, 22:00:00"
```

**Paramètres de création ajoutés par cette classe**

- `dailyProgrammedTaskTime: str = '00:00'`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `dailyProgrammedTaskTime` | oui | hour of the execution, in the local time of the computer (str, "00:00" to "23:59") |

**Méthodes de ses mères réécrites par cette classe** : `get_next_execution_datetime`, `update`, `to_dict`, `from_dict`

## IntervalProgrammedTask

Fichier : [`classes/programmedTasks/intervalProgrammedTask.py`](../../../classes/programmedTasks/intervalProgrammedTask.py) · Hérite de : `ProgrammedTask`

```text
class which describes a task repeated regularly (read the temperature every 10 minutes...)

    the executions are counted from intervalProgrammedTaskStartDatetime: a late execution or a restart of the program does not move the next ones
        every 10 minutes from 14:00 -> 14:10, 14:20, 14:30...

    example:
        task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=10 * SECONDS_PER_MINUTE, programmedTaskName="temperature", programmedTaskAction="readTemperature", readOnly=False)
```

**Paramètres de création ajoutés par cette classe**

- `intervalProgrammedTaskSeconds: int = 3600`
- `intervalProgrammedTaskStartDatetime: datetime.datetime = None`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `intervalProgrammedTaskSeconds` | oui | number of seconds between two executions (int, 1 second to 10 years) |
| `intervalProgrammedTaskStartDatetime` | oui | datetime from which the executions are counted, in UTC, it is the first execution if it is in the future (datetime) |
| `intervalProgrammedTaskStartDatetimeIsoFormat` | non | iso text in UTC, used for save and transmit the datetime (str) |

**Méthodes de ses mères réécrites par cette classe** : `get_next_execution_datetime`, `update`, `to_dict`, `from_dict`

## ProgrammedTaskTool

Fichier : [`classes/tools/programmedTaskTools/programmedTaskTool.py`](../../../classes/tools/programmedTaskTools/programmedTaskTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a programmed task tool: it calculates when a task must be executed

    the datetimes given are in UTC, like all the datetime of the core, but the hours of the tasks are local hours:
        "every day at 22:00" stays at 22:00 on the clock of the house, in summer and in winter

    cron text: 5 fields separated by a space, "minute hour day month weekDay"
        *       all the values          "* * * * *"         every minute
        5       one value               "0 22 * * *"        every day at 22:00
        1-5     from a value to another "0 7 * * mon-fri"   from monday to friday at 7:00
        1,15    list of values          "0 8 1,15 * *"      the 1 and the 15 of each month at 8:00
        */10    one value out of 10     "*/10 * * * *"      every 10 minutes
        if the day and the weekDay are both chosen, only one of the two is enough: "0 8 1 * mon" -> the 1 of the month, and all the mondays

    change of hour:
        an hour which does not exist (2:30, the day of the summer time) is executed 1 hour later: the execution is not lost
        an hour which exists two times (2:30, the day of the winter time) is executed only the first time
        a cron text for all the hours ("*/10 * * * *") follows the real time: nothing is moved, the two hours are executed
```

**Méthodes ajoutées par cette classe**

#### `convert_wall_datetime_to_utc` *(statique)*

```python
convert_wall_datetime_to_utc(wallDatetime: datetime, timezoneName: str = '')
```

```text
know the UTC datetime when the clock of the house shows a date and an hour
(timezoneName: "Europe/Paris", "" for the timezone of the computer)
(an hour which exists two times: the first one is given, the second one with fold=1 in wallDatetime)
```

Renvoie : datetime with the UTC timezone (None if a value is not usable)

#### `convert_utc_to_wall_datetime` *(statique)*

```python
convert_utc_to_wall_datetime(utcDatetime: datetime, timezoneName: str = '')
```

```text
know the date and the hour shown by the clock of the house at a UTC datetime
(timezoneName: "Europe/Paris", "" for the timezone of the computer)
```

Renvoie : datetime without timezone (None if a value is not usable)

#### `read_cron_field` *(statique)*

```python
read_cron_field(fieldText: str, minimum: int, maximum: int, names: dict = None)
```

```text
read one field of a cron text

    examples:
        read_cron_field("*/15", 0, 59) -> [0, 15, 30, 45]
        read_cron_field("1-3,8", 1, 31) -> [1, 2, 3, 8]
        read_cron_field("mon,wed", 0, 7, CRON_WEEK_DAY_NAMES) -> [1, 3]
```

Renvoie : list(int) (sorted, \[\] if the field is not usable)

#### `read_cron_number` *(statique)*

```python
read_cron_number(text: str, names: dict)
```

```text
method used by read_cron_field for read a number or a name
```

Renvoie : int (an exception is raised if the text is not usable: read\_cron\_field refuses the field)

#### `read_cron` *(statique)*

```python
read_cron(cronText: str)
```

```text
read a cron text

    example:
        read_cron("0 22 * * *") -> {"minutes": [0], "hours": [22], "days": [1, 2...], "months": [1, 2...], "weekDays": [0, 1...], "daysAreFree": True, "weekDaysAreFree": True}

    daysAreFree, weekDaysAreFree: the field begins with "*", the day is not chosen
```

Renvoie : dict ({} if the text is not usable)

#### `is_cron_day` *(statique)*

```python
is_cron_day(day: datetime, cronValues: dict)
```

```text
know if a day is chosen by a cron text (cronValues: dict given by read_cron)
```

Renvoie : bool

#### `get_next_cron_datetime` *(statique)*

```python
get_next_cron_datetime(cronText: str, afterDatetime: datetime = None, timezoneName: str = '')
```

```text
get the next execution of a cron text, always after afterDatetime (None: the current datetime)

    example:
        get_next_cron_datetime("0 22 * * *") -> today or tomorrow at 22:00, in UTC
```

Renvoie : datetime with the UTC timezone (None if a value is not usable, or if there is no next execution)

#### `get_next_cron_datetime_of_day` *(statique)*

```python
get_next_cron_datetime_of_day(day: datetime, cronValues: dict, afterDatetime: datetime, afterWallDatetime: datetime, timezoneName: str = '')
```

```text
method used by get_next_cron_datetime for search the first execution of a day after afterDatetime
```

Renvoie : datetime with the UTC timezone (None if there is no more execution this day)

#### `get_next_daily_datetime` *(statique)*

```python
get_next_daily_datetime(dayTime: str, afterDatetime: datetime = None, timezoneName: str = '')
```

```text
get the next execution of a task executed every day at the same hour, always after afterDatetime (None: the current datetime)

    example:
        get_next_daily_datetime("22:00") -> today or tomorrow at 22:00, in UTC
```

Renvoie : datetime with the UTC timezone (None if a value is not usable)

#### `get_next_interval_datetime` *(statique)*

```python
get_next_interval_datetime(intervalSeconds: int, startDatetime: datetime, afterDatetime: datetime = None)
```

```text
get the next execution of a task repeated regularly, always after afterDatetime (None: the current datetime)
(the executions are counted from startDatetime: a late execution or a restart of the program does not move the next ones)

    example:
        get_next_interval_datetime(600, 14:00) at 14:25 -> 14:30
```

Renvoie : datetime with the UTC timezone (None if a value is not usable)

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

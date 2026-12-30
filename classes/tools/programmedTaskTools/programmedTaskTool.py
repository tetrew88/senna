"""extra import"""
from datetime import datetime, timedelta

"""core imports"""
from globalValues import CRON_FIELDS
from globalValues import CRON_MONTH_NAMES
from globalValues import CRON_WEEK_DAY_NAMES
from globalValues import CRON_SHORTCUTS
from globalValues import CRON_SEARCHED_DAYS
from globalValues import CRON_HOUR_CHANGE_MARGIN
from globalValues import MAX_PROGRAMMED_TASK_INTERVAL
from classes.tools.tool import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of programmed task tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a programmed task tool"

class ProgrammedTaskTool(Tool):
    """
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

            heritage:
                MainClass
                Tool

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: programmedTaskTool)
                    toolName: name of the tool (str: ProgrammedTaskTool)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                        check_time_conformity: method used for check if a text is an hour of the day, "00:00" to "23:59" (return: bool)
                        check_interval_conformity: method used for check if a value can be the number of seconds between two executions (return: bool)
                        check_cron_conformity: method used for check if a text is a usable cron text (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProgrammedTaskTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProgrammedTaskTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProgrammedTaskTool)

                    conversion methods:
                        convert_wall_datetime_to_utc: method used for know the UTC datetime when the clock of the house shows a date and an hour (return: datetime (None if a value is not usable))
                        convert_utc_to_wall_datetime: method used for know the date and the hour shown by the clock of the house at a UTC datetime (return: datetime without timezone (None if a value is not usable))

                    cron methods:
                        read_cron_field: method used for read one field of a cron text (return: list(int) ([] if the field is not usable))
                        read_cron_number: method used by read_cron_field for read a number or a name (return: int (an exception is raised if the text is not usable))
                        read_cron: method used for read a cron text (return: dict ({} if the text is not usable))
                        is_cron_day: method used for know if a day is chosen by a cron text (return: bool)

                    next execution methods:
                        get_next_cron_datetime: method used for get the next execution of a cron text (return: datetime in UTC (None if there is none))
                        get_next_cron_datetime_of_day: method used by get_next_cron_datetime for search the first execution of a day (return: datetime in UTC (None if there is none))
                        get_next_daily_datetime: method used for get the next execution of a task executed every day at the same hour (return: datetime in UTC (None if a value is not usable))
                        get_next_interval_datetime: method used for get the next execution of a task repeated regularly (return: datetime in UTC (None if a value is not usable))
    """

    def __init__(self, toolId: int = 1, toolType: str = "programmedTaskTool", toolName: str = "ProgrammedTaskTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "ProgrammedTaskTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProgrammedTaskTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
                          id=id,
                          readOnly=readOnly,
                          classType=classType,
                          description=description,
                          extraData=extraData,
                          classId=classId,
                          classLevel=classLevel,
                          classCode=classCode,
                          className=className,
                          isActive=isActive,
                          instanceVersion=instanceVersion,
                          classDescription=classDescription,
                          tags=tags,
                          sourceName=sourceName,
                          timeToLive=timeToLive,
                          priority=priority
                          )
        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_time_conformity(dayTime: str):
        """
            method used for check if a text is an hour of the day, always with 5 characters: "00:00" to "23:59"

                return:
                    bool
        """
        timeIsConform = False

        if ProgrammedTaskTool.check_attribute_type_conformity(dayTime, str):
            if len(dayTime) == 5 and dayTime[2] == ":":
                hour = dayTime[:2]
                minute = dayTime[3:]

                # isascii: isdigit accepts also the numbers of the other alphabets
                if hour.isascii() and hour.isdigit() and minute.isascii() and minute.isdigit():
                    if int(hour) <= 23 and int(minute) <= 59:
                        timeIsConform = True

        return timeIsConform

    @staticmethod
    def check_interval_conformity(intervalSeconds: int):
        """
            method used for check if a value can be the number of seconds between two executions: 1 second to 10 years

                return:
                    bool
        """
        intervalIsConform = False

        # python accepts True as the number 1: it is refused here
        if ProgrammedTaskTool.check_attribute_type_conformity(intervalSeconds, int) and ProgrammedTaskTool.check_attribute_type_conformity(intervalSeconds, bool) == False:
            if 1 <= intervalSeconds <= MAX_PROGRAMMED_TASK_INTERVAL:
                intervalIsConform = True

        return intervalIsConform

    @staticmethod
    def check_cron_conformity(cronText: str):
        """
            method used for check if a text is a usable cron text ("0 22 * * *", "@daily")
            (a date which never exists is usable, but it has no next execution: "0 0 31 2 *")

                return:
                    bool
        """
        cronIsConform = False

        if ProgrammedTaskTool.read_cron(cronText) != {}:
            cronIsConform = True

        return cronIsConform

    """conversion methods"""
    @staticmethod
    def convert_wall_datetime_to_utc(wallDatetime: datetime, timezoneName: str = ""):
        """
            method used for know the UTC datetime when the clock of the house shows a date and an hour
            (timezoneName: "Europe/Paris", "" for the timezone of the computer)
            (an hour which exists two times: the first one is given, the second one with fold=1 in wallDatetime)

                return:
                    datetime with the UTC timezone (None if a value is not usable)
        """
        utcDatetime = None

        if ProgrammedTaskTool.check_attribute_type_conformity(wallDatetime, datetime):
            if timezoneName == "":
                utcDatetime = TimeTool.convert_to_utc(wallDatetime.replace(tzinfo=None))
            else:
                wantedTimezone = TimeTool.get_timezone(timezoneName)

                if wantedTimezone is not None:
                    utcDatetime = TimeTool.convert_to_utc(wallDatetime.replace(tzinfo=wantedTimezone))

        return utcDatetime

    @staticmethod
    def convert_utc_to_wall_datetime(utcDatetime: datetime, timezoneName: str = ""):
        """
            method used for know the date and the hour shown by the clock of the house at a UTC datetime
            (timezoneName: "Europe/Paris", "" for the timezone of the computer)

                return:
                    datetime without timezone (None if a value is not usable)
        """
        if timezoneName == "":
            wallDatetime = TimeTool.normalize_datetime(utcDatetime)
        else:
            wallDatetime = TimeTool.convert_to_timezone(utcDatetime, timezoneName)

        if wallDatetime is not None:
            wallDatetime = wallDatetime.replace(tzinfo=None, fold=0)

        return wallDatetime

    """cron methods"""
    @staticmethod
    def read_cron_field(fieldText: str, minimum: int, maximum: int, names: dict = None):
        """
            method used for read one field of a cron text

                examples:
                    read_cron_field("*/15", 0, 59) -> [0, 15, 30, 45]
                    read_cron_field("1-3,8", 1, 31) -> [1, 2, 3, 8]
                    read_cron_field("mon,wed", 0, 7, CRON_WEEK_DAY_NAMES) -> [1, 3]

                return:
                    list(int) (sorted, [] if the field is not usable)
        """
        values = set()

        if names is None:
            names = {}

        try:
            for part in fieldText.lower().split(","):
                # "1-10/2": the range is before the "/", the step is after
                rangeText, separator, stepText = part.partition("/")
                step = 1

                if separator == "/":
                    step = ProgrammedTaskTool.read_cron_number(stepText, {})

                if rangeText == "*":
                    first = minimum
                    last = maximum
                elif "-" in rangeText:
                    firstText, lastText = rangeText.split("-")
                    first = ProgrammedTaskTool.read_cron_number(firstText, names)
                    last = ProgrammedTaskTool.read_cron_number(lastText, names)

                    # "fri-sun": the sunday is also the day 7
                    if lastText == "sun" and lastText in names:
                        last = 7
                elif separator == "":
                    first = ProgrammedTaskTool.read_cron_number(rangeText, names)
                    last = first
                else:
                    raise ValueError("a step needs a range")

                if step < 1 or first < minimum or last > maximum or first > last:
                    raise ValueError("value out of the limits of the field")

                values.update(range(first, last + 1, step))

        except Exception as error:
            values = set()

        return sorted(values)

    @staticmethod
    def read_cron_number(text: str, names: dict):
        """
            method used by read_cron_field for read a number or a name

                return:
                    int (an exception is raised if the text is not usable: read_cron_field refuses the field)
        """
        if text in names:
            number = names[text]
        elif text.isascii() and text.isdigit():
            number = int(text)
        else:
            raise ValueError("a number is awaited")

        return number

    @staticmethod
    def read_cron(cronText: str):
        """
            method used for read a cron text

                example:
                    read_cron("0 22 * * *") -> {"minutes": [0], "hours": [22], "days": [1, 2...], "months": [1, 2...], "weekDays": [0, 1...], "daysAreFree": True, "weekDaysAreFree": True}

                daysAreFree, weekDaysAreFree: the field begins with "*", the day is not chosen

                return:
                    dict ({} if the text is not usable)
        """
        cronValues = {}

        if ProgrammedTaskTool.check_attribute_type_conformity(cronText, str):
            cleanedText = cronText.strip().lower()
            fields = CRON_SHORTCUTS.get(cleanedText, cleanedText).split()

            if len(fields) == len(CRON_FIELDS):
                names = {"months": CRON_MONTH_NAMES, "weekDays": CRON_WEEK_DAY_NAMES}

                for fieldName, fieldText in zip(CRON_FIELDS.keys(), fields):
                    minimum, maximum = CRON_FIELDS[fieldName]
                    cronValues[fieldName] = ProgrammedTaskTool.read_cron_field(fieldText, minimum, maximum, names.get(fieldName))

                if [] in cronValues.values():
                    cronValues = {}
                else:
                    # the day 7 is the sunday, like the day 0
                    cronValues["weekDays"] = sorted({weekDay % 7 for weekDay in cronValues["weekDays"]})
                    cronValues["daysAreFree"] = fields[2].startswith("*")
                    cronValues["weekDaysAreFree"] = fields[4].startswith("*")

        return cronValues

    @staticmethod
    def is_cron_day(day: datetime, cronValues: dict):
        """
            method used for know if a day is chosen by a cron text (cronValues: dict given by read_cron)

                return:
                    bool
        """
        isCronDay = False

        if day.month in cronValues["months"]:
            dayIsChosen = day.day in cronValues["days"]
            # isoweekday: 1 for the monday, 7 for the sunday (0 in a cron text)
            weekDayIsChosen = day.isoweekday() % 7 in cronValues["weekDays"]

            if cronValues["daysAreFree"] or cronValues["weekDaysAreFree"]:
                isCronDay = dayIsChosen and weekDayIsChosen
            else:
                # the two are chosen: only one is enough, it is the rule of cron
                isCronDay = dayIsChosen or weekDayIsChosen

        return isCronDay

    """next execution methods"""
    @staticmethod
    def get_next_cron_datetime(cronText: str, afterDatetime: datetime = None, timezoneName: str = ""):
        """
            method used for get the next execution of a cron text, always after afterDatetime (None: the current datetime)

                example:
                    get_next_cron_datetime("0 22 * * *") -> today or tomorrow at 22:00, in UTC

                return:
                    datetime with the UTC timezone (None if a value is not usable, or if there is no next execution)
        """
        nextDatetime = None
        cronValues = ProgrammedTaskTool.read_cron(cronText)

        if afterDatetime is None:
            afterDatetime = TimeTool.get_current_utc_datetime()

        afterDatetime = TimeTool.convert_to_utc(afterDatetime)
        afterWallDatetime = ProgrammedTaskTool.convert_utc_to_wall_datetime(afterDatetime, timezoneName)

        if cronValues != {} and afterWallDatetime is not None:
            try:
                # the search starts the day before: a change of hour near midnight can move an execution to the next day
                day = afterWallDatetime.replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=1)

                for dayNumber in range(CRON_SEARCHED_DAYS):
                    if ProgrammedTaskTool.is_cron_day(day, cronValues):
                        nextDatetime = ProgrammedTaskTool.get_next_cron_datetime_of_day(day, cronValues, afterDatetime, afterWallDatetime, timezoneName)

                    if nextDatetime is not None:
                        break

                    day = day + timedelta(days=1)

            except OverflowError as error:
                # python does not know the dates after the year 9999
                nextDatetime = None

        return nextDatetime

    @staticmethod
    def get_next_cron_datetime_of_day(day: datetime, cronValues: dict, afterDatetime: datetime, afterWallDatetime: datetime, timezoneName: str = ""):
        """
            method used by get_next_cron_datetime for search the first execution of a day after afterDatetime

                return:
                    datetime with the UTC timezone (None if there is no more execution this day)
        """
        nextDatetime = None
        nextWallDatetime = None
        margin = timedelta(hours=CRON_HOUR_CHANGE_MARGIN)
        allHoursAreChosen = len(cronValues["hours"]) == 24

        for hour in cronValues["hours"]:
            for minute in cronValues["minutes"]:
                wallDatetime = day.replace(hour=hour, minute=minute)

                # already past, even with a change of hour: no need to convert it
                if wallDatetime < afterWallDatetime - margin:
                    continue

                # an execution is found: only a near hour can be before it, because of a change of hour
                if nextWallDatetime is not None and wallDatetime > nextWallDatetime + margin:
                    break

                candidates = [ProgrammedTaskTool.convert_wall_datetime_to_utc(wallDatetime, timezoneName)]

                if allHoursAreChosen:
                    # fold=1: second passage of an hour which exists two times, the same datetime the other days
                    candidates.append(ProgrammedTaskTool.convert_wall_datetime_to_utc(wallDatetime.replace(fold=1), timezoneName))

                for candidate in candidates:
                    if candidate is not None and candidate > afterDatetime:
                        # an hour which does not exist is converted in an other hour: with all the hours, this other hour has already its own executions
                        if allHoursAreChosen and ProgrammedTaskTool.convert_utc_to_wall_datetime(candidate, timezoneName) != wallDatetime:
                            continue

                        if nextDatetime is None or candidate < nextDatetime:
                            nextDatetime = candidate
                            nextWallDatetime = wallDatetime

        return nextDatetime

    @staticmethod
    def get_next_daily_datetime(dayTime: str, afterDatetime: datetime = None, timezoneName: str = ""):
        """
            method used for get the next execution of a task executed every day at the same hour, always after afterDatetime (None: the current datetime)

                example:
                    get_next_daily_datetime("22:00") -> today or tomorrow at 22:00, in UTC

                return:
                    datetime with the UTC timezone (None if a value is not usable)
        """
        nextDatetime = None

        if ProgrammedTaskTool.check_time_conformity(dayTime):
            hour, minute = dayTime.split(":")
            nextDatetime = ProgrammedTaskTool.get_next_cron_datetime(f"{minute} {hour} * * *", afterDatetime, timezoneName)

        return nextDatetime

    @staticmethod
    def get_next_interval_datetime(intervalSeconds: int, startDatetime: datetime, afterDatetime: datetime = None):
        """
            method used for get the next execution of a task repeated regularly, always after afterDatetime (None: the current datetime)
            (the executions are counted from startDatetime: a late execution or a restart of the program does not move the next ones)

                example:
                    get_next_interval_datetime(600, 14:00) at 14:25 -> 14:30

                return:
                    datetime with the UTC timezone (None if a value is not usable)
        """
        nextDatetime = None

        if afterDatetime is None:
            afterDatetime = TimeTool.get_current_utc_datetime()

        startDatetime = TimeTool.convert_to_utc(startDatetime)
        afterDatetime = TimeTool.convert_to_utc(afterDatetime)

        if ProgrammedTaskTool.check_interval_conformity(intervalSeconds) and startDatetime is not None and afterDatetime is not None:
            if startDatetime > afterDatetime:
                nextDatetime = startDatetime
            else:
                interval = timedelta(seconds=intervalSeconds)

                # "//": number of complete intervals since the start
                intervalsCount = (afterDatetime - startDatetime) // interval + 1

                try:
                    nextDatetime = startDatetime + intervalsCount * interval
                except OverflowError as error:
                    # python does not know the dates after the year 9999
                    nextDatetime = None

        return nextDatetime
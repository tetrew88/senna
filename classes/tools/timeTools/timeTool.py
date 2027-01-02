"""extra import"""
import calendar
import math
import time
from datetime import MAXYEAR, MINYEAR, date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, available_timezones

from babel.dates import format_datetime, format_timedelta
from babel.units import format_unit

"""core imports"""
from globalValues import SECONDS_PER_MINUTE
from globalValues import SECONDS_PER_HOUR
from globalValues import SECONDS_PER_DAY
from globalValues import UTC_EPOCH
from globalValues import TEXT_FORMATS
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of time tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a time tool"

class TimeTool(Tool):
    """
        class contained all basic information/functionality of a time tool:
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
                    toolType: category/type of the tool (str: timeTool)
                    toolName: name of the tool (str: TimeTool)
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

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TimeTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TimeTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TimeTool)

                    check methods:
                        check_number_conformity: method used for check if a value is a real number: int or float, but not bool, nan or infinite (return: bool)
                        check_iso_format_conformity: method used for check if a text is a usable iso datetime ("2026-12-26T14:30:00") (return: bool)
                        check_timezone_conformity: method used for check if a timezone is known by the computer ("UTC", "Europe/Paris") (return: bool)
                    check_date_conformity: method used for check if a text is a real day written like 2019-03-08 (return: bool)
                    get_age: method used for get the number of full years since a day (return: int (-1 if a day is not conform))

                    now methods:
                        get_current_datetime: method used for get the current datetime, in the local time of the computer, without timezone: used for show a datetime to a user (return: datetime)
                        get_current_utc_datetime: method used for get the current datetime in UTC, with its timezone, like all the datetime kept by the core (the same on all the computers of the world) (return: datetime)
                        get_current_timestamp: method used for get the current timestamp: number of seconds since the 1970-01-01 in UTC (return: float)

                    timezone methods:
                        get_timezone: method used for get a timezone from its name (return: timezone (None if the timezone is unknown))
                        get_available_timezones: method used for get the sorted names of the timezones known by the computer, "UTC" is always known (return: list)
                        get_standard_timezone: method used for get the timezone of the computer without the summer time (return: timezone)
                        get_utc_offset: method used for get the number of seconds between UTC and the local time of the computer, at a given datetime (return: int (None if the datetime is not usable))

                    conversion methods:
                        convert_to_utc: method used for convert a datetime to UTC, a datetime without timezone is in the local time of the computer (return: datetime with the UTC timezone (None if the value is not usable))
                        normalize_datetime: method used for get a datetime in the local time of the computer, without timezone: used for show a datetime to a user (return: datetime (None if the value is not usable))
                        convert_to_timezone: method used for know the date and the hour of an other timezone at a given datetime (return: datetime with the timezone (None if the datetime or the timezone is not usable))
                        convert_from_timezone: method used for know the local datetime of the computer when it is a given date and hour in an other timezone (return: datetime (None if the datetime or the timezone is not usable))
                        datetime_to_timestamp: method used for convert a datetime to a timestamp: number of seconds since the 1970-01-01 in UTC (return: float (None if the value is not usable))
                        timestamp_to_datetime: method used for convert a timestamp to a datetime, in the local time of the computer (return: datetime (None if the value is not usable))
                        timestamp_to_utc_datetime: method used for convert a timestamp to a datetime in UTC, like all the datetime kept by the core (return: datetime with the UTC timezone (None if the value is not usable))
                        datetime_to_iso_format: method used for convert a datetime to an iso text, in local time or in UTC (return: str ("" if the value is not usable))
                        iso_format_to_datetime: method used for convert an iso text to a datetime, in the local time of the computer (return: datetime (None if the text is not usable))
                        datetime_to_custom_format: method used for convert a datetime to a text with a format chosen by the user ("%d/%m/%Y %H:%M") (return: str ("" if the value or the format is not usable))
                        custom_format_to_datetime: method used for convert a text to a datetime with a format chosen by the user ("%d/%m/%Y %H:%M") (return: datetime (None if the text does not follow the format))

                    text methods:
                        datetime_to_text: method used for get a datetime in a text made to be read by a user: "26 décembre 2026, 14:30:00 +0100" (return: str ("" if a value is not usable))
                        get_day_name: method used for get the name of the day of a datetime: "samedi" (return: str ("" if a value is not usable))
                        get_month_name: method used for get the name of the month of a datetime: "décembre" (return: str ("" if a value is not usable))
                        duration_to_text: method used for get a duration in a text made to be read by a user: "1 jour, 2 heures, 5 secondes" (return: str ("" if a value is not usable))
                        get_relative_text: method used for get the approximate position of a datetime from an other one: "il y a 3 heures", "dans 2 jours" (return: str ("" if a value is not usable))

                    duration methods:
                        get_seconds_between: method used for get the real number of seconds between two datetime, the changes of hour are counted (return: float (None if a datetime is not usable))
                        split_duration: method used for split a number of seconds in days, hours, minutes and seconds (return: dict (isNegative, days, hours, minutes, seconds) ({} if the value is not usable))
                        add_duration: method used for add a duration to a datetime, a negative duration is subtracted (return: datetime in the local time of the computer (None if a value is not usable))
                        add_months: method used for add months to a datetime, a negative number is subtracted (return: datetime in the local time of the computer (None if a value is not usable))

                    compare methods:
                        is_past: method used for know if a datetime is before the current datetime (return: bool (False if the value is not usable))
                        is_future: method used for know if a datetime is after the current datetime (return: bool (False if the value is not usable))
                        is_between: method used for know if a datetime is in a period, the start and the end are included (return: bool (False if a value is not usable))
                        is_same_day: method used for know if two datetime are the same day, in the local time of the computer (return: bool (False if a value is not usable))

                    calendar methods:
                        is_leap_year: method used for know if a year has 366 days (return: bool (False if the year is not usable))
                        get_days_in_month: method used for get the number of days of a month (python knows the years 1 to 9999) (return: int (0 if the year or the month is not usable))
                        get_month_weeks: method used for get the days of a month, one list by week, for draw a calendar (the weeks begin the monday) (return: list (lists of seven int, 0 for a day of another month, [] if the year or the month is not usable))
                        get_week_number: method used for get the iso number of the week (the weeks begin the monday, the first days of january can be in the week 52 or 53) (return: int (0 if the value is not usable))
                        get_start_of_day: method used for get the first moment of the day of a datetime, in the local time of the computer (return: datetime (None if the value is not usable))
                        get_end_of_day: method used for get the last moment of the day of a datetime, in the local time of the computer (return: datetime (None if the value is not usable))

                    measure methods:
                        start_chronometer: method used for start the measure of a duration (return: float)
                        read_chronometer: method used for get the number of seconds since start_chronometer, it can be read several times (return: float (None if the value is not usable))
                        wait: method used for wait a number of seconds (the program is stopped during this time) (return: bool (False if the value is not usable: nothing was waited))
    """

    def __init__(self, toolId: int = 1, toolType: str = "timeTool", toolName: str = "TimeTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "TimeTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TimeTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """init methods"""
    """check methods"""
    @staticmethod
    def check_number_conformity(value):
        """
            method used for check if a value is a real number: int or float, but not bool, nan or infinite

                return:
                    bool
        """
        numberIsConform = False

        if TimeTool.check_attribute_type_conformity(value, (int, float)):
            # python considers True and False as the numbers 1 and 0
            if not TimeTool.check_attribute_type_conformity(value, bool):
                try:
                    numberIsConform = math.isfinite(value)
                except Exception:
                    numberIsConform = False

        return numberIsConform

    @staticmethod
    def check_iso_format_conformity(isoFormat: str):
        """
            method used for check if a text is a usable iso datetime ("2026-12-26T14:30:00")

                return:
                    bool
        """
        isoFormatIsConform = False

        if TimeTool.iso_format_to_datetime(isoFormat) is not None:
            isoFormatIsConform = True

        return isoFormatIsConform

    @staticmethod
    def check_timezone_conformity(timezoneName: str):
        """
            method used for check if a timezone is known by the computer ("UTC", "Europe/Paris")

                return:
                    bool
        """
        timezoneIsConform = False

        if TimeTool.get_timezone(timezoneName) is not None:
            timezoneIsConform = True

        return timezoneIsConform

    @staticmethod
    def check_date_conformity(isoDate: str):
        """
            method used for check if a text is a real day written like 2019-03-08 (example: 2019-02-30 is refused)

                return:
                    bool
        """
        dateIsConform = False

        if TimeTool.check_attribute_type_conformity(isoDate, str) and len(isoDate) == 10:
            try:
                # python also accepts other ways to write a day: only this one is accepted here
                dateIsConform = date.fromisoformat(isoDate).isoformat() == isoDate
            except ValueError:
                dateIsConform = False

        return dateIsConform

    """now methods"""
    @staticmethod
    def get_current_datetime():
        """
            method used for get the current datetime, in the local time of the computer, without timezone: used for show a datetime to a user

                return:
                    datetime
        """
        return datetime.now()

    @staticmethod
    def get_current_utc_datetime():
        """
            method used for get the current datetime in UTC, with its timezone, like all the datetime kept by the core (the same on all the computers of the world)

                return:
                    datetime
        """
        return datetime.now(timezone.utc)

    @staticmethod
    def get_current_timestamp():
        """
            method used for get the current timestamp: number of seconds since the 1970-01-01 in UTC

                return:
                    float
        """
        return time.time()

    """age methods"""
    @staticmethod
    def get_age(birthDate: str, currentDate: str = ""):
        """
            method used for get the number of full years since a day, in the local time of the computer
            (somebody born a February 29 is one year older on March 1 if the year has no February 29)

                example:
                    TimeTool.get_age("2019-03-08", "2027-01-02")     # 7

                return:
                    int (-1 if a day is not conform, or if the first one is after the other)
        """
        age = -1

        if currentDate == "":
            currentDate = TimeTool.get_current_datetime().date().isoformat()

        if TimeTool.check_date_conformity(birthDate) and TimeTool.check_date_conformity(currentDate):
            birth = date.fromisoformat(birthDate)
            current = date.fromisoformat(currentDate)

            if birth <= current:
                age = current.year - birth.year

                # the birthday of this year is not passed
                if (current.month, current.day) < (birth.month, birth.day):
                    age = age - 1

        return age

    """timezone methods"""
    @staticmethod
    def get_timezone(timezoneName: str):
        """
            method used for get a timezone from its name
            (Windows does not contain the list of the timezones: without the "tzdata" package of python, only "UTC" is known)

                return:
                    timezone (None if the timezone is unknown)
        """
        foundTimezone = None

        if TimeTool.check_attribute_type_conformity(timezoneName, str):
            if timezoneName.upper() == "UTC":
                foundTimezone = timezone.utc
            else:
                try:
                    foundTimezone = ZoneInfo(timezoneName)
                except Exception:
                    foundTimezone = None

        return foundTimezone

    @staticmethod
    def get_available_timezones():
        """
            method used for get the sorted names of the timezones known by the computer, "UTC" is always known

                return:
                    list
        """
        timezoneNames = {"UTC"}

        try:
            timezoneNames.update(available_timezones())
        except Exception:
            timezoneNames = {"UTC"}

        return sorted(timezoneNames)

    @staticmethod
    def get_standard_timezone():
        """
            method used for get the timezone of the computer without the summer time
            (only used for the dates refused by the system: Windows refuses the dates before 1970)

                return:
                    timezone
        """
        return timezone(timedelta(seconds=-time.timezone))

    @staticmethod
    def get_utc_offset(value: datetime = None):
        """
            method used for get the number of seconds between UTC and the local time of the computer, at a given datetime
            (3600 for Paris in winter, 7200 in summer), the current datetime is used by default

                return:
                    int (None if the datetime is not usable)
        """
        utcOffset = None

        if value is None:
            value = TimeTool.get_current_datetime()

        utcDatetime = TimeTool.convert_to_utc(value)
        localDatetime = TimeTool.normalize_datetime(value)

        if utcDatetime is not None and localDatetime is not None:
            utcOffset = round((localDatetime - utcDatetime.replace(tzinfo=None)).total_seconds())

        return utcOffset

    """conversion methods"""
    @staticmethod
    def convert_to_utc(value: datetime):
        """
            method used for convert a datetime to UTC, a datetime without timezone is in the local time of the computer

                return:
                    datetime with the UTC timezone (None if the value is not usable)
        """
        return MainClass.get_utc_datetime(value)

    @staticmethod
    def normalize_datetime(value: datetime):
        """
            method used for get a datetime in the local time of the computer, without timezone: used for show a datetime to a user
            (python can't compare a datetime with a timezone and a datetime without timezone)

                return:
                    datetime (None if the value is not usable)
        """
        return MainClass.get_local_datetime(value)

    @staticmethod
    def convert_to_timezone(value: datetime, timezoneName: str):
        """
            method used for know the date and the hour of an other timezone at a given datetime
            (a datetime without timezone is in the local time of the computer)

                return:
                    datetime with the timezone (None if the datetime or the timezone is not usable)
        """
        convertedDatetime = None
        utcDatetime = TimeTool.convert_to_utc(value)
        wantedTimezone = TimeTool.get_timezone(timezoneName)

        if utcDatetime is not None and wantedTimezone is not None:
            try:
                convertedDatetime = utcDatetime.astimezone(wantedTimezone)
            except Exception:
                convertedDatetime = None

        return convertedDatetime

    @staticmethod
    def convert_from_timezone(value: datetime, timezoneName: str):
        """
            method used for know the local datetime of the computer when it is a given date and hour in an other timezone
            (the timezone already contained by the datetime is ignored: only its date and its hour are used)

                return:
                    datetime (None if the datetime or the timezone is not usable)
        """
        localDatetime = None
        originalTimezone = TimeTool.get_timezone(timezoneName)

        if TimeTool.check_attribute_type_conformity(value, datetime) and originalTimezone is not None:
            localDatetime = TimeTool.normalize_datetime(value.replace(tzinfo=originalTimezone))

        return localDatetime

    @staticmethod
    def datetime_to_timestamp(value: datetime):
        """
            method used for convert a datetime to a timestamp: number of seconds since the 1970-01-01 in UTC

                return:
                    float (None if the value is not usable)
        """
        timestamp = None
        utcDatetime = TimeTool.convert_to_utc(value)

        if utcDatetime is not None:
            timestamp = (utcDatetime - UTC_EPOCH).total_seconds()

        return timestamp

    @staticmethod
    def timestamp_to_datetime(timestamp: float):
        """
            method used for convert a timestamp to a datetime, in the local time of the computer
            (the dates before 1970 have a negative timestamp)

                return:
                    datetime (None if the value is not usable)
        """
        return TimeTool.normalize_datetime(TimeTool.timestamp_to_utc_datetime(timestamp))

    @staticmethod
    def timestamp_to_utc_datetime(timestamp: float):
        """
            method used for convert a timestamp to a datetime in UTC, with its timezone, like all the datetime kept by the core
            (the dates before 1970 have a negative timestamp)

                return:
                    datetime with the UTC timezone (None if the value is not usable)
        """
        utcDatetime = None

        if TimeTool.check_number_conformity(timestamp):
            try:
                utcDatetime = UTC_EPOCH + timedelta(seconds=timestamp)
            except Exception:
                utcDatetime = None

        return utcDatetime

    @staticmethod
    def datetime_to_iso_format(value: datetime, useUtc: bool = False):
        """
            method used for convert a datetime to an iso text, in local time or in UTC
            ("2026-12-26T14:30:00" in local time, "2026-12-26T13:30:00+00:00" with useUtc: to choose for exchange a datetime with an other computer)

                return:
                    str ("" if the value is not usable)
        """
        isoFormat = ""

        if useUtc == True:
            convertedDatetime = TimeTool.convert_to_utc(value)
        else:
            convertedDatetime = TimeTool.normalize_datetime(value)

        if convertedDatetime is not None:
            isoFormat = convertedDatetime.isoformat()

        return isoFormat

    @staticmethod
    def iso_format_to_datetime(isoFormat: str):
        """
            method used for convert an iso text to a datetime, in the local time of the computer
            (without hour in the text, the hour is midnight)

                return:
                    datetime (None if the text is not usable)
        """
        convertedDatetime = None

        if TimeTool.check_attribute_type_conformity(isoFormat, str):
            isoText = isoFormat.strip()

            # "Z" means UTC, but the old versions of python don't know it
            if isoText.upper().endswith("Z"):
                isoText = isoText[:-1] + "+00:00"

            try:
                convertedDatetime = TimeTool.normalize_datetime(datetime.fromisoformat(isoText))
            except Exception:
                convertedDatetime = None

        return convertedDatetime

    @staticmethod
    def datetime_to_custom_format(value: datetime, customFormat: str):
        """
            method used for convert a datetime to a text with a format chosen by the user ("%d/%m/%Y %H:%M")
            (a UTC datetime, like all the datetime of the core, is written in the local time of the computer, a datetime of another timezone keeps its hour)

                return:
                    str ("" if the value or the format is not usable)
        """
        text = ""

        if TimeTool.check_attribute_type_conformity(value, datetime) and TimeTool.check_attribute_type_conformity(customFormat, str):
            try:
                displayedDatetime = TimeTool.get_displayed_datetime(value)

                # the difference with UTC is kept for the formats which write it ("%z")
                if value.tzinfo is not None and displayedDatetime.tzinfo is None:
                    displayedDatetime = displayedDatetime.replace(tzinfo=timezone(timedelta(seconds=TimeTool.get_utc_offset(value))))

                text = displayedDatetime.strftime(customFormat)
            except Exception:
                text = ""

        return text

    @staticmethod
    def custom_format_to_datetime(text: str, customFormat: str):
        """
            method used for convert a text to a datetime with a format chosen by the user ("%d/%m/%Y %H:%M")

                return:
                    datetime (None if the text does not follow the format)
        """
        convertedDatetime = None

        if TimeTool.check_attribute_type_conformity(text, str) and TimeTool.check_attribute_type_conformity(customFormat, str):
            try:
                convertedDatetime = TimeTool.normalize_datetime(datetime.strptime(text, customFormat))
            except Exception:
                convertedDatetime = None

        return convertedDatetime

    """text methods"""
    @staticmethod
    def datetime_to_text(value: datetime, textFormat: str = "long", language: str = LANGUAGE):
        """
            method used for get a datetime in a text made to be read by a user: "26 décembre 2026, 14:30:00 +0100"
            (a UTC datetime, like all the datetime of the core, is written in the local time of the computer, a datetime of another timezone keeps its hour)
            (the difference with UTC is only written by the formats "long" and "full")

                return:
                    str ("" if a value is not usable)
        """
        text = ""

        if TimeTool.check_attribute_type_conformity(value, datetime) and textFormat in TEXT_FORMATS:
            utcOffset = TimeTool.get_utc_offset(value)

            try:
                value = TimeTool.get_displayed_datetime(value)

                # without timezone, babel would write that this local hour is a UTC hour
                if value.tzinfo is None:
                    value = value.replace(tzinfo=timezone(timedelta(seconds=utcOffset)))

                text = format_datetime(value, format=textFormat, locale=language)
            except Exception:
                text = ""

        return text

    @staticmethod
    def get_day_name(value: datetime, language: str = LANGUAGE):
        """
            method used for get the name of the day of a datetime: "samedi" (a UTC datetime is read in the local time of the computer)

                return:
                    str ("" if a value is not usable)
        """
        dayName = ""

        if TimeTool.check_attribute_type_conformity(value, datetime):
            try:
                dayName = format_datetime(TimeTool.get_displayed_datetime(value), format="EEEE", locale=language)
            except Exception:
                dayName = ""

        return dayName

    @staticmethod
    def get_month_name(value: datetime, language: str = LANGUAGE):
        """
            method used for get the name of the month of a datetime: "décembre" (a UTC datetime is read in the local time of the computer)

                return:
                    str ("" if a value is not usable)
        """
        monthName = ""

        if TimeTool.check_attribute_type_conformity(value, datetime):
            try:
                monthName = format_datetime(TimeTool.get_displayed_datetime(value), format="LLLL", locale=language)
            except Exception:
                monthName = ""

        return monthName

    @staticmethod
    def duration_to_text(seconds: float, language: str = LANGUAGE):
        """
            method used for get a duration in a text made to be read by a user: "1 jour, 2 heures, 5 secondes"
            (the number and its unit are separated by a non-breaking space)
            (the duration is rounded to the second, a negative duration begins by "-")

                return:
                    str ("" if a value is not usable)
        """
        text = ""

        if TimeTool.check_number_conformity(seconds):
            duration = TimeTool.split_duration(round(seconds))

            try:
                parts = []

                for unit in ["day", "hour", "minute", "second"]:
                    unitValue = duration[unit + "s"]

                    if unitValue != 0:
                        parts.append(format_unit(unitValue, "duration-" + unit, locale=language))

                if parts == []:
                    parts.append(format_unit(0, "duration-second", locale=language))

                text = ", ".join(parts)

                if duration["isNegative"]:
                    text = "-" + text
            except Exception:
                text = ""

        return text

    @staticmethod
    def get_relative_text(value: datetime, referenceDatetime: datetime = None, language: str = LANGUAGE):
        """
            method used for get the approximate position of a datetime from an other one: "il y a 3 heures", "dans 2 jours"
            (the current datetime is used by default)

                return:
                    str ("" if a value is not usable)
        """
        text = ""

        if referenceDatetime is None:
            referenceDatetime = TimeTool.get_current_datetime()

        seconds = TimeTool.get_seconds_between(referenceDatetime, value)

        if seconds is not None:
            try:
                text = format_timedelta(timedelta(seconds=seconds), add_direction=True, locale=language)
            except Exception:
                text = ""

        return text

    """duration methods"""
    @staticmethod
    def get_seconds_between(startDatetime: datetime, endDatetime: datetime):
        """
            method used for get the real number of seconds between two datetime, the changes of hour are counted
            (negative if the end is before the start)

                return:
                    float (None if a datetime is not usable)
        """
        seconds = None
        utcStart = TimeTool.convert_to_utc(startDatetime)
        utcEnd = TimeTool.convert_to_utc(endDatetime)

        if utcStart is not None and utcEnd is not None:
            seconds = (utcEnd - utcStart).total_seconds()

        return seconds

    @staticmethod
    def split_duration(seconds: float):
        """
            method used for split a number of seconds in days, hours, minutes and seconds

                return:
                    dict (isNegative, days, hours, minutes, seconds) ({} if the value is not usable)
        """
        duration = {}

        if TimeTool.check_number_conformity(seconds):
            remainingSeconds = abs(seconds)

            days = int(remainingSeconds // SECONDS_PER_DAY)
            remainingSeconds = remainingSeconds % SECONDS_PER_DAY

            hours = int(remainingSeconds // SECONDS_PER_HOUR)
            remainingSeconds = remainingSeconds % SECONDS_PER_HOUR

            minutes = int(remainingSeconds // SECONDS_PER_MINUTE)
            remainingSeconds = remainingSeconds % SECONDS_PER_MINUTE

            duration = {
                "isNegative": seconds < 0,
                "days": days,
                "hours": hours,
                "minutes": minutes,
                "seconds": remainingSeconds
            }

        return duration

    @staticmethod
    def add_duration(value: datetime, days: float = 0, hours: float = 0, minutes: float = 0, seconds: float = 0):
        """
            method used for add a duration to a datetime, a negative duration is subtracted
            (the days keep the same hour even if the summer time begins or ends, the hours, minutes and seconds are really elapsed)

                return:
                    datetime in the local time of the computer (None if a value is not usable)
        """
        newDatetime = None
        startDatetime = TimeTool.normalize_datetime(value)

        if startDatetime is not None and all(TimeTool.check_number_conformity(number) for number in [days, hours, minutes, seconds]):
            try:
                if days != 0:
                    startDatetime = startDatetime + timedelta(days=days)

                utcDatetime = TimeTool.convert_to_utc(startDatetime)
                newDatetime = TimeTool.normalize_datetime(utcDatetime + timedelta(hours=hours, minutes=minutes, seconds=seconds))
            except Exception:
                newDatetime = None

        return newDatetime

    @staticmethod
    def add_months(value: datetime, months: int):
        """
            method used for add months to a datetime, a negative number is subtracted
            (the last day of the month is used if the day does not exist: 31 january + 1 month = 28 or 29 february)

                return:
                    datetime in the local time of the computer (None if a value is not usable)
        """
        newDatetime = None
        startDatetime = TimeTool.normalize_datetime(value)

        if startDatetime is not None and TimeTool.check_attribute_type_conformity(months, int) and TimeTool.check_number_conformity(months):
            # the months are counted from 0 for the calculation: january = 0, december = 11
            monthCount = startDatetime.year * 12 + (startDatetime.month - 1) + months
            newYear = monthCount // 12
            newMonth = monthCount % 12 + 1
            lastDay = TimeTool.get_days_in_month(newYear, newMonth)

            if lastDay != 0:
                newDatetime = startDatetime.replace(year=newYear, month=newMonth, day=min(startDatetime.day, lastDay))

        return newDatetime

    """compare methods"""
    @staticmethod
    def is_past(value: datetime):
        """
            method used for know if a datetime is before the current datetime

                return:
                    bool (False if the value is not usable)
        """
        past = False
        seconds = TimeTool.get_seconds_between(value, TimeTool.get_current_datetime())

        if seconds is not None and seconds > 0:
            past = True

        return past

    @staticmethod
    def is_future(value: datetime):
        """
            method used for know if a datetime is after the current datetime

                return:
                    bool (False if the value is not usable)
        """
        future = False
        seconds = TimeTool.get_seconds_between(TimeTool.get_current_datetime(), value)

        if seconds is not None and seconds > 0:
            future = True

        return future

    @staticmethod
    def is_between(value: datetime, startDatetime: datetime, endDatetime: datetime):
        """
            method used for know if a datetime is in a period, the start and the end are included

                return:
                    bool (False if a value is not usable)
        """
        between = False
        secondsFromStart = TimeTool.get_seconds_between(startDatetime, value)
        secondsToEnd = TimeTool.get_seconds_between(value, endDatetime)

        if secondsFromStart is not None and secondsToEnd is not None:
            if secondsFromStart >= 0 and secondsToEnd >= 0:
                between = True

        return between

    @staticmethod
    def is_same_day(firstDatetime: datetime, secondDatetime: datetime):
        """
            method used for know if two datetime are the same day, in the local time of the computer

                return:
                    bool (False if a value is not usable)
        """
        sameDay = False
        firstLocalDatetime = TimeTool.normalize_datetime(firstDatetime)
        secondLocalDatetime = TimeTool.normalize_datetime(secondDatetime)

        if firstLocalDatetime is not None and secondLocalDatetime is not None:
            if firstLocalDatetime.date() == secondLocalDatetime.date():
                sameDay = True

        return sameDay

    """calendar methods"""
    @staticmethod
    def is_leap_year(year: int):
        """
            method used for know if a year has 366 days

                return:
                    bool (False if the year is not usable)
        """
        leapYear = False

        if TimeTool.get_days_in_month(year, 2) == 29:
            leapYear = True

        return leapYear

    @staticmethod
    def get_days_in_month(year: int, month: int):
        """
            method used for get the number of days of a month (python knows the years 1 to 9999)

                return:
                    int (0 if the year or the month is not usable)
        """
        dayCount = 0

        if TimeTool.check_attribute_type_conformity(year, int) and TimeTool.check_attribute_type_conformity(month, int):
            if MINYEAR <= year <= MAXYEAR and 1 <= month <= 12:
                dayCount = calendar.monthrange(year, month)[1]

        return dayCount

    @staticmethod
    def get_month_weeks(year: int, month: int):
        """
            method used for get the days of a month, one list by week, for draw a calendar (the weeks begin the monday)

                return:
                    list (lists of seven int, 0 for a day of another month, [] if the year or the month is not usable)
        """
        weeks = []

        if TimeTool.get_days_in_month(year, month) > 0:
            weeks = calendar.Calendar(firstweekday=0).monthdayscalendar(year, month)

        return weeks

    @staticmethod
    def get_week_number(value: datetime):
        """
            method used for get the iso number of the week (the weeks begin the monday, the first days of january can be in the week 52 or 53)

                return:
                    int (0 if the value is not usable)
        """
        weekNumber = 0

        if TimeTool.check_attribute_type_conformity(value, datetime):
            weekNumber = TimeTool.get_displayed_datetime(value).isocalendar()[1]

        return weekNumber

    @staticmethod
    def get_start_of_day(value: datetime):
        """
            method used for get the first moment of the day of a datetime, in the local time of the computer

                return:
                    datetime (None if the value is not usable)
        """
        startOfDay = None
        localDatetime = TimeTool.normalize_datetime(value)

        if localDatetime is not None:
            startOfDay = localDatetime.replace(hour=0, minute=0, second=0, microsecond=0, fold=0)

        return startOfDay

    @staticmethod
    def get_end_of_day(value: datetime):
        """
            method used for get the last moment of the day of a datetime, in the local time of the computer

                return:
                    datetime (None if the value is not usable)
        """
        endOfDay = None
        localDatetime = TimeTool.normalize_datetime(value)

        if localDatetime is not None:
            endOfDay = localDatetime.replace(hour=23, minute=59, second=59, microsecond=999999, fold=0)

        return endOfDay

    """measure methods"""
    @staticmethod
    def start_chronometer():
        """
            method used for start the measure of a duration
            (this value has no meaning alone: it must be given to read_chronometer, a change of hour of the computer never modifies it)

                return:
                    float
        """
        return time.perf_counter()

    @staticmethod
    def read_chronometer(chronometerStart: float):
        """
            method used for get the number of seconds since start_chronometer, it can be read several times

                return:
                    float (None if the value is not usable)
        """
        elapsedSeconds = None

        if TimeTool.check_number_conformity(chronometerStart):
            elapsedSeconds = time.perf_counter() - chronometerStart

        return elapsedSeconds

    @staticmethod
    def wait(seconds: float):
        """
            method used for wait a number of seconds (the program is stopped during this time)

                return:
                    bool (False if the value is not usable: nothing was waited)
        """
        success = False

        if TimeTool.check_number_conformity(seconds) and seconds >= 0:
            try:
                time.sleep(seconds)
                success = True
            except Exception:
                success = False

        return success
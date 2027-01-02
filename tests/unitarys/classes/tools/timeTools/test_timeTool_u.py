"""extra import"""
import os
import time
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.timeTools.timeTool import *

class RefusedDatetime(datetime):
    """
        datetime refused by the system, like Windows does for the local dates before 1970
    """
    def astimezone(self, tz=None):
        if self.tzinfo is None or tz is None:
            raise OSError("date refused by the system")

        return datetime.astimezone(self, tz)
from tests.commons.commonClassTests_u import *

class Test_timeTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the TimeTool

            heritage:
                CommonClassTests_u

            attribute:
                timeTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        check methods:
                            check_attribute_type_conformity

                        init methods:
                            __init_from_dict__
                            __init_from_json__
                            __init_from_bytes__

                        check methods:
                            check_number_conformity
                            check_iso_format_conformity
                            check_timezone_conformity

                        now methods:
                            get_current_datetime
                            get_current_utc_datetime
                            get_current_timestamp

                        timezone methods:
                            get_timezone
                            get_available_timezones
                            get_standard_timezone
                            get_utc_offset

                        conversion methods:
                            convert_to_utc
                            normalize_datetime
                            convert_to_timezone
                            convert_from_timezone
                            datetime_to_timestamp
                            timestamp_to_datetime
                            timestamp_to_utc_datetime
                            datetime_to_iso_format
                            iso_format_to_datetime
                            datetime_to_custom_format
                            custom_format_to_datetime

                        text methods:
                            datetime_to_text
                            get_day_name
                            get_month_name
                            duration_to_text
                            get_relative_text

                        duration methods:
                            get_seconds_between
                            split_duration
                            add_duration
                            add_months

                        compare methods:
                            is_past
                            is_future
                            is_between
                            is_same_day

                        calendar methods:
                            is_leap_year
                            get_days_in_month
                            get_month_weeks
                            get_week_number
                            get_start_of_day
                            get_end_of_day

                        measure methods:
                            start_chronometer
                            read_chronometer
                            wait

                portability cases:
                    local dates refused by Windows (simulated)
                    computer without list of timezones (simulated)
                    summer time of Paris (the timezone of the test can not be changed on Windows)
    """

    coreClass = TimeTool

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.timeTool = TimeTool(
            id=1,
            toolId=10,
            toolType="timeTool",
            toolName="TimeTool",
            toolVersion="1.0.0",
            toolConfig={"language": "fr"},
            readOnly=False,
            classType="TimeTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="TimeTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["timeToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.instance = self.timeTool

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.timeTool, TimeTool)
        assert isinstance(self.timeTool, Tool)
        assert isinstance(self.timeTool, MainClass)

        assert self.timeTool.toolType == "timeTool"
        assert self.timeTool.toolName == "TimeTool"
        assert self.timeTool.classType == "TimeTool"
        assert self.timeTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = TimeTool(readOnly=False)
        assert defaultTool.toolId == 1
        assert defaultTool.toolType == "timeTool"
        assert defaultTool.toolName == "TimeTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            TimeTool(toolId="bad_int")

    def use_paris_timezone(self):
        """
            put the test at the hour of Paris, the original timezone is given back at the end of the test
        """
        if not hasattr(time, "tzset") or not TimeTool.check_timezone_conformity("Europe/Paris"):
            self.skipTest("this system does not allow to change the timezone of a program")

        environment = mock.patch.dict(os.environ, {"TZ": "Europe/Paris"})
        self.addCleanup(time.tzset)
        self.addCleanup(environment.stop)
        environment.start()
        time.tzset()

    """check methods"""
    def test_check_number_conformity(self):
        for number in [0, 1, -5, 2.5, -0.1]:
            assert TimeTool.check_number_conformity(number) == True

        for badNumber in [True, False, None, "5", [], float("nan"), float("inf"), -float("inf"), 10 ** 400]:
            assert TimeTool.check_number_conformity(badNumber) == False

    def test_check_iso_format_conformity(self):
        for isoFormat in ["2026-12-26", "2026-12-26T14:30:00", "2026-12-26T14:30:00.123456", "2026-12-26T14:30:00+02:00", "2026-12-26T14:30:00Z"]:
            assert TimeTool.check_iso_format_conformity(isoFormat) == True

        for badFormat in ["", "26/12/2026", "2026-13-01", "2026-02-30", None, 5]:
            assert TimeTool.check_iso_format_conformity(badFormat) == False

    def test_check_timezone_conformity(self):
        assert TimeTool.check_timezone_conformity("UTC") == True
        assert TimeTool.check_timezone_conformity("utc") == True

        for badTimezone in ["", "Mars/Base", None, 5]:
            assert TimeTool.check_timezone_conformity(badTimezone) == False

    """now methods"""
    @freeze_time("2026-12-26 14:30:00")
    def test_now_methods(self):
        assert TimeTool.get_current_datetime() == datetime(2026, 12, 26, 14, 30)
        assert TimeTool.get_current_datetime().tzinfo is None
        assert TimeTool.get_current_utc_datetime() == datetime(2026, 12, 26, 14, 30, tzinfo=timezone.utc)
        assert TimeTool.get_current_timestamp() == 1798295400

    def test_now_methods_give_the_same_moment(self):
        timestamp = TimeTool.get_current_timestamp()

        assert abs(TimeTool.datetime_to_timestamp(TimeTool.get_current_datetime()) - timestamp) < 60
        assert abs(TimeTool.datetime_to_timestamp(TimeTool.get_current_utc_datetime()) - timestamp) < 60

    """timezone methods"""
    def test_get_timezone(self):
        assert TimeTool.get_timezone("UTC") is timezone.utc
        assert TimeTool.get_timezone("Mars/Base") is None

        # the list of the timezones is simulated: it does not exist on all the computers
        with mock.patch("classes.tools.timeTools.timeTool.ZoneInfo", return_value="simulated timezone") as zoneInfo:
            assert TimeTool.get_timezone("Europe/Paris") == "simulated timezone"
            zoneInfo.assert_called_once_with("Europe/Paris")

    def test_get_available_timezones(self):
        with mock.patch("classes.tools.timeTools.timeTool.available_timezones", return_value={"Europe/Paris", "Asia/Tokyo"}):
            assert TimeTool.get_available_timezones() == ["Asia/Tokyo", "Europe/Paris", "UTC"]

        with mock.patch("classes.tools.timeTools.timeTool.available_timezones", return_value=set()):
            assert TimeTool.get_available_timezones() == ["UTC"]

        with mock.patch("classes.tools.timeTools.timeTool.available_timezones", side_effect=OSError("unreadable")):
            assert TimeTool.get_available_timezones() == ["UTC"]

    def test_get_standard_timezone(self):
        with mock.patch.object(time, "timezone", -3600):
            assert TimeTool.get_standard_timezone().utcoffset(None) == timedelta(hours=1)

    def test_get_utc_offset(self):
        assert TimeTool.check_attribute_type_conformity(TimeTool.get_utc_offset(), int) == True

        with mock.patch.object(TimeTool, "convert_to_utc", return_value=datetime(2026, 12, 26, 13, 30, tzinfo=timezone.utc)):
            assert TimeTool.get_utc_offset(datetime(2026, 12, 26, 14, 30)) == 3600

        assert TimeTool.get_utc_offset("bad_value") is None

    """conversion methods"""
    def test_convert_to_utc(self):
        value = datetime(2026, 12, 26, 14, 30, tzinfo=timezone(timedelta(hours=2)))
        assert TimeTool.convert_to_utc(value) == datetime(2026, 12, 26, 12, 30, tzinfo=timezone.utc)
        assert TimeTool.convert_to_utc(value).tzinfo is timezone.utc

        for badValue in [None, "2026-12-26", 5, datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2)))]:
            assert TimeTool.convert_to_utc(badValue) is None

    def test_convert_to_utc_date_refused_by_the_system(self):
        with mock.patch.object(time, "timezone", -3600):
            assert TimeTool.convert_to_utc(RefusedDatetime(1950, 7, 14, 12, 0)) == datetime(1950, 7, 14, 11, 0, tzinfo=timezone.utc)
            assert TimeTool.convert_to_utc(RefusedDatetime(1, 1, 1)) is None

    def test_normalize_datetime(self):
        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert TimeTool.normalize_datetime(localDatetime) == localDatetime

        normalizedDatetime = TimeTool.normalize_datetime(TimeTool.convert_to_utc(localDatetime))
        assert normalizedDatetime == localDatetime
        assert normalizedDatetime.tzinfo is None

        for badValue in [None, "2026-12-26", 5, datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=2)))]:
            assert TimeTool.normalize_datetime(badValue) is None

    def test_normalize_datetime_date_refused_by_the_system(self):
        refusedDatetime = RefusedDatetime(1950, 7, 14, 11, 0, tzinfo=timezone.utc)

        with (mock.patch.object(time, "timezone", -3600), mock.patch.object(TimeTool, "convert_to_utc", return_value=refusedDatetime)):
            assert TimeTool.normalize_datetime(refusedDatetime) == datetime(1950, 7, 14, 12, 0)

        firstDatetime = RefusedDatetime(1, 1, 1, tzinfo=timezone.utc)

        with (mock.patch.object(time, "timezone", 3600), mock.patch.object(TimeTool, "convert_to_utc", return_value=firstDatetime)):
            assert TimeTool.normalize_datetime(firstDatetime) is None

    def test_convert_to_timezone(self):
        tokyoTimezone = timezone(timedelta(hours=9))
        value = datetime(2026, 12, 26, 20, 0, tzinfo=timezone.utc)

        with mock.patch.object(TimeTool, "get_timezone", return_value=tokyoTimezone):
            convertedDatetime = TimeTool.convert_to_timezone(value, "Asia/Tokyo")
            assert convertedDatetime.replace(tzinfo=None) == datetime(2026, 12, 27, 5, 0)
            assert convertedDatetime == value
            assert TimeTool.convert_to_timezone(datetime(9999, 12, 31, 23, 0, tzinfo=timezone.utc), "Asia/Tokyo") is None

        assert TimeTool.convert_to_timezone(value, "UTC") == value
        assert TimeTool.convert_to_timezone(value, "Mars/Base") is None
        assert TimeTool.convert_to_timezone("bad_value", "UTC") is None

    def test_convert_from_timezone(self):
        tokyoTimezone = timezone(timedelta(hours=9))

        with mock.patch.object(TimeTool, "get_timezone", return_value=tokyoTimezone):
            localDatetime = TimeTool.convert_from_timezone(datetime(2026, 12, 27, 5, 0), "Asia/Tokyo")

        assert localDatetime.tzinfo is None
        assert TimeTool.convert_to_utc(localDatetime) == datetime(2026, 12, 26, 20, 0, tzinfo=timezone.utc)

        assert TimeTool.convert_from_timezone(datetime(2026, 12, 27), "Mars/Base") is None
        assert TimeTool.convert_from_timezone("bad_value", "UTC") is None

    def test_timestamp_conversions(self):
        value = datetime(2026, 12, 26, 14, 30, tzinfo=timezone.utc)
        assert TimeTool.datetime_to_timestamp(value) == 1798295400
        assert TimeTool.datetime_to_timestamp(datetime(1969, 12, 31, tzinfo=timezone.utc)) == -86400
        assert TimeTool.datetime_to_timestamp("bad_value") is None

        for timestamp in [1798295400, 1798295400.5, 0, -86400]:
            localDatetime = TimeTool.timestamp_to_datetime(timestamp)
            assert localDatetime.tzinfo is None
            assert TimeTool.datetime_to_timestamp(localDatetime) == timestamp

        for badTimestamp in [None, "0", True, float("nan"), 10 ** 20]:
            assert TimeTool.timestamp_to_datetime(badTimestamp) is None

    def test_iso_format_conversions(self):
        localDatetime = datetime(2026, 12, 26, 14, 30)
        assert TimeTool.datetime_to_iso_format(localDatetime) == "2026-12-26T14:30:00"
        assert TimeTool.datetime_to_iso_format(datetime(2026, 12, 26, 14, 30, tzinfo=timezone.utc), useUtc=True) == "2026-12-26T14:30:00+00:00"
        assert TimeTool.datetime_to_iso_format("bad_value") == ""
        assert TimeTool.datetime_to_iso_format("bad_value", useUtc=True) == ""

        assert TimeTool.iso_format_to_datetime(" 2026-12-26T14:30:00 ") == localDatetime
        assert TimeTool.iso_format_to_datetime("2026-12-26") == datetime(2026, 12, 26)
        assert TimeTool.iso_format_to_datetime(TimeTool.datetime_to_iso_format(localDatetime, useUtc=True)) == localDatetime

        utcDatetime = datetime(2026, 12, 26, 14, 30, tzinfo=timezone.utc)
        assert TimeTool.convert_to_utc(TimeTool.iso_format_to_datetime("2026-12-26T14:30:00Z")) == utcDatetime
        assert TimeTool.convert_to_utc(TimeTool.iso_format_to_datetime("2026-12-26T16:30:00+02:00")) == utcDatetime

        assert TimeTool.iso_format_to_datetime("bad_value") is None
        assert TimeTool.iso_format_to_datetime(None) is None

    def test_custom_format_conversions(self):
        value = datetime(2026, 12, 26, 14, 30)
        assert TimeTool.datetime_to_custom_format(value, "%d/%m/%Y %H:%M") == "26/12/2026 14:30"
        assert TimeTool.datetime_to_custom_format("bad_value", "%d/%m/%Y") == ""
        assert TimeTool.datetime_to_custom_format(value, None) == ""
        with mock.patch.object(RefusedDatetime, "strftime", side_effect=ValueError("format refused"), create=True):
            assert TimeTool.datetime_to_custom_format(RefusedDatetime(2026, 12, 26), "%Q") == ""

        assert TimeTool.custom_format_to_datetime("26/12/2026 14:30", "%d/%m/%Y %H:%M") == value
        assert TimeTool.custom_format_to_datetime("2026-12-26", "%d/%m/%Y") is None
        assert TimeTool.custom_format_to_datetime(None, "%d/%m/%Y") is None
        assert TimeTool.custom_format_to_datetime("26/12/2026", None) is None

    """text methods"""
    def test_datetime_to_text(self):
        value = datetime(2026, 12, 26, 14, 30, tzinfo=timezone(timedelta(hours=9)))
        text = TimeTool.datetime_to_text(value, language="fr")
        assert "26 décembre 2026" in text
        assert "14:30:00" in text
        assert "+0900" in text

        assert "26/12/2026" in TimeTool.datetime_to_text(value, textFormat="short", language="fr")
        assert "December 26, 2026" in TimeTool.datetime_to_text(value, language="en")

        # the hour of a local datetime must not be written as a UTC hour
        with mock.patch.object(TimeTool, "get_utc_offset", return_value=3600):
            assert "+0100" in TimeTool.datetime_to_text(datetime(2026, 12, 26, 14, 30), language="fr")

        # a UTC datetime, like all the datetime of the core, is written in local time
        assert TimeTool.datetime_to_text(TimeTool.convert_to_utc(datetime(2026, 12, 26, 14, 30)), language="fr") == TimeTool.datetime_to_text(datetime(2026, 12, 26, 14, 30), language="fr")

        assert TimeTool.datetime_to_text("bad_value") == ""
        assert TimeTool.datetime_to_text(value, textFormat="bad_format") == ""
        assert TimeTool.datetime_to_text(value, language="bad_language") == ""

    def test_get_day_name_and_get_month_name(self):
        value = datetime(2026, 12, 26)
        assert TimeTool.get_day_name(value, language="fr") == "samedi"
        assert TimeTool.get_day_name(value, language="en") == "Saturday"
        assert TimeTool.get_month_name(value, language="fr") == "décembre"
        assert TimeTool.get_month_name(value, language="en") == "December"

        for method in [TimeTool.get_day_name, TimeTool.get_month_name]:
            assert method("bad_value") == ""
            assert method(value, language="bad_language") == ""

    def test_duration_to_text(self):
        def read_text(seconds, language="fr"):
            return " ".join(TimeTool.duration_to_text(seconds, language=language).split())

        assert read_text(93605) == "1 jour, 2 heures, 5 secondes"
        assert read_text(60) == "1 minute"
        assert read_text(-60) == "-1 minute"
        assert read_text(0) == "0 seconde"
        assert read_text(59.6) == "1 minute"
        assert read_text(7200, language="en") == "2 hours"

        assert TimeTool.duration_to_text("bad_value") == ""
        assert TimeTool.duration_to_text(60, language="bad_language") == ""

    def test_get_relative_text(self):
        reference = datetime(2026, 12, 26, 14, 30)
        assert TimeTool.get_relative_text(reference - timedelta(hours=3), reference, language="fr") == "il y a 3 heures"
        assert TimeTool.get_relative_text(reference + timedelta(days=2), reference, language="fr") == "dans 2 jours"
        assert TimeTool.get_relative_text(TimeTool.get_current_datetime() - timedelta(minutes=10), language="fr") == "il y a 10 minutes"

        assert TimeTool.get_relative_text("bad_value") == ""
        assert TimeTool.get_relative_text(reference, reference, language="bad_language") == ""

    """duration methods"""
    def test_get_seconds_between(self):
        start = datetime(2026, 12, 26, 14, 30)
        assert TimeTool.get_seconds_between(start, start + timedelta(minutes=1)) == 60
        assert TimeTool.get_seconds_between(start + timedelta(minutes=1), start) == -60
        assert TimeTool.get_seconds_between(start, TimeTool.convert_to_utc(start)) == 0

        assert TimeTool.get_seconds_between("bad_value", start) is None
        assert TimeTool.get_seconds_between(start, "bad_value") is None

    def test_split_duration(self):
        assert TimeTool.split_duration(93784.5) == {"isNegative": False, "days": 1, "hours": 2, "minutes": 3, "seconds": 4.5}
        assert TimeTool.split_duration(-61) == {"isNegative": True, "days": 0, "hours": 0, "minutes": 1, "seconds": 1}
        assert TimeTool.split_duration(0) == {"isNegative": False, "days": 0, "hours": 0, "minutes": 0, "seconds": 0}
        assert TimeTool.split_duration("bad_value") == {}

    def test_add_duration(self):
        value = datetime(2026, 12, 26, 14, 30)
        assert TimeTool.add_duration(value) == value
        assert TimeTool.add_duration(value, days=1, hours=2, minutes=3, seconds=4) == datetime(2026, 12, 27, 16, 33, 4)
        assert TimeTool.add_duration(value, days=-26) == datetime(2026, 11, 30, 14, 30)
        assert value == datetime(2026, 12, 26, 14, 30)

        assert TimeTool.add_duration("bad_value", days=1) is None
        assert TimeTool.add_duration(value, days="1") is None
        assert TimeTool.add_duration(value, days=10 ** 9) is None

    def test_add_months(self):
        value = datetime(2026, 1, 31, 14, 30)
        assert TimeTool.add_months(value, 1) == datetime(2026, 2, 28, 14, 30)
        assert TimeTool.add_months(value, 25) == datetime(2028, 2, 29, 14, 30)
        assert TimeTool.add_months(value, -1) == datetime(2025, 12, 31, 14, 30)
        assert TimeTool.add_months(value, 11) == datetime(2026, 12, 31, 14, 30)
        assert TimeTool.add_months(value, 0) == value

        assert TimeTool.add_months("bad_value", 1) is None
        assert TimeTool.add_months(value, 1.5) is None
        assert TimeTool.add_months(value, True) is None
        assert TimeTool.add_months(value, 100_000) is None
        assert TimeTool.add_months(value, -100_000) is None

    """compare methods"""
    def test_is_past_and_is_future(self):
        now = TimeTool.get_current_datetime()
        past = now - timedelta(hours=1)
        future = now + timedelta(hours=1)

        assert TimeTool.is_past(past) == True
        assert TimeTool.is_past(future) == False
        assert TimeTool.is_future(future) == True
        assert TimeTool.is_future(past) == False
        assert TimeTool.is_future(TimeTool.convert_to_utc(future)) == True

        assert TimeTool.is_past("bad_value") == False
        assert TimeTool.is_future("bad_value") == False

    def test_is_between(self):
        start = datetime(2026, 12, 1)
        end = datetime(2026, 12, 31)

        for value in [start, end, datetime(2026, 12, 26)]:
            assert TimeTool.is_between(value, start, end) == True

        assert TimeTool.is_between(datetime(2026, 11, 30), start, end) == False
        assert TimeTool.is_between(datetime(2027, 1, 1), start, end) == False
        assert TimeTool.is_between("bad_value", start, end) == False

    def test_is_same_day(self):
        assert TimeTool.is_same_day(datetime(2026, 12, 26, 0, 0), datetime(2026, 12, 26, 23, 59)) == True
        assert TimeTool.is_same_day(datetime(2026, 12, 26, 23, 59), datetime(2026, 12, 27, 0, 0)) == False
        assert TimeTool.is_same_day("bad_value", datetime(2026, 12, 26)) == False
        assert TimeTool.is_same_day(datetime(2026, 12, 26), "bad_value") == False

    """calendar methods"""
    def test_get_month_weeks(self):
        weeks = TimeTool.get_month_weeks(2027, 1)
        assert (len(weeks), weeks[0], weeks[-1]) == (5, [0, 0, 0, 0, 1, 2, 3], [25, 26, 27, 28, 29, 30, 31])
        # february 2027 begins a monday: four complete weeks
        assert len(TimeTool.get_month_weeks(2027, 2)) == 4

        for year, month in ((2027, 0), (2027, 13), (0, 1), ("2027", 1), (2027, None)):
            assert TimeTool.get_month_weeks(year, month) == []

    def test_is_leap_year_and_get_days_in_month(self):
        assert TimeTool.is_leap_year(2028) == True
        assert TimeTool.is_leap_year(2000) == True
        assert TimeTool.is_leap_year(2026) == False
        assert TimeTool.is_leap_year(1900) == False
        assert TimeTool.is_leap_year("2028") == False

        assert TimeTool.get_days_in_month(2026, 12) == 31
        assert TimeTool.get_days_in_month(2026, 2) == 28
        assert TimeTool.get_days_in_month(2028, 2) == 29

        for year, month in [(2026, 0), (2026, 13), (0, 1), (10000, 1), ("2026", 1), (2026, "1")]:
            assert TimeTool.get_days_in_month(year, month) == 0

    def test_get_week_number(self):
        assert TimeTool.get_week_number(datetime(2026, 12, 26)) == 52
        assert TimeTool.get_week_number(datetime(2027, 1, 1)) == 53
        assert TimeTool.get_week_number(datetime(2027, 1, 4)) == 1
        assert TimeTool.get_week_number("bad_value") == 0

    def test_get_start_of_day_and_get_end_of_day(self):
        value = datetime(2026, 12, 26, 14, 30, 15, 500)
        assert TimeTool.get_start_of_day(value) == datetime(2026, 12, 26)
        assert TimeTool.get_end_of_day(value) == datetime(2026, 12, 26, 23, 59, 59, 999999)
        assert TimeTool.get_start_of_day("bad_value") is None
        assert TimeTool.get_end_of_day("bad_value") is None

    """measure methods"""
    def test_chronometer(self):
        with mock.patch.object(time, "perf_counter", side_effect=[100.0, 102.5, 110.0]):
            chronometerStart = TimeTool.start_chronometer()
            assert TimeTool.read_chronometer(chronometerStart) == 2.5
            assert TimeTool.read_chronometer(chronometerStart) == 10.0

        assert TimeTool.read_chronometer("bad_value") is None

    def test_wait(self):
        with mock.patch.object(time, "sleep") as sleep:
            assert TimeTool.wait(2.5) == True
            assert TimeTool.wait(0) == True
            assert sleep.call_args_list == [mock.call(2.5), mock.call(0)]

            sleep.reset_mock()
            for badValue in [-1, "2", None, True, float("nan"), float("inf")]:
                assert TimeTool.wait(badValue) == False
            sleep.assert_not_called()

            sleep.side_effect = OverflowError("too long")
            assert TimeTool.wait(1e300) == False

    """portability cases"""
    def test_utc_datetime_shown_in_paris(self):
        self.use_paris_timezone()

        # it is already the next day, month and week in Paris
        value = datetime(2026, 5, 31, 22, 30, tzinfo=timezone.utc)
        assert TimeTool.get_day_name(value, language="fr") == "lundi"
        assert TimeTool.get_month_name(value, language="fr") == "juin"
        assert TimeTool.get_week_number(value) == 23
        assert "1 juin 2026" in TimeTool.datetime_to_text(value, language="fr")
        assert "+0200" in TimeTool.datetime_to_text(value, language="fr")
        assert TimeTool.datetime_to_custom_format(value, "%d/%m/%Y %H:%M %z") == "01/06/2026 00:30 +0200"

        # a datetime of another timezone keeps its hour
        tokyoDatetime = datetime(2026, 6, 1, 7, 30, tzinfo=timezone(timedelta(hours=9)))
        assert TimeTool.datetime_to_custom_format(tokyoDatetime, "%d/%m/%Y %H:%M %z") == "01/06/2026 07:30 +0900"

    def test_timestamp_to_utc_datetime(self):
        assert TimeTool.timestamp_to_utc_datetime(0) == UTC_EPOCH
        assert TimeTool.timestamp_to_utc_datetime(-86400) == datetime(1969, 12, 31, tzinfo=timezone.utc)
        assert TimeTool.timestamp_to_utc_datetime(1.5).tzinfo is timezone.utc

        for badValue in ["bad_value", None, True, float("nan"), 1e300]:
            assert TimeTool.timestamp_to_utc_datetime(badValue) is None

    def test_summer_time_of_paris(self):
        self.use_paris_timezone()

        assert TimeTool.get_utc_offset(datetime(2026, 12, 26)) == 3600
        assert TimeTool.get_utc_offset(datetime(2026, 7, 14)) == 7200

        # 29 march 2026: at 02:00 it is directly 03:00
        beforeSummer = datetime(2026, 3, 28, 12, 0)
        assert TimeTool.add_duration(beforeSummer, days=1) == datetime(2026, 3, 29, 12, 0)
        assert TimeTool.add_duration(beforeSummer, hours=24) == datetime(2026, 3, 29, 13, 0)
        assert TimeTool.get_seconds_between(beforeSummer, datetime(2026, 3, 29, 12, 0)) == 23 * 3600
        assert TimeTool.add_duration(datetime(2026, 3, 28, 2, 30), days=1) == datetime(2026, 3, 29, 3, 30)

        # 25 october 2026: at 03:00 it is 02:00 again, 02:30 exists two times
        firstMoment = datetime(2026, 10, 25, 0, 30, tzinfo=timezone.utc)
        secondMoment = datetime(2026, 10, 25, 1, 30, tzinfo=timezone.utc)
        firstLocal = TimeTool.normalize_datetime(firstMoment)
        secondLocal = TimeTool.normalize_datetime(secondMoment)
        assert (firstLocal.hour, firstLocal.minute, firstLocal.fold) == (2, 30, 0)
        assert (secondLocal.hour, secondLocal.minute, secondLocal.fold) == (2, 30, 1)
        assert TimeTool.get_seconds_between(firstLocal, secondLocal) == 3600
        assert TimeTool.convert_to_utc(secondLocal) == secondMoment

    def test_check_date_conformity_and_get_age(self):
        for date, answer in [("2019-03-08", True), ("2020-02-29", True), ("2019-02-29", False), ("2019-3-8", False), ("20190308", False), ("", False), (None, False), ("2019-03-08\n", False)]:
            assert TimeTool.check_date_conformity(date) == answer, date

        for birthDate, currentDate, age in [("2019-03-08", "2027-03-07", 7), ("2019-03-08", "2027-03-08", 8), ("2004-02-29", "2027-02-28", 22), ("2004-02-29", "2027-03-01", 23), ("2030-01-01", "2027-01-01", -1), ("bad", "2027-01-01", -1), ("2019-03-08", "bad", -1)]:
            assert TimeTool.get_age(birthDate, currentDate) == age, (birthDate, currentDate)

        assert TimeTool.get_age("2000-01-01") >= 27

"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonClassTests_u import *

PARIS = "Europe/Paris"

class Test_programmedTaskTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                creation with bad values
                check_time_conformity
                check_interval_conformity
                check_cron_conformity
                convert_wall_datetime_to_utc and convert_utc_to_wall_datetime
                read_cron_field
                read_cron
                is_cron_day
                get_next_cron_datetime
                get_next_cron_datetime with the current datetime
                get_next_cron_datetime at the end of the calendar
                get_next_daily_datetime
                get_next_interval_datetime
    """

    coreClass = ProgrammedTaskTool

    def setUp(self):
        self.instance = ProgrammedTaskTool(id=1, readOnly=False, description="testDescription")

    def get_next_texts(self, cronText, afterDatetime, count, timezoneName="UTC"):
        """
            method used for get the texts of the next executions of a cron text, one after the other
        """
        texts = []

        for number in range(count):
            afterDatetime = ProgrammedTaskTool.get_next_cron_datetime(cronText, afterDatetime, timezoneName)
            texts.append(afterDatetime.strftime("%Y-%m-%d %H:%M"))

        return texts

    def test_class_conformity(self):
        assert isinstance(self.instance, Tool)
        assert (self.instance.toolType, self.instance.toolName, self.instance.className) == ("programmedTaskTool", "ProgrammedTaskTool", "ProgrammedTaskTool")
        assert self.instance.isConform == True

    def test_creation_with_bad_values(self):
        with self.assertRaises(TypeError):
            ProgrammedTaskTool(toolName=1)

    def test_check_time_conformity(self):
        for dayTime in ("00:00", "07:05", "23:59"):
            assert ProgrammedTaskTool.check_time_conformity(dayTime) == True, dayTime
        for dayTime in ("24:00", "12:60", "7:05", "07:5", "07h05", "07:05:00", "-1:00", "+1:00", " 7:05", "٠٧:٠٥", "", 7, None):
            assert ProgrammedTaskTool.check_time_conformity(dayTime) == False, dayTime

    def test_check_interval_conformity(self):
        for intervalSeconds in (1, 600, MAX_PROGRAMMED_TASK_INTERVAL):
            assert ProgrammedTaskTool.check_interval_conformity(intervalSeconds) == True
        for intervalSeconds in (0, -1, MAX_PROGRAMMED_TASK_INTERVAL + 1, True, 1.5, "60", None):
            assert ProgrammedTaskTool.check_interval_conformity(intervalSeconds) == False

    def test_check_cron_conformity(self):
        for cronText in ("* * * * *", "0 22 * * *", " */10  8-18 1,15 jan-mar MON ", "@daily", "@Hourly", "0 0 31 2 *"):
            assert ProgrammedTaskTool.check_cron_conformity(cronText) == True, cronText
        for cronText in ("", "0 22 * *", "0 22 * * * *", "60 * * * *", "* 24 * * *", "* * 0 * *", "* * * 13 *", "* * * * 8", "@reboot", "a b c d e", 5, None):
            assert ProgrammedTaskTool.check_cron_conformity(cronText) == False, cronText

    def test_conversions(self):
        winter = datetime(2026, 1, 10, 22, 0)
        summer = datetime(2026, 7, 10, 22, 0)

        assert ProgrammedTaskTool.convert_wall_datetime_to_utc(winter, PARIS) == datetime(2026, 1, 10, 21, 0, tzinfo=timezone.utc)
        assert ProgrammedTaskTool.convert_wall_datetime_to_utc(summer, PARIS) == datetime(2026, 7, 10, 20, 0, tzinfo=timezone.utc)

        for timezoneName in ("", PARIS, "UTC"):
            for wallDatetime in (winter, summer):
                utcDatetime = ProgrammedTaskTool.convert_wall_datetime_to_utc(wallDatetime, timezoneName)
                assert utcDatetime.tzinfo == timezone.utc
                assert ProgrammedTaskTool.convert_utc_to_wall_datetime(utcDatetime, timezoneName) == wallDatetime

        # an hour which exists two times
        doubled = datetime(2026, 10, 25, 2, 30)
        assert ProgrammedTaskTool.convert_wall_datetime_to_utc(doubled, PARIS).hour == 0
        assert ProgrammedTaskTool.convert_wall_datetime_to_utc(doubled.replace(fold=1), PARIS).hour == 1

        for value, timezoneName in (("bad", ""), (None, PARIS), (winter, "Unknown/Zone")):
            assert ProgrammedTaskTool.convert_wall_datetime_to_utc(value, timezoneName) is None
            assert ProgrammedTaskTool.convert_utc_to_wall_datetime(value, timezoneName) is None

    def test_read_cron_field(self):
        values = [
            (("5", 0, 59), [5]), (("*", 1, 3), [1, 2, 3]), (("*/15", 0, 59), [0, 15, 30, 45]), (("1-3,8", 1, 31), [1, 2, 3, 8]),
            (("10-20/5", 0, 59), [10, 15, 20]), (("3,1,3", 0, 59), [1, 3]), (("1-1", 0, 59), [1]),
            (("mon,WED", 0, 7, CRON_WEEK_DAY_NAMES), [1, 3]), (("fri-sun", 0, 7, CRON_WEEK_DAY_NAMES), [5, 6, 7]), (("jan-mar", 1, 12, CRON_MONTH_NAMES), [1, 2, 3])
        ]
        for parameters, awaitedValues in values:
            assert ProgrammedTaskTool.read_cron_field(*parameters) == awaitedValues, parameters

        for fieldText in ("", ",", "1,", "5-1", "1-2-3", "-1", "1-", "*/0", "*/", "*/a", "5/2", "60", "mon", "sun", "1.5", "٣", "**", None):
            assert ProgrammedTaskTool.read_cron_field(fieldText, 0, 59) == [], fieldText

    def test_read_cron(self):
        values = ProgrammedTaskTool.read_cron("0 22 1 jan sun,7")
        assert values == {"minutes": [0], "hours": [22], "days": [1], "months": [1], "weekDays": [0], "daysAreFree": False, "weekDaysAreFree": False}

        values = ProgrammedTaskTool.read_cron("@weekly")
        assert (values["hours"], values["weekDays"], values["daysAreFree"], values["weekDaysAreFree"]) == ([0], [0], True, False)
        assert ProgrammedTaskTool.read_cron("bad") == {}

    def test_is_cron_day(self):
        # the 1st of june 2026 is a monday
        monday = datetime(2026, 6, 1)
        values = [("0 0 * * *", True), ("0 0 1 * *", True), ("0 0 2 * *", False), ("0 0 * * mon", True), ("0 0 * * sun", False),
                  ("0 0 2 * mon", True), ("0 0 1 * sun", True), ("0 0 2 * sun", False), ("0 0 * 7 *", False)]

        for cronText, isAwaited in values:
            assert ProgrammedTaskTool.is_cron_day(monday, ProgrammedTaskTool.read_cron(cronText)) == isAwaited, cronText

        assert ProgrammedTaskTool.is_cron_day(monday - timedelta(days=1), ProgrammedTaskTool.read_cron("0 0 * * 7")) == True

    def test_get_next_cron_datetime(self):
        # wednesday
        after = datetime(2026, 12, 30, 22, 0, tzinfo=timezone.utc)

        assert self.get_next_texts("0 22 * * *", after, 2) == ["2026-12-31 22:00", "2027-01-01 22:00"]
        assert self.get_next_texts("0 22 * * *", after - timedelta(seconds=1), 1) == ["2026-12-30 22:00"]
        assert self.get_next_texts("*/20 * * * *", after, 4) == ["2026-12-30 22:20", "2026-12-30 22:40", "2026-12-30 23:00", "2026-12-30 23:20"]
        assert self.get_next_texts("30 7 * * mon-fri", after, 3) == ["2026-12-31 07:30", "2027-01-01 07:30", "2027-01-04 07:30"]
        assert self.get_next_texts("0 8 1 * mon", after, 3) == ["2027-01-01 08:00", "2027-01-04 08:00", "2027-01-11 08:00"]
        assert self.get_next_texts("0 0 29 2 *", after, 2) == ["2028-02-29 00:00", "2032-02-29 00:00"]
        assert self.get_next_texts("0 0 29 2 *", datetime(2096, 3, 1, tzinfo=timezone.utc), 1) == ["2104-02-29 00:00"]

        assert ProgrammedTaskTool.get_next_cron_datetime("0 0 31 2 *", after, "UTC") is None
        for parameters in (("bad", after), ("0 22 * * *", "bad"), ("0 22 * * *", after, "Unknown/Zone")):
            assert ProgrammedTaskTool.get_next_cron_datetime(*parameters) is None

    def test_get_next_cron_datetime_now(self):
        before = datetime.now(timezone.utc)
        nextDatetime = ProgrammedTaskTool.get_next_cron_datetime("* * * * *")

        assert nextDatetime.tzinfo == timezone.utc
        assert timedelta(0) < nextDatetime - before <= timedelta(minutes=2)

    def test_get_next_cron_datetime_end_of_the_calendar(self):
        assert ProgrammedTaskTool.get_next_cron_datetime("0 0 1 1 *", datetime(9999, 6, 1, tzinfo=timezone.utc), "UTC") is None
        assert ProgrammedTaskTool.get_next_cron_datetime("* * * * *", datetime.min.replace(tzinfo=timezone.utc), "UTC") is None

        # an hour which can not be converted is ignored
        with mock.patch.object(ProgrammedTaskTool, "convert_wall_datetime_to_utc", return_value=None):
            assert ProgrammedTaskTool.get_next_cron_datetime("0 0 1 1 *", datetime(2026, 6, 1, tzinfo=timezone.utc), "UTC") is None

    def test_get_next_daily_datetime(self):
        after = datetime(2026, 7, 10, 12, 0, tzinfo=timezone.utc)

        assert ProgrammedTaskTool.get_next_daily_datetime("22:00", after, PARIS) == datetime(2026, 7, 10, 20, 0, tzinfo=timezone.utc)
        assert ProgrammedTaskTool.get_next_daily_datetime("07:05", after, PARIS) == datetime(2026, 7, 11, 5, 5, tzinfo=timezone.utc)
        assert ProgrammedTaskTool.convert_utc_to_wall_datetime(ProgrammedTaskTool.get_next_daily_datetime("22:00")).strftime("%H:%M") == "22:00"

        for dayTime in ("25:00", "* *", None):
            assert ProgrammedTaskTool.get_next_daily_datetime(dayTime, after) is None

    def test_get_next_interval_datetime(self):
        start = datetime(2026, 12, 30, 14, 0, tzinfo=timezone.utc)

        for minutes, awaitedMinutes in ((-60, 0), (-1, 0), (0, 10), (5, 10), (10, 20), (25, 30)):
            assert ProgrammedTaskTool.get_next_interval_datetime(600, start, start + timedelta(minutes=minutes)) == start + timedelta(minutes=awaitedMinutes), minutes

        assert ProgrammedTaskTool.get_next_interval_datetime(60, start) > datetime.now(timezone.utc)
        assert ProgrammedTaskTool.get_next_interval_datetime(MAX_PROGRAMMED_TASK_INTERVAL, start, datetime(9999, 1, 1, tzinfo=timezone.utc)) is None

        for parameters in ((0, start), (60, None), (60, "bad"), (60, start, "bad")):
            assert ProgrammedTaskTool.get_next_interval_datetime(*parameters) is None

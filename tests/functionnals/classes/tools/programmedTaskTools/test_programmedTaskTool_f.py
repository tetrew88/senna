"""extra import"""
import unittest
from datetime import datetime, timezone

"""core imports"""
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonToolTests_f import *

PARIS = "Europe/Paris"

class Test_programmedTaskTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTool

            heritage:
                CommonToolTests_f

            test scenarios (in addition to the inherited tests):
                1. The shutters are closed at 22:00 on the clock of the house, all the days of a year
                2. Day of the summer time: an hour which does not exist
                3. Day of the winter time: an hour which exists two times
                4. A cron text for all the hours follows the real time during the changes of hour
                5. Usual cron texts of a house
    """

    coreClass = ProgrammedTaskTool

    def setUp(self):
        self.baseData = {"id": 1, "toolId": 1, "toolVersion": "1.0.0", "toolConfig": {"language": "fr"}, "readOnly": False}

    def get_next_executions(self, cronText, afterDatetime, count):
        """
            method used for get the next executions, one after the other: (text on the clock of Paris, datetime in UTC)
        """
        texts = []
        datetimes = []

        for number in range(count):
            afterDatetime = ProgrammedTaskTool.get_next_cron_datetime(cronText, afterDatetime, PARIS)
            datetimes.append(afterDatetime)
            texts.append(ProgrammedTaskTool.convert_utc_to_wall_datetime(afterDatetime, PARIS).strftime("%d/%m %H:%M"))

        return texts, datetimes

    def test_scenario_all_the_days_of_a_year(self):
        execution = datetime(2026, 1, 1, tzinfo=timezone.utc)
        days = set()

        for number in range(365):
            execution = ProgrammedTaskTool.get_next_daily_datetime("22:00", execution, PARIS)
            wallDatetime = ProgrammedTaskTool.convert_utc_to_wall_datetime(execution, PARIS)
            assert (wallDatetime.year, wallDatetime.strftime("%H:%M")) == (2026, "22:00")
            assert execution.hour in (20, 21)
            days.add(wallDatetime.date())

        assert len(days) == 365

    def test_scenario_summer_time(self):
        after = datetime(2026, 3, 27, 12, 0, tzinfo=timezone.utc)

        texts, datetimes = self.get_next_executions("30 2 * * *", after, 3)
        assert texts == ["28/03 02:30", "29/03 03:30", "30/03 02:30"]

        # the moved hour does not double the normal one
        texts, datetimes = self.get_next_executions("0,30 2,3 * * *", datetime(2026, 3, 28, 12, 0, tzinfo=timezone.utc), 3)
        assert texts == ["29/03 03:00", "29/03 03:30", "30/03 02:00"]

    def test_scenario_winter_time(self):
        texts, datetimes = self.get_next_executions("30 2 * * *", datetime(2026, 10, 24, 12, 0, tzinfo=timezone.utc), 2)
        assert texts == ["25/10 02:30", "26/10 02:30"]
        assert datetimes[0] == datetime(2026, 10, 25, 0, 30, tzinfo=timezone.utc)

    def test_scenario_all_the_hours(self):
        for start in (datetime(2026, 3, 28, 22, 0, tzinfo=timezone.utc), datetime(2026, 10, 24, 22, 0, tzinfo=timezone.utc)):
            texts, datetimes = self.get_next_executions("*/20 * * * *", start, 30)

            for previous, current in zip(datetimes, datetimes[1:]):
                assert (current - previous).total_seconds() == 1200

    def test_scenario_usual_cron_texts(self):
        # wednesday
        after = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)
        values = [("@daily", "31/12 00:00"), ("@weekly", "03/01 00:00"), ("@monthly", "01/01 00:00"), ("0 19 * * tue", "05/01 19:00"), ("0 9-17/4 * * *", "30/12 17:00"), ("0 7 * * fri-sun", "01/01 07:00")]

        for cronText, awaitedText in values:
            assert self.get_next_executions(cronText, after, 1)[0] == [awaitedText], cronText

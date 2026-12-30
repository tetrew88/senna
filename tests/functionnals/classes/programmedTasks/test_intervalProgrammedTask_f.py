"""extra import"""
import unittest
from datetime import datetime, timedelta, timezone

"""core imports"""
from classes.programmedTasks.intervalProgrammedTask import *

NOW = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)

class Test_intervalProgrammedTask_f(unittest.TestCase):
    """
        functional testing class of the IntervalProgrammedTask

            test scenarios:
                1. A task late of some seconds each time keeps its rhythm
                2. A restart of the program does not move the executions
                3. The two changes of hour do not change the rhythm
    """

    def test_functional_late_executions(self):
        task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=600, intervalProgrammedTaskStartDatetime=NOW, readOnly=False)
        task.update_next_execution_datetime(NOW)

        for number in range(1, 145):
            assert task.programmedTaskNextExecutionDatetime == NOW + number * timedelta(minutes=10)
            assert task.start_execution(task.programmedTaskNextExecutionDatetime + timedelta(seconds=7)) == True
            assert task.end_execution() == True

    def test_functional_restart(self):
        task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=600, intervalProgrammedTaskStartDatetime=NOW, readOnly=False)
        task.update_next_execution_datetime(NOW)
        loaded = IntervalProgrammedTask.__init_from_json__(task.to_json())

        assert loaded.programmedTaskNextExecutionDatetime == NOW + timedelta(minutes=10)
        assert loaded.is_missed(NOW + timedelta(minutes=34)) == True
        assert loaded.skip_execution(NOW + timedelta(minutes=34)) == True
        assert loaded.programmedTaskNextExecutionDatetime == NOW + timedelta(minutes=40)

    def test_functional_change_of_hour(self):
        for day in (datetime(2026, 3, 28, 12, 0, tzinfo=timezone.utc), datetime(2026, 10, 24, 12, 0, tzinfo=timezone.utc)):
            task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=SECONDS_PER_HOUR, intervalProgrammedTaskStartDatetime=day)

            for hour in range(24):
                assert task.get_next_execution_datetime(day + timedelta(hours=hour)) == day + timedelta(hours=hour + 1)

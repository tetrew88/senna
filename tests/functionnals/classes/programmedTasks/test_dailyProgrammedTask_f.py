"""extra import"""
import os
import time
import unittest
from datetime import datetime, timedelta, timezone
from unittest import mock

"""core imports"""
from classes.messages.message import Message
from classes.programmedTasks.dailyProgrammedTask import *
from classes.registries.classRegistry import ClassRegistry

class Test_dailyProgrammedTask_f(unittest.TestCase):
    """
        functional testing class of the DailyProgrammedTask

            test scenarios:
                1. The shutters are closed at 22:00 during 10 days
                2. The hour stays the same during the changes of hour of Paris
                3. A backup missed during the night is done in the morning
                4. A task is sent to another computer in a signed message
    """

    def execute(self, task):
        """
            method used for execute a task at its planned hour

                return:
                    datetime of the execution
        """
        currentDatetime = task.programmedTaskNextExecutionDatetime
        assert task.is_due(currentDatetime - timedelta(seconds=1)) == False
        assert task.is_due(currentDatetime) == True
        assert task.start_execution(currentDatetime) == True
        assert task.end_execution() == True

        return currentDatetime

    def test_functional_ten_days(self):
        task = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", readOnly=False)
        executions = [self.execute(task) for number in range(10)]

        assert task.programmedTaskExecutionsCount == 10
        assert len({TimeTool.normalize_datetime(execution).date() for execution in executions}) == 10
        assert {TimeTool.normalize_datetime(execution).strftime("%H:%M") for execution in executions} == {"22:00"}

    def test_functional_change_of_hour(self):
        if not hasattr(time, "tzset"):
            self.skipTest("the timezone of a program can not be changed on this system")

        environment = mock.patch.dict(os.environ, {"TZ": "Europe/Paris"})
        self.addCleanup(time.tzset)
        self.addCleanup(environment.stop)
        environment.start()
        time.tzset()

        task = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", readOnly=False)
        assert task.get_next_execution_datetime(datetime(2026, 3, 28, 12, 0, tzinfo=timezone.utc)) == datetime(2026, 3, 28, 21, 0, tzinfo=timezone.utc)
        assert task.get_next_execution_datetime(datetime(2026, 3, 29, 12, 0, tzinfo=timezone.utc)) == datetime(2026, 3, 29, 20, 0, tzinfo=timezone.utc)
        assert task.get_next_execution_datetime(datetime(2026, 10, 25, 12, 0, tzinfo=timezone.utc)) == datetime(2026, 10, 25, 21, 0, tzinfo=timezone.utc)

        # 2:30 does not exist the 29 march, and exists two times the 25 october
        task.dailyProgrammedTaskTime = "02:30"
        assert task.get_next_execution_datetime(datetime(2026, 3, 28, 12, 0, tzinfo=timezone.utc)) == datetime(2026, 3, 29, 1, 30, tzinfo=timezone.utc)
        first = task.get_next_execution_datetime(datetime(2026, 10, 24, 12, 0, tzinfo=timezone.utc))
        assert first == datetime(2026, 10, 25, 0, 30, tzinfo=timezone.utc)
        assert task.get_next_execution_datetime(first) == datetime(2026, 10, 26, 1, 30, tzinfo=timezone.utc)

    def test_functional_missed_backup(self):
        backup = DailyProgrammedTask(dailyProgrammedTaskTime="03:00", programmedTaskIsCaughtUp=True, readOnly=False)
        shutters = DailyProgrammedTask(dailyProgrammedTaskTime="03:00", readOnly=False)
        morning = backup.programmedTaskNextExecutionDatetime + timedelta(hours=5)

        assert (backup.is_due(morning), backup.is_missed(morning)) == (True, False)
        assert (shutters.is_due(morning), shutters.is_missed(morning)) == (False, True)

        assert backup.start_execution(morning) == True
        assert TimeTool.normalize_datetime(backup.programmedTaskNextExecutionDatetime).strftime("%H:%M") == "03:00"

    def test_functional_sent_task(self):
        secretKey = Message.create_secret_key()
        registry = ClassRegistry()
        task = DailyProgrammedTask(dailyProgrammedTaskTime="22:00", programmedTaskAction="closeShutters", programmedTaskActionParameters={"rooms": ["salon", "cuisine"]})

        message = Message(messageSender="homeAutomationSystem", messageRecipient="homeAutomationEngine", readOnly=False)
        assert message.set_content_from_instance(task, registry) == True
        assert message.sign(secretKey) == True

        received = Message.__init_from_bytes__(message.to_bytes())
        rebuilt = registry.create_instance_from_dict(received.messageContent, received.messageContentName, awaitedClass=ProgrammedTask)
        assert type(rebuilt) is DailyProgrammedTask
        assert rebuilt == task

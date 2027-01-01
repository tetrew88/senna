"""extra import"""
import time
import unittest

"""core imports"""
from classes.mods.modManager import ModManager
from classes.programmedTasks.programmedTaskManager import *
from tests.commons.testHelpers.testProgrammedTasks import *

class Test_programmedTaskManager_f(ProgrammedTasksTests, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManager

            heritage:
                ProgrammedTasksTests

            test scenarios:
                1. In the background: a task is repeated each second, another one crashes, a third one is very long
                2. Two days of a house: shutters each evening, a power cut, then the computer starts again
                3. The task of a mod waits for its mod after a restart
    """

    def test_scenario_background(self):
        manager = self.create_manager(logFilePath=os.path.join(self.directory, "logs", "tasks.log"))
        self.addCleanup(manager.stop)

        for name, action in [("lights", "write"), ("bins", "crash"), ("movies", "wait")]:
            assert manager.add_programmed_task(self.create_task(name, action, intervalProgrammedTaskSeconds=1)) == True

        assert manager.start() == True
        startTime = time.monotonic()

        while (len(self.calls) < 3 or manager.get_crashes_count("bins") < 2) and time.monotonic() - startTime < 60:
            time.sleep(0.02)

        # neither the crash nor the long action stopped the lights
        assert len(self.calls) >= 3 and manager.get_crashes_count("bins") >= 2
        assert manager.get_programmed_task("movies").programmedTaskExecutionsCount == 1
        self.endRequest.set()
        assert manager.stop(30) == True

        # nothing more is launched
        count = len(self.calls)
        time.sleep(1.5)
        assert len(self.calls) == count
        text = LogFileTool.read_file(manager.logFilePath)
        for line in ["programmed task manager started", "programmed task executed: lights", "programmed task crashed: bins (ZeroDivisionError)", "programmed task manager stopped"]:
            assert line in text, line

    def test_scenario_two_days_of_a_house(self):
        # the shutters are always before the save, at any hour of the real day
        now = datetime.now()
        shuttersTime, saveTime = [(now + timedelta(hours=hours)).strftime("%H:%M") for hours in (1, 2)]
        manager = self.create_manager()
        shutters = DailyProgrammedTask(dailyProgrammedTaskTime=shuttersTime, programmedTaskName="shutters", programmedTaskAction="write", programmedTaskActionParameters={"room": "kitchen"}, readOnly=False)
        save = DailyProgrammedTask(dailyProgrammedTaskTime=saveTime, programmedTaskName="save", programmedTaskAction="write", programmedTaskIsCaughtUp=True, readOnly=False)
        assert manager.add_programmed_task(shutters) == manager.add_programmed_task(save) == True

        # first evening: the shutters are closed, then a power cut before the save
        evening = shutters.programmedTaskNextExecutionDatetime
        assert manager.check(evening) == ["shutters"]
        assert manager.wait_executions(30) == True
        assert manager.save_programmed_tasks() == True

        # the computer starts again 2 days later: the shutters are not closed in the middle of the day, the save is done
        restarted = self.create_manager()
        assert restarted.check(evening + timedelta(days=2, hours=-10)) == ["save"]
        assert restarted.wait_executions(30) == True
        assert self.calls == [{"room": "kitchen"}, {}]
        assert sorted(restarted.get_events_names()) == ["ProgrammedTaskExecuted", "ProgrammedTaskMissed", "ProgrammedTaskStarted"]
        assert restarted.get_programmed_task("shutters").programmedTaskNextExecutionDatetime > evening + timedelta(days=1)

    def test_scenario_task_of_a_mod(self):
        class RainTask(IntervalProgrammedTask):
            """
                example of task of a mod
            """

        modManager = ModManager(readOnly=False)
        assert modManager.classRegistry.register_class(RainTask) == True
        manager = self.create_manager()
        assert manager.set_class_registry(modManager.classRegistry) == True
        assert manager.add_programmed_task(RainTask(intervalProgrammedTaskSeconds=60, programmedTaskName="rain", programmedTaskAction="write", readOnly=False)) == True

        # next start: the mod is disabled, the other tasks work and are saved
        restarted = self.create_manager()
        assert restarted.programmedTasksNames == []
        assert restarted.add_programmed_task(self.create_task()) == True

        # the mod is enabled again
        assert restarted.set_class_registry(modManager.classRegistry) == True
        assert restarted.load_programmed_tasks() == True
        assert restarted.programmedTasksNames == ["rain", "shutters"]
        assert restarted.run_programmed_task("rain") == restarted.wait_executions(30) == True
        assert self.calls == [{}]

"""extra import"""
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

"""core imports"""
from classes.programmedTasks.programmedTask import *
from classes.registries.classRegistry import ClassRegistry
from classes.tools.fileTools.jsonFileTool import JsonFileTool

NOW = datetime(2026, 12, 30, 12, 0, tzinfo=timezone.utc)

class CronTestTaskOfMod(ProgrammedTask):
    """
        example of mod, a new way of planning: a cron text kept in extraData
    """
    def get_next_execution_datetime(self, afterDatetime):
        return ProgrammedTaskTool.get_next_cron_datetime(self.extraData.get("cron", ""), afterDatetime)


class Test_programmedTask_f(unittest.TestCase):
    """
        functional testing class of the ProgrammedTask

            test scenarios:
                1. A mod adds its own way of planning, the registry builds it again from its name
                2. A program launches the actions of its tasks by their names, a task which crashes does not stop the others
                3. A task is saved in a file, the program is stopped, then the task is loaded: the missed execution is known
    """

    def test_functional_task_of_a_mod(self):
        task = CronTestTaskOfMod(programmedTaskName="poubelles", programmedTaskAction="sendReminder", extraData={"cron": "*/10 * * * *"}, readOnly=False)
        assert task.programmedTaskState == "waiting"
        assert TimeTool.normalize_datetime(task.programmedTaskNextExecutionDatetime).minute % 10 == 0

        registry = ClassRegistry(readOnly=False)
        assert registry.register_class(CronTestTaskOfMod) == True
        rebuilt = registry.create_instance_from_dict(task.to_dict(), registry.get_class_name(task), awaitedClass=ProgrammedTask)

        assert type(rebuilt) is CronTestTaskOfMod
        assert rebuilt == task

        # bad cron text: the task is never executed, the program continues
        assert CronTestTaskOfMod(extraData={"cron": "bad"}).programmedTaskState == "finished"

    def test_functional_launched_actions(self):
        results = []

        def crash():
            raise ZeroDivisionError("valeur-secrete")

        actions = {"closeShutters": lambda floor: results.append(floor), "crash": crash}
        tasks = [CronTestTaskOfMod(programmedTaskAction="crash", extraData={"cron": "* * * * *"}, readOnly=False),
                 CronTestTaskOfMod(programmedTaskAction="closeShutters", programmedTaskActionParameters={"floor": 2}, extraData={"cron": "* * * * *"}, readOnly=False)]

        for task in tasks:
            currentDatetime = task.programmedTaskNextExecutionDatetime
            assert task.is_due(currentDatetime) == True
            assert task.start_execution(currentDatetime) == True

            try:
                actions[task.programmedTaskAction](**task.programmedTaskActionParameters)
                assert task.end_execution() == True
            except Exception as error:
                assert task.end_execution(type(error).__name__) == True

            assert task.is_due(currentDatetime) == False

        assert results == [2]
        assert [(task.programmedTaskState, task.programmedTaskLastErrorName) for task in tasks] == [("crashed", "ZeroDivisionError"), ("waiting", "")]
        assert "valeur-secrete" not in tasks[0].to_json()

    def test_functional_restart_of_the_program(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "tasks.json")
            task = CronTestTaskOfMod(programmedTaskName="volets", extraData={"cron": "0 22 * * *"}, readOnly=False)
            assert task.start_execution(NOW) == True
            assert JsonFileTool.write_json_file(filePath, task.to_dict()) == True

            loaded = CronTestTaskOfMod.__init_from_dict__(JsonFileTool.read_json_file(filePath))

        # the computer was turned off during the action
        assert loaded.programmedTaskState == "running"
        assert loaded.cancel_execution() == True

        planned = loaded.programmedTaskNextExecutionDatetime
        assert planned == task.programmedTaskNextExecutionDatetime
        currentDatetime = planned + timedelta(hours=9)
        assert loaded.is_missed(currentDatetime) == True
        assert loaded.is_due(currentDatetime) == False

        assert loaded.skip_execution(currentDatetime) == True
        assert loaded.programmedTaskNextExecutionDatetime > currentDatetime
        assert (loaded.programmedTaskExecutionsCount, loaded.programmedTaskState) == (1, "waiting")

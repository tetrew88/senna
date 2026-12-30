"""extra import"""
import sys
import unittest

"""core imports"""
from classes.programmedTasks.programmedTaskManager import *
from tests.commons.testHelpers.testProgrammedTasks import *

SECRETS = ["valeur-secrete", "jeton-secret", "compte-secret"]

class Test_programmedTaskManager_s(ProgrammedTasksTests, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManager

            heritage:
                ProgrammedTasksTests

            test scenarios:
                1. The parameters of an action, the text of its error and the path of the file are never in the log or the events
                2. A file changed by hand never builds another class, never executes something and never writes a false line in the log
                3. An action which calls sys.exit never stops the program or the manager
                4. Tasks added, launched and removed by several threads at the same time
    """

    def test_security_secrets(self):
        manager = self.create_manager(programmedTasksFilePath=os.path.join(self.directory, "compte-secret.json"), logFilePath=os.path.join(self.directory, "tasks.log"))

        def crash(token):
            raise RuntimeError(token)

        manager.add_action("crash", crash, replaceAction=True)
        assert manager.add_programmed_task(self.create_task(action="crash", description="valeur-secrete", programmedTaskActionParameters={"token": "jeton-secret"})) == True
        assert manager.run_programmed_task("shutters") == manager.wait_executions(30) == True
        manager.update_programmed_task("shutters", {"programmedTaskAction": 1, "description": "valeur-secrete"})

        with open(self.filePath, "w") as file:
            file.write("{valeur-secrete")

        manager.programmedTasksFilePath = self.filePath
        assert manager.load_programmed_tasks() == False
        texts = [LogFileTool.read_file(manager.logFilePath), *[event.to_json() for event in manager.events]]
        assert len(texts) == 6

        for secret in SECRETS:
            for text in texts:
                assert secret not in text

    def test_security_changed_file(self):
        logFilePath = os.path.join(self.directory, "tasks.log")
        data = self.create_task().to_dict()
        savedTasks = [{"class": "os", "data": data}, {"class": "ProgrammedTaskManager", "data": data}, {"class": "../../evil", "data": data}, {"class": ["Tool"], "data": data},
                      {"class": "IntervalProgrammedTask", "data": {**data, "programmedTaskName": "good\n2026-12-30 ERROR false line"}},
                      {"class": "IntervalProgrammedTask", "data": {**data, "programmedTaskActionParameters": "bad"}}, None, 1, []]
        JsonFileTool.write_json_file(self.filePath, {"programmedTasks": savedTasks})
        manager = self.create_manager(logFilePath=logFilePath)
        assert manager.programmedTasksNames == []
        assert "false line" not in LogFileTool.read_file(logFilePath)

        # name given by another program
        assert manager.remove_programmed_task("bad\nfalse line") == False
        assert "false line" not in LogFileTool.read_file(logFilePath)

    def test_security_exit(self):
        manager = self.create_manager()
        manager.add_action("exit", sys.exit)
        manager.add_programmed_task(self.create_task(action="exit"))
        manager.add_programmed_task(self.create_task("bins"))
        assert manager.run_programmed_task("shutters") == manager.wait_executions(30) == True
        assert manager.get_programmed_task("shutters").programmedTaskLastErrorName == "SystemExit"
        assert manager.run_programmed_task("bins") == manager.wait_executions(30) == True
        assert self.calls == [{}]

    def test_security_several_threads(self):
        manager = self.create_manager()
        errors = []

        def work(number):
            try:
                for index in range(10):
                    name = f"task {number} {index}"
                    assert manager.add_programmed_task(self.create_task(name)) == True
                    assert manager.run_programmed_task(name) == True
                    manager.check()

                    if index % 2 == 0:
                        assert manager.remove_programmed_task(name) == True
            except BaseException as error:
                errors.append(error)

        threads = [threading.Thread(target=work, args=(number,)) for number in range(5)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert errors == []
        assert manager.wait_executions(30) == True
        assert (len(self.calls), manager.programmedTasksCount, manager.runningProgrammedTasksCount) == (50, 25, 0)
        assert manager.save_programmed_tasks() == True
        assert self.create_manager().programmedTasksNames == manager.programmedTasksNames

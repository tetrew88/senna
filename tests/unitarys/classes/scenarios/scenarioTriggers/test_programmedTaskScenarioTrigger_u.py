"""extra import"""
import unittest

"""core imports"""
from classes.scenarios.scenarioTriggers.programmedTaskScenarioTrigger import *
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskStarted import ProgrammedTaskStarted
from tests.commons.commonClassTests_u import *

class Test_programmedTaskScenarioTrigger_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskScenarioTrigger

            test list:
                creation
                programmedTaskScenarioTriggerTaskName
                is_triggered
                update and from_dict
    """

    coreClass = ProgrammedTaskScenarioTrigger

    def setUp(self):
        self.instance = ProgrammedTaskScenarioTrigger(programmedTaskScenarioTriggerTaskName="every morning", scenarioTriggerName="first", id=1, readOnly=False)

    def test_creation(self):
        assert isinstance(self.instance, ScenarioTrigger)
        assert ProgrammedTaskScenarioTrigger().programmedTaskScenarioTriggerTaskName == ""
        assert "programmedTaskScenarioTriggerTaskName: every morning" in str(self.instance)

    def test_programmedTaskScenarioTriggerTaskName(self):
        self.instance.programmedTaskScenarioTriggerTaskName = "every evening"
        assert self.instance.programmedTaskScenarioTriggerTaskName == "every evening"
        assert self.instance.check_programmedTaskScenarioTriggerTaskName_conformity() == True
        assert self.instance.update({"programmedTaskScenarioTriggerTaskName": "every evening"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.programmedTaskScenarioTriggerTaskName = value
            with self.assertRaises(TypeError):
                type(self.instance)(programmedTaskScenarioTriggerTaskName=value)

        self.instance._programmedTaskScenarioTriggerTaskName = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_programmedTaskScenarioTriggerTaskName_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.programmedTaskScenarioTriggerTaskName = "every evening"

    def test_is_triggered(self):
        event = ProgrammedTaskExecuted(targetProgrammedTaskName="every morning")
        assert self.instance.is_triggered(event, None) == True

        for otherEvent in (ProgrammedTaskExecuted(targetProgrammedTaskName="every evening"), ProgrammedTaskStarted(targetProgrammedTaskName="every morning"), None):
            assert self.instance.is_triggered(otherEvent, None) == False

        # a trigger without name does not accept a task without name
        assert ProgrammedTaskScenarioTrigger().is_triggered(ProgrammedTaskExecuted(), None) == False

    def test_update(self):
        assert self.instance.update({"description": "new", "unknownKey": 1}) == True
        assert self.instance.description == "new"
        assert (self.instance.update({"unknownKey": 1}), self.instance.update(None)) == (False, False)

        self.instance.lock()
        assert self.instance.update({"description": "other"}) == False

    def test_from_dict(self):
        other = self.coreClass(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert self.coreClass().from_dict(self.instance.to_dict()) == False
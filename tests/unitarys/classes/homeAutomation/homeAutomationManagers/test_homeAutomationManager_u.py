"""extra import"""
from unittest import mock
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.homeAutomationManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testStorages import *


class Test_homeAutomationManager_u(StoragesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManager

            heritage:
                StoragesTests
                CommonClassTests_u

            test list:
                creation
                open
                event text
                error in on_event
                log
    """

    coreClass = HomeAutomationManager

    def setUp(self):
        StoragesTests.setUp(self)
        self.instance = HomeAutomationManager(managerName="home", logFilePath=os.path.join(self.directory, "logs", "home.log"), readOnly=False)
        self.instance.on_event = self.receivedEvents.append

    def test_creation(self):
        assert self.instance.isConform == True

        for name in ["managerName", "logFilePath"]:
            with self.assertRaises(TypeError):
                HomeAutomationManager(**{name: 1})
            with self.assertRaises(TypeError):
                setattr(self.instance, name, 1)
            with self.assertRaises(PermissionError):
                setattr(HomeAutomationManager(), name, "")
            setattr(self.instance, name, "other")
            assert self.instance.update({name: "a", "unknown": 1}) == True
            assert f"{name}: a" in str(self.instance)

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", 1)
            assert (self.instance.isConform, str(self.instance)) == (False, "class not conform")
            setattr(self.instance, f"_{name}", backup)

        with self.assertRaises(PermissionError):
            self.instance.managerIsOpen = True
        assert self.instance.update({"id": 2}) == True
        assert self.instance.update({}) == self.instance.update(1) == HomeAutomationManager().update({"managerName": "a"}) == False

        other = HomeAutomationManager(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        for badData in [1, {}, {**self.instance.to_dict(), "id": "bad"}]:
            assert other.from_dict(badData) == False
        assert HomeAutomationManager().from_dict(self.instance.to_dict()) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert other.from_dict(self.instance.to_dict()) == False

        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_open(self):
        assert self.instance.managerIsOpen == self.instance.is_available() == False
        assert self.instance.open("not_a_storage") == HomeAutomationManager().open(ElementStorage()) == False
        assert self.get_events_names() == []

        assert self.instance.open(self.create_storage(False)) == False
        assert self.receivedEvents[0].subEvent == "storage not ready"
        assert self.get_events_names() == ["FailedOpenHomeAutomationManager"]
        assert self.instance.managerIsOpen == False

        assert self.instance.open(self.create_storage()) == True
        assert self.instance.managerIsOpen == self.instance.is_available() == True
        assert (self.receivedEvents[0].targetManagerName, self.receivedEvents[0].targetManagerIsOpen) == ("home", True)
        assert self.get_events_names() == ["HomeAutomationManagerOpened"]

    def test_event_text(self):
        assert self.instance.get_event_text(Event(event="opened")) == "opened"
        assert self.instance.get_event_text(Event(event="opened", subEvent="again")) == "opened: again"

    def test_error_in_on_event(self):
        def fail(event):
            raise ValueError("valeur-secrete")

        self.instance.on_event = fail
        assert self.instance.emit_event(Event(event="opened")) == False
        text = LogFileTool.read_file(self.instance.logFilePath)
        assert "on_event failed: ValueError" in text
        assert "valeur-secrete" not in text

        # method of the class, written again by the programs
        assert HomeAutomationManager().emit_event(Event()) == True

    def test_log(self):
        assert HomeAutomationManager().write_log("message") == False
        assert self.instance.write_log("message") == self.instance.write_log("other message", "ERROR") == True
        self.instance.managerName = ""
        assert self.instance.write_log("without name") == True
        text = LogFileTool.read_file(self.instance.logFilePath)
        for part in ["home", "HomeAutomationManager", "other message", "ERROR"]:
            assert part in text

        with mock.patch.object(LogFileTool, "is_log_rotation_needed", return_value=True), mock.patch.object(LogFileTool, "rotate_log_file") as rotate:
            assert self.instance.write_log("message") == True
        rotate.assert_called_once_with(self.instance.logFilePath)

        # the folder of the log can not be created
        self.instance.logFilePath = os.path.join(self.directory, "logs", "home.log", "home.log")
        assert self.instance.write_log("message") == False
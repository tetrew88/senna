"""extra import"""
import unittest

"""core imports"""
from classes.notifications.notificationManager import NotificationManager
from classes.scenarios.scenario import Scenario
from classes.scenarios.scenarioActions.notificationScenarioAction import *
from classes.storages.elementStorage import ElementStorage
from tests.commons.commonClassTests_u import *

class Test_notificationScenarioAction_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NotificationScenarioAction

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                execute
                update
                from_dict
    """

    coreClass = NotificationScenarioAction

    def setUp(self):
        self.instance = NotificationScenarioAction(notificationScenarioActionTitle="motion", notificationScenarioActionText="corridor", notificationScenarioActionLevel="warning", scenarioActionName="warn", id=1, readOnly=False)

    def test_creation(self):
        action = NotificationScenarioAction()
        assert isinstance(action, ScenarioAction)
        assert (action.notificationScenarioActionTitle, action.notificationScenarioActionText, action.notificationScenarioActionLevel) == ("", "", "information")
        assert NotificationScenarioAction.get_hidden_attributes_names() == ["notificationScenarioActionText"]
        assert "notificationScenarioActionTitle: motion" in str(self.instance)

    def test_attributes(self):
        values = {
            "notificationScenarioActionTitle": (["new", ""], [1, None, "x" * 101, "two\nlines"]),
            "notificationScenarioActionText": (["new", "", "two\nlines"], [1, None, "x" * 501]),
            "notificationScenarioActionLevel": (["good", "error"], ["", "other", None])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(NotificationScenarioAction(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                with self.assertRaises(TypeError):
                    NotificationScenarioAction(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(NotificationScenarioAction(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", badValues[0])
            assert getattr(self.instance, f"check_{name}_conformity")() == False
            assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)
            setattr(self.instance, f"_{name}", backup)

        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_execute(self):
        scenario = Scenario(scenarioName="alarm", readOnly=False)
        manager = NotificationManager(readOnly=False)
        assert manager.open(ElementStorage(readOnly=False)) == True
        assert self.instance.execute(scenario, {NOTIFICATION_MANAGER: manager}) == []
        notification = manager.get_notifications()[0]
        assert (notification.notificationTitle, notification.notificationText, notification.notificationLevel, notification.notificationSender) == ("motion", "corridor", "warning", "alarm")

        assert self.instance.execute(scenario, {})[0]["reason"] == "noNotificationManager"
        self.instance.notificationScenarioActionTitle = ""
        assert self.instance.execute(scenario, {NOTIFICATION_MANAGER: manager})[0]["reason"] == "notificationNotSent"

    def test_update(self):
        newValues = {"notificationScenarioActionTitle": "a", "notificationScenarioActionText": "b", "notificationScenarioActionLevel": "good"}
        assert self.instance.update({**newValues, "unknownKey": 1}) == True
        assert {name: getattr(self.instance, name) for name in newValues} == newValues
        assert self.instance.update({"description": "new"}) == True
        assert self.instance.update({"unknownKey": 1}) == self.instance.update(None) == NotificationScenarioAction().update(newValues) == False

    def test_from_dict(self):
        other = NotificationScenarioAction(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        assert other.to_dict() == self.instance.to_dict()

        text = str(other)
        for data in ({}, None, {**self.instance.to_dict(), "id": "bad"}):
            assert other.from_dict(data) == False
            assert str(other) == text

        assert NotificationScenarioAction().from_dict(self.instance.to_dict()) == False

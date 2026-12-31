"""extra import"""
import unittest

"""core imports"""
from classes.homeAutomation.scenarios.scenarioTriggers.placeScenarioTrigger import *
from classes.events.placeEvents.placeOperationEvents.placeMeasureLost import PlaceMeasureLost
from tests.commons.commonClassTests_u import *

class Test_placeScenarioTrigger_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PlaceScenarioTrigger

            test list:
                creation
                placeScenarioTriggerPlaceId
                placeScenarioTriggerValueType
                placeScenarioTriggerComparison
                placeScenarioTriggerValueContent
                is_triggered
                detections and get_event_contents
                update and from_dict
    """

    coreClass = PlaceScenarioTrigger

    def setUp(self):
        self.instance = PlaceScenarioTrigger(placeScenarioTriggerPlaceId="kitchenId", placeScenarioTriggerValueContent=19, scenarioTriggerName="cold", id=1, readOnly=False)

    def test_creation(self):
        default = PlaceScenarioTrigger()
        assert isinstance(self.instance, ScenarioTrigger)
        assert (default.placeScenarioTriggerPlaceId, default.placeScenarioTriggerValueType, default.placeScenarioTriggerComparison, default.placeScenarioTriggerValueContent) == ("", "temperature", "lower", 0)
        assert "placeScenarioTriggerPlaceId: kitchenId" in str(self.instance)

    def test_placeScenarioTriggerPlaceId(self):
        self.instance.placeScenarioTriggerPlaceId = "corridor"
        assert self.instance.placeScenarioTriggerPlaceId == "corridor"
        assert self.instance.check_placeScenarioTriggerPlaceId_conformity() == True
        assert self.instance.update({"placeScenarioTriggerPlaceId": "corridor"}) == True

        for value in ["line\nbreak", " space", "a" * 101, 1, None]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioTriggerPlaceId = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioTriggerPlaceId=value)

        self.instance._placeScenarioTriggerPlaceId = ["line\nbreak", " space", "a" * 101, 1, None][0]
        assert self.instance.check_placeScenarioTriggerPlaceId_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioTriggerPlaceId = "corridor"

    def test_placeScenarioTriggerValueType(self):
        self.instance.placeScenarioTriggerValueType = "humidity"
        assert self.instance.placeScenarioTriggerValueType == "humidity"
        assert self.instance.check_placeScenarioTriggerValueType_conformity() == True
        assert self.instance.update({"placeScenarioTriggerValueType": "humidity"}) == True

        for value in ["", " space", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioTriggerValueType = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioTriggerValueType=value)

        self.instance._placeScenarioTriggerValueType = ["", " space", 1, None][0]
        assert self.instance.check_placeScenarioTriggerValueType_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioTriggerValueType = "humidity"

    def test_placeScenarioTriggerComparison(self):
        self.instance.placeScenarioTriggerComparison = "higher"
        assert self.instance.placeScenarioTriggerComparison == "higher"
        assert self.instance.check_placeScenarioTriggerComparison_conformity() == True
        assert self.instance.update({"placeScenarioTriggerComparison": "higher"}) == True

        for value in ["bigger", "", 1, None]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioTriggerComparison = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioTriggerComparison=value)

        self.instance._placeScenarioTriggerComparison = ["bigger", "", 1, None][0]
        assert self.instance.check_placeScenarioTriggerComparison_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioTriggerComparison = "higher"

    def test_placeScenarioTriggerValueContent(self):
        self.instance.placeScenarioTriggerValueContent = 19.5
        assert self.instance.placeScenarioTriggerValueContent == 19.5
        assert self.instance.check_placeScenarioTriggerValueContent_conformity() == True
        assert self.instance.update({"placeScenarioTriggerValueContent": 19.5}) == True

        for value in [None, [], {}, float("nan")]:
            with self.assertRaises(TypeError):
                self.instance.placeScenarioTriggerValueContent = value
            with self.assertRaises(TypeError):
                type(self.instance)(placeScenarioTriggerValueContent=value)

        self.instance._placeScenarioTriggerValueContent = [None, [], {}, float("nan")][0]
        assert self.instance.check_placeScenarioTriggerValueContent_conformity() == False
        assert (self.instance.isConform, self.instance.to_dict(), str(self.instance)) == (False, {}, NOT_CONFORM_TEXT)

        locked = type(self.instance)()
        with self.assertRaises(PermissionError):
            locked.placeScenarioTriggerValueContent = 19.5

    def create_event(self, eventClass: type, oldValue: str, newValue: str, valueType: str = "temperature", placeId: str = "kitchenId"):
        """
            method used for create the event of a PlaceMonitor
        """
        return eventClass(targetClassUuid=placeId, placeAttributeName=valueType, placeOldValue=oldValue, placeNewValue=newValue)

    def test_is_triggered(self):
        for oldValue, newValue, answer in [("19.5", "18.9", True), ("18.9", "18", False), ("18", "19", False), ("", "18", True), ("", "20", False), ("20", "text", False)]:
            assert self.instance.is_triggered(self.create_event(PlaceMeasureChanged, oldValue, newValue), {}) == answer, (oldValue, newValue)

        # another type, another place, another event
        for event in (self.create_event(PlaceMeasureChanged, "20", "18", "humidity"), self.create_event(PlaceMeasureChanged, "20", "18", placeId="other"), self.create_event(PlaceMeasureLost, "18", ""), None):
            assert self.instance.is_triggered(event, {}) == False

        self.instance.placeScenarioTriggerComparison = "any"
        assert self.instance.is_triggered(self.create_event(PlaceMeasureChanged, "18", "18.5"), {}) == True

        # place not chosen
        assert PlaceScenarioTrigger().is_triggered(self.create_event(PlaceMeasureChanged, "20", "-5", placeId=""), {}) == False

    def test_detections(self):
        trigger = PlaceScenarioTrigger(placeScenarioTriggerPlaceId="kitchenId", placeScenarioTriggerValueType="window", placeScenarioTriggerComparison="equal", placeScenarioTriggerValueContent=True)
        started = self.create_event(PlaceDetectionStarted, "", "True", "window")
        ended = self.create_event(PlaceDetectionEnded, "True", "False", "window")
        assert (trigger.is_triggered(started, {}), trigger.is_triggered(ended, {})) == (True, False)
        assert (trigger.get_event_contents(started), trigger.get_event_contents(ended)) == ((None, True), (True, False))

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
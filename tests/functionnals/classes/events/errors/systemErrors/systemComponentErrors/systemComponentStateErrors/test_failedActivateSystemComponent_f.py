"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedActivateSystemComponent import *

class Test_failedActivateSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateSystemComponent

            attribute:
                failedActivateSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedActivateSystemComponent(self, readOnly: bool = False):
        return FailedActivateSystemComponent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedActivateSystemComponent",
            event="failed activate system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateSystemComponent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.failedActivateSystemComponent = self.build_failedActivateSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedActivateSystemComponent.set_target_from_instance(source) == True
        assert self.failedActivateSystemComponent.targetId == 55
        assert self.failedActivateSystemComponent.targetClassUuid == source.uuid
        assert self.failedActivateSystemComponent.targetComponentName == source.componentName
        assert self.failedActivateSystemComponent.targetComponentType == source.componentType
        assert self.failedActivateSystemComponent.targetSystemId == source.systemId

        assert self.failedActivateSystemComponent.treat() == True
        assert self.failedActivateSystemComponent.processed == True
        assert self.failedActivateSystemComponent.untreat() == True
        assert self.failedActivateSystemComponent.processed == False

        assert self.failedActivateSystemComponent.lock() == True
        assert self.failedActivateSystemComponent.set_target_from_instance(source) == False
        assert self.failedActivateSystemComponent.update({"targetId": 1}) == False
        assert self.failedActivateSystemComponent.unlock() == True
        assert self.failedActivateSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedActivateSystemComponent
        except FailedActivateSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.failedActivateSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedActivateSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedActivateSystemComponent
        with self.assertRaises(ClassStateError):
            raise self.failedActivateSystemComponent
        with self.assertRaises(ClassStateEvent):
            raise self.failedActivateSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedActivateSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedActivateSystemComponent
        with self.assertRaises(Error):
            raise self.failedActivateSystemComponent
        with self.assertRaises(Event):
            raise self.failedActivateSystemComponent
        with self.assertRaises(Exception):
            raise self.failedActivateSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedActivateSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedActivateSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedActivateSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedActivateSystemComponent
        assert received.checksum == self.failedActivateSystemComponent.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedActivateSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedActivateSystemComponent.to_bytes()) == True
        assert target == self.failedActivateSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedActivateSystemComponent.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedActivateSystemComponent = FailedActivateSystemComponent(readOnly=False)
            assert alteredFailedActivateSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedActivateSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedActivateSystemComponent.clone(readOnly=False)
        assert clone != self.failedActivateSystemComponent

        clone._uuid = self.failedActivateSystemComponent.uuid
        clone._instantiationDatetime = self.failedActivateSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedActivateSystemComponent.lastModificationDatetime
        assert clone == self.failedActivateSystemComponent
        assert self.failedActivateSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedActivateSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedActivateSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedActivateSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedActivateSystemComponent.to_dict()) == True
        assert target.checksum == self.failedActivateSystemComponent.checksum

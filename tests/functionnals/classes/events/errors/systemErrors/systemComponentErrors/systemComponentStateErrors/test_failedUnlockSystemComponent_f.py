"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedUnlockSystemComponent import *

class Test_failedUnlockSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedUnlockSystemComponent

            attribute:
                failedUnlockSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnlockSystemComponent(self, readOnly: bool = False):
        return FailedUnlockSystemComponent(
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
            eventType="failedUnlockSystemComponent",
            event="failed unlock system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockSystemComponent",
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
            self.failedUnlockSystemComponent = self.build_failedUnlockSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnlockSystemComponent.set_target_from_instance(source) == True
        assert self.failedUnlockSystemComponent.targetId == 55
        assert self.failedUnlockSystemComponent.targetClassUuid == source.uuid
        assert self.failedUnlockSystemComponent.targetComponentName == source.componentName
        assert self.failedUnlockSystemComponent.targetComponentType == source.componentType
        assert self.failedUnlockSystemComponent.targetSystemId == source.systemId

        assert self.failedUnlockSystemComponent.treat() == True
        assert self.failedUnlockSystemComponent.processed == True
        assert self.failedUnlockSystemComponent.untreat() == True
        assert self.failedUnlockSystemComponent.processed == False

        assert self.failedUnlockSystemComponent.lock() == True
        assert self.failedUnlockSystemComponent.set_target_from_instance(source) == False
        assert self.failedUnlockSystemComponent.update({"targetId": 1}) == False
        assert self.failedUnlockSystemComponent.unlock() == True
        assert self.failedUnlockSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnlockSystemComponent
        except FailedUnlockSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(ClassStateError):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(ClassStateEvent):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(Error):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(Event):
            raise self.failedUnlockSystemComponent
        with self.assertRaises(Exception):
            raise self.failedUnlockSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnlockSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnlockSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedUnlockSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedUnlockSystemComponent
        assert received.checksum == self.failedUnlockSystemComponent.checksum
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

        target = FailedUnlockSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedUnlockSystemComponent.to_bytes()) == True
        assert target == self.failedUnlockSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnlockSystemComponent.to_dict()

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
            alteredFailedUnlockSystemComponent = FailedUnlockSystemComponent(readOnly=False)
            assert alteredFailedUnlockSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnlockSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnlockSystemComponent.clone(readOnly=False)
        assert clone != self.failedUnlockSystemComponent

        clone._uuid = self.failedUnlockSystemComponent.uuid
        clone._instantiationDatetime = self.failedUnlockSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnlockSystemComponent.lastModificationDatetime
        assert clone == self.failedUnlockSystemComponent
        assert self.failedUnlockSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnlockSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnlockSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnlockSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnlockSystemComponent.to_dict()) == True
        assert target.checksum == self.failedUnlockSystemComponent.checksum

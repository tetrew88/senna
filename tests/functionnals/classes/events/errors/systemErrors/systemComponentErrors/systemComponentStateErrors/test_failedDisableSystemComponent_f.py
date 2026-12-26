"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedDisableSystemComponent import *

class Test_failedDisableSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedDisableSystemComponent

            attribute:
                failedDisableSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDisableSystemComponent(self, readOnly: bool = False):
        return FailedDisableSystemComponent(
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
            eventType="failedDisableSystemComponent",
            event="failed disable system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableSystemComponent",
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
            self.failedDisableSystemComponent = self.build_failedDisableSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDisableSystemComponent.set_target_from_instance(source) == True
        assert self.failedDisableSystemComponent.targetId == 55
        assert self.failedDisableSystemComponent.targetClassUuid == source.uuid
        assert self.failedDisableSystemComponent.targetComponentName == source.componentName
        assert self.failedDisableSystemComponent.targetComponentType == source.componentType
        assert self.failedDisableSystemComponent.targetSystemId == source.systemId

        assert self.failedDisableSystemComponent.treat() == True
        assert self.failedDisableSystemComponent.processed == True
        assert self.failedDisableSystemComponent.untreat() == True
        assert self.failedDisableSystemComponent.processed == False

        assert self.failedDisableSystemComponent.lock() == True
        assert self.failedDisableSystemComponent.set_target_from_instance(source) == False
        assert self.failedDisableSystemComponent.update({"targetId": 1}) == False
        assert self.failedDisableSystemComponent.unlock() == True
        assert self.failedDisableSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDisableSystemComponent
        except FailedDisableSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.failedDisableSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedDisableSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDisableSystemComponent
        with self.assertRaises(ClassStateError):
            raise self.failedDisableSystemComponent
        with self.assertRaises(ClassStateEvent):
            raise self.failedDisableSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedDisableSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedDisableSystemComponent
        with self.assertRaises(Error):
            raise self.failedDisableSystemComponent
        with self.assertRaises(Event):
            raise self.failedDisableSystemComponent
        with self.assertRaises(Exception):
            raise self.failedDisableSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedDisableSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDisableSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedDisableSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedDisableSystemComponent
        assert received.checksum == self.failedDisableSystemComponent.checksum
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

        target = FailedDisableSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedDisableSystemComponent.to_bytes()) == True
        assert target == self.failedDisableSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDisableSystemComponent.to_dict()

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
            alteredFailedDisableSystemComponent = FailedDisableSystemComponent(readOnly=False)
            assert alteredFailedDisableSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDisableSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDisableSystemComponent.clone(readOnly=False)
        assert clone != self.failedDisableSystemComponent

        clone._uuid = self.failedDisableSystemComponent.uuid
        clone._instantiationDatetime = self.failedDisableSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedDisableSystemComponent.lastModificationDatetime
        assert clone == self.failedDisableSystemComponent
        assert self.failedDisableSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDisableSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDisableSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDisableSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDisableSystemComponent.to_dict()) == True
        assert target.checksum == self.failedDisableSystemComponent.checksum

"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedInitializeSystemComponent import *

class Test_failedInitializeSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedInitializeSystemComponent

            attribute:
                failedInitializeSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInitializeSystemComponent(self, readOnly: bool = False):
        return FailedInitializeSystemComponent(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedInitializeSystemComponent",
            event="failed initialize system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInitializeSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInitializeSystemComponent",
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
            self.failedInitializeSystemComponent = self.build_failedInitializeSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInitializeSystemComponent.set_target_from_instance(source) == True
        assert self.failedInitializeSystemComponent.targetId == 55
        assert self.failedInitializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedInitializeSystemComponent.targetComponentName == source.componentName
        assert self.failedInitializeSystemComponent.targetComponentType == source.componentType
        assert self.failedInitializeSystemComponent.targetSystemId == source.systemId

        assert self.failedInitializeSystemComponent.treat() == True
        assert self.failedInitializeSystemComponent.processed == True
        assert self.failedInitializeSystemComponent.untreat() == True
        assert self.failedInitializeSystemComponent.processed == False

        assert self.failedInitializeSystemComponent.lock() == True
        assert self.failedInitializeSystemComponent.set_target_from_instance(source) == False
        assert self.failedInitializeSystemComponent.update({"targetId": 1}) == False
        assert self.failedInitializeSystemComponent.unlock() == True
        assert self.failedInitializeSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInitializeSystemComponent
        except FailedInitializeSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(Error):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(Event):
            raise self.failedInitializeSystemComponent
        with self.assertRaises(Exception):
            raise self.failedInitializeSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedInitializeSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInitializeSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedInitializeSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedInitializeSystemComponent
        assert received.checksum == self.failedInitializeSystemComponent.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedInitializeSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedInitializeSystemComponent.to_bytes()) == True
        assert target == self.failedInitializeSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInitializeSystemComponent.to_dict()

        for key, alteredValue in [
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedInitializeSystemComponent = FailedInitializeSystemComponent(readOnly=False)
            assert alteredFailedInitializeSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInitializeSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInitializeSystemComponent.clone(readOnly=False)
        assert clone != self.failedInitializeSystemComponent

        clone._uuid = self.failedInitializeSystemComponent.uuid
        clone._instantiationDatetime = self.failedInitializeSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedInitializeSystemComponent.lastModificationDatetime
        assert clone == self.failedInitializeSystemComponent
        assert self.failedInitializeSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInitializeSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInitializeSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInitializeSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInitializeSystemComponent.to_dict()) == True
        assert target.checksum == self.failedInitializeSystemComponent.checksum

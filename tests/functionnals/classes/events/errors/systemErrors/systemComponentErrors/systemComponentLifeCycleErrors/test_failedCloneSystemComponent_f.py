"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedCloneSystemComponent import *

class Test_failedCloneSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneSystemComponent

            attribute:
                failedCloneSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCloneSystemComponent(self, readOnly: bool = False):
        return FailedCloneSystemComponent(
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
            eventType="failedCloneSystemComponent",
            event="failed clone system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneSystemComponent",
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
            self.failedCloneSystemComponent = self.build_failedCloneSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCloneSystemComponent.set_target_from_instance(source) == True
        assert self.failedCloneSystemComponent.targetId == 55
        assert self.failedCloneSystemComponent.targetClassUuid == source.uuid
        assert self.failedCloneSystemComponent.targetComponentName == source.componentName
        assert self.failedCloneSystemComponent.targetComponentType == source.componentType
        assert self.failedCloneSystemComponent.targetSystemId == source.systemId

        assert self.failedCloneSystemComponent.treat() == True
        assert self.failedCloneSystemComponent.processed == True
        assert self.failedCloneSystemComponent.untreat() == True
        assert self.failedCloneSystemComponent.processed == False

        assert self.failedCloneSystemComponent.lock() == True
        assert self.failedCloneSystemComponent.set_target_from_instance(source) == False
        assert self.failedCloneSystemComponent.update({"targetId": 1}) == False
        assert self.failedCloneSystemComponent.unlock() == True
        assert self.failedCloneSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCloneSystemComponent
        except FailedCloneSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedCloneSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedCloneSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCloneSystemComponent
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCloneSystemComponent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCloneSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedCloneSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedCloneSystemComponent
        with self.assertRaises(Error):
            raise self.failedCloneSystemComponent
        with self.assertRaises(Event):
            raise self.failedCloneSystemComponent
        with self.assertRaises(Exception):
            raise self.failedCloneSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedCloneSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCloneSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedCloneSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedCloneSystemComponent
        assert received.checksum == self.failedCloneSystemComponent.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCloneSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedCloneSystemComponent.to_bytes()) == True
        assert target == self.failedCloneSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCloneSystemComponent.to_dict()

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
            alteredFailedCloneSystemComponent = FailedCloneSystemComponent(readOnly=False)
            assert alteredFailedCloneSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCloneSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCloneSystemComponent.clone(readOnly=False)
        assert clone != self.failedCloneSystemComponent

        clone._uuid = self.failedCloneSystemComponent.uuid
        clone._instantiationDatetime = self.failedCloneSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedCloneSystemComponent.lastModificationDatetime
        assert clone == self.failedCloneSystemComponent
        assert self.failedCloneSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCloneSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCloneSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCloneSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCloneSystemComponent.to_dict()) == True
        assert target.checksum == self.failedCloneSystemComponent.checksum

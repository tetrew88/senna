"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCloneOperatingSystem import *

class Test_failedCloneOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedCloneOperatingSystem

            attribute:
                failedCloneOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCloneOperatingSystem(self, readOnly: bool = False):
        return FailedCloneOperatingSystem(
            id=1,
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCloneOperatingSystem",
            event="failed clone operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCloneOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCloneOperatingSystem",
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
            self.failedCloneOperatingSystem = self.build_failedCloneOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCloneOperatingSystem.set_target_from_instance(source) == True
        assert self.failedCloneOperatingSystem.targetId == 55
        assert self.failedCloneOperatingSystem.targetClassUuid == source.uuid
        assert self.failedCloneOperatingSystem.targetComponentName == source.componentName
        assert self.failedCloneOperatingSystem.targetComponentType == source.componentType
        assert self.failedCloneOperatingSystem.targetSystemId == source.systemId
        assert self.failedCloneOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCloneOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedCloneOperatingSystem.treat() == True
        assert self.failedCloneOperatingSystem.processed == True
        assert self.failedCloneOperatingSystem.untreat() == True
        assert self.failedCloneOperatingSystem.processed == False

        assert self.failedCloneOperatingSystem.lock() == True
        assert self.failedCloneOperatingSystem.set_target_from_instance(source) == False
        assert self.failedCloneOperatingSystem.update({"targetId": 1}) == False
        assert self.failedCloneOperatingSystem.unlock() == True
        assert self.failedCloneOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCloneOperatingSystem
        except FailedCloneOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleError):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(FailedCloneSystemComponent):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(Error):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(Event):
            raise self.failedCloneOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedCloneOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedCloneOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCloneOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedCloneOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedCloneOperatingSystem
        assert received.checksum == self.failedCloneOperatingSystem.checksum
        assert received.targetOperatingSystemRelease == "11"
        assert received.targetOperatingSystemVersion == "10.0.26100"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedCloneOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedCloneOperatingSystem.to_bytes()) == True
        assert target == self.failedCloneOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCloneOperatingSystem.to_dict()

        for key, alteredValue in [
            ("targetOperatingSystemRelease", "12"),
            ("targetOperatingSystemVersion", "12.0.1"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedCloneOperatingSystem = FailedCloneOperatingSystem(readOnly=False)
            assert alteredFailedCloneOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCloneOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCloneOperatingSystem.clone(readOnly=False)
        assert clone != self.failedCloneOperatingSystem

        clone._uuid = self.failedCloneOperatingSystem.uuid
        clone._instantiationDatetime = self.failedCloneOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedCloneOperatingSystem.lastModificationDatetime
        assert clone == self.failedCloneOperatingSystem
        assert self.failedCloneOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCloneOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCloneOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCloneOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCloneOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedCloneOperatingSystem.checksum

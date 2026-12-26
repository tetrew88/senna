"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystem import *

class Test_failedUpdateOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystem

            attribute:
                failedUpdateOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystem(self, readOnly: bool = False):
        return FailedUpdateOperatingSystem(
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
            eventType="failedUpdateOperatingSystem",
            event="failed update operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystem",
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
            self.failedUpdateOperatingSystem = self.build_failedUpdateOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystem.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystem.targetId == 55
        assert self.failedUpdateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystem.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystem.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystem.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystem.treat() == True
        assert self.failedUpdateOperatingSystem.processed == True
        assert self.failedUpdateOperatingSystem.untreat() == True
        assert self.failedUpdateOperatingSystem.processed == False

        assert self.failedUpdateOperatingSystem.lock() == True
        assert self.failedUpdateOperatingSystem.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystem.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystem.unlock() == True
        assert self.failedUpdateOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystem
        except FailedUpdateOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleError):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(FailedUpdateSystemComponent):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystem
        assert received.checksum == self.failedUpdateOperatingSystem.checksum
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

        target = FailedUpdateOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystem.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystem.to_dict()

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
            alteredFailedUpdateOperatingSystem = FailedUpdateOperatingSystem(readOnly=False)
            assert alteredFailedUpdateOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystem.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystem

        clone._uuid = self.failedUpdateOperatingSystem.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystem.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystem
        assert self.failedUpdateOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystem.checksum

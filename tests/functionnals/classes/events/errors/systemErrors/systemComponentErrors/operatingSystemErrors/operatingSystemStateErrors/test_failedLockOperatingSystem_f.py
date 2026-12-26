"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedLockOperatingSystem import *

class Test_failedLockOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedLockOperatingSystem

            attribute:
                failedLockOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedLockOperatingSystem(self, readOnly: bool = False):
        return FailedLockOperatingSystem(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedLockOperatingSystem",
            event="failed lock operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockOperatingSystem",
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
            self.failedLockOperatingSystem = self.build_failedLockOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedLockOperatingSystem.set_target_from_instance(source) == True
        assert self.failedLockOperatingSystem.targetId == 55
        assert self.failedLockOperatingSystem.targetClassUuid == source.uuid
        assert self.failedLockOperatingSystem.targetComponentName == source.componentName
        assert self.failedLockOperatingSystem.targetComponentType == source.componentType
        assert self.failedLockOperatingSystem.targetSystemId == source.systemId
        assert self.failedLockOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedLockOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedLockOperatingSystem.treat() == True
        assert self.failedLockOperatingSystem.processed == True
        assert self.failedLockOperatingSystem.untreat() == True
        assert self.failedLockOperatingSystem.processed == False

        assert self.failedLockOperatingSystem.lock() == True
        assert self.failedLockOperatingSystem.set_target_from_instance(source) == False
        assert self.failedLockOperatingSystem.update({"targetId": 1}) == False
        assert self.failedLockOperatingSystem.unlock() == True
        assert self.failedLockOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedLockOperatingSystem
        except FailedLockOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedLockOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedLockOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedLockOperatingSystem
        with self.assertRaises(FailedLockSystemComponent):
            raise self.failedLockOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise self.failedLockOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedLockOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedLockOperatingSystem
        with self.assertRaises(ClassStateError):
            raise self.failedLockOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise self.failedLockOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedLockOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedLockOperatingSystem
        with self.assertRaises(Error):
            raise self.failedLockOperatingSystem
        with self.assertRaises(Event):
            raise self.failedLockOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedLockOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedLockOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedLockOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedLockOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedLockOperatingSystem
        assert received.checksum == self.failedLockOperatingSystem.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = FailedLockOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedLockOperatingSystem.to_bytes()) == True
        assert target == self.failedLockOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedLockOperatingSystem.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredFailedLockOperatingSystem = FailedLockOperatingSystem(readOnly=False)
            assert alteredFailedLockOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedLockOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedLockOperatingSystem.clone(readOnly=False)
        assert clone != self.failedLockOperatingSystem

        clone._uuid = self.failedLockOperatingSystem.uuid
        clone._instantiationDatetime = self.failedLockOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedLockOperatingSystem.lastModificationDatetime
        assert clone == self.failedLockOperatingSystem
        assert self.failedLockOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedLockOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedLockOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedLockOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedLockOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedLockOperatingSystem.checksum

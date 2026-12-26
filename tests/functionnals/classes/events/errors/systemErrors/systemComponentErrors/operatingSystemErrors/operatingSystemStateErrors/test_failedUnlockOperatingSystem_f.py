"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedUnlockOperatingSystem import *

class Test_failedUnlockOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedUnlockOperatingSystem

            attribute:
                failedUnlockOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnlockOperatingSystem(self, readOnly: bool = False):
        return FailedUnlockOperatingSystem(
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
            eventType="failedUnlockOperatingSystem",
            event="failed unlock operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockOperatingSystem",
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
            self.failedUnlockOperatingSystem = self.build_failedUnlockOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnlockOperatingSystem.set_target_from_instance(source) == True
        assert self.failedUnlockOperatingSystem.targetId == 55
        assert self.failedUnlockOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUnlockOperatingSystem.targetComponentName == source.componentName
        assert self.failedUnlockOperatingSystem.targetComponentType == source.componentType
        assert self.failedUnlockOperatingSystem.targetSystemId == source.systemId
        assert self.failedUnlockOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUnlockOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUnlockOperatingSystem.treat() == True
        assert self.failedUnlockOperatingSystem.processed == True
        assert self.failedUnlockOperatingSystem.untreat() == True
        assert self.failedUnlockOperatingSystem.processed == False

        assert self.failedUnlockOperatingSystem.lock() == True
        assert self.failedUnlockOperatingSystem.set_target_from_instance(source) == False
        assert self.failedUnlockOperatingSystem.update({"targetId": 1}) == False
        assert self.failedUnlockOperatingSystem.unlock() == True
        assert self.failedUnlockOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnlockOperatingSystem
        except FailedUnlockOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(FailedUnlockSystemComponent):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(ClassStateError):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(Error):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(Event):
            raise self.failedUnlockOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedUnlockOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnlockOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnlockOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedUnlockOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedUnlockOperatingSystem
        assert received.checksum == self.failedUnlockOperatingSystem.checksum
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

        target = FailedUnlockOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedUnlockOperatingSystem.to_bytes()) == True
        assert target == self.failedUnlockOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnlockOperatingSystem.to_dict()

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
            alteredFailedUnlockOperatingSystem = FailedUnlockOperatingSystem(readOnly=False)
            assert alteredFailedUnlockOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnlockOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnlockOperatingSystem.clone(readOnly=False)
        assert clone != self.failedUnlockOperatingSystem

        clone._uuid = self.failedUnlockOperatingSystem.uuid
        clone._instantiationDatetime = self.failedUnlockOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnlockOperatingSystem.lastModificationDatetime
        assert clone == self.failedUnlockOperatingSystem
        assert self.failedUnlockOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnlockOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnlockOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnlockOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnlockOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedUnlockOperatingSystem.checksum

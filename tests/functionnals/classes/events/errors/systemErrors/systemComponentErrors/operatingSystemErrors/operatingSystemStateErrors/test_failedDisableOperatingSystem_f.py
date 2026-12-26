"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedDisableOperatingSystem import *

class Test_failedDisableOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedDisableOperatingSystem

            attribute:
                failedDisableOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDisableOperatingSystem(self, readOnly: bool = False):
        return FailedDisableOperatingSystem(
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
            eventType="failedDisableOperatingSystem",
            event="failed disable operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableOperatingSystem",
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
            self.failedDisableOperatingSystem = self.build_failedDisableOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDisableOperatingSystem.set_target_from_instance(source) == True
        assert self.failedDisableOperatingSystem.targetId == 55
        assert self.failedDisableOperatingSystem.targetClassUuid == source.uuid
        assert self.failedDisableOperatingSystem.targetComponentName == source.componentName
        assert self.failedDisableOperatingSystem.targetComponentType == source.componentType
        assert self.failedDisableOperatingSystem.targetSystemId == source.systemId
        assert self.failedDisableOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedDisableOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedDisableOperatingSystem.treat() == True
        assert self.failedDisableOperatingSystem.processed == True
        assert self.failedDisableOperatingSystem.untreat() == True
        assert self.failedDisableOperatingSystem.processed == False

        assert self.failedDisableOperatingSystem.lock() == True
        assert self.failedDisableOperatingSystem.set_target_from_instance(source) == False
        assert self.failedDisableOperatingSystem.update({"targetId": 1}) == False
        assert self.failedDisableOperatingSystem.unlock() == True
        assert self.failedDisableOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDisableOperatingSystem
        except FailedDisableOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(FailedDisableSystemComponent):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(ClassStateError):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(Error):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(Event):
            raise self.failedDisableOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedDisableOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedDisableOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDisableOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedDisableOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedDisableOperatingSystem
        assert received.checksum == self.failedDisableOperatingSystem.checksum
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

        target = FailedDisableOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedDisableOperatingSystem.to_bytes()) == True
        assert target == self.failedDisableOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDisableOperatingSystem.to_dict()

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
            alteredFailedDisableOperatingSystem = FailedDisableOperatingSystem(readOnly=False)
            assert alteredFailedDisableOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDisableOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDisableOperatingSystem.clone(readOnly=False)
        assert clone != self.failedDisableOperatingSystem

        clone._uuid = self.failedDisableOperatingSystem.uuid
        clone._instantiationDatetime = self.failedDisableOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedDisableOperatingSystem.lastModificationDatetime
        assert clone == self.failedDisableOperatingSystem
        assert self.failedDisableOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDisableOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDisableOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDisableOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDisableOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedDisableOperatingSystem.checksum

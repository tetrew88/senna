"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedActivateOperatingSystem import *

class Test_failedActivateOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedActivateOperatingSystem

            attribute:
                failedActivateOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedActivateOperatingSystem(self, readOnly: bool = False):
        return FailedActivateOperatingSystem(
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
            eventType="failedActivateOperatingSystem",
            event="failed activate operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateOperatingSystem",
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
            self.failedActivateOperatingSystem = self.build_failedActivateOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedActivateOperatingSystem.set_target_from_instance(source) == True
        assert self.failedActivateOperatingSystem.targetId == 55
        assert self.failedActivateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedActivateOperatingSystem.targetComponentName == source.componentName
        assert self.failedActivateOperatingSystem.targetComponentType == source.componentType
        assert self.failedActivateOperatingSystem.targetSystemId == source.systemId
        assert self.failedActivateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedActivateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedActivateOperatingSystem.treat() == True
        assert self.failedActivateOperatingSystem.processed == True
        assert self.failedActivateOperatingSystem.untreat() == True
        assert self.failedActivateOperatingSystem.processed == False

        assert self.failedActivateOperatingSystem.lock() == True
        assert self.failedActivateOperatingSystem.set_target_from_instance(source) == False
        assert self.failedActivateOperatingSystem.update({"targetId": 1}) == False
        assert self.failedActivateOperatingSystem.unlock() == True
        assert self.failedActivateOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedActivateOperatingSystem
        except FailedActivateOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(FailedActivateSystemComponent):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(ClassStateError):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(Error):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(Event):
            raise self.failedActivateOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedActivateOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedActivateOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedActivateOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedActivateOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedActivateOperatingSystem
        assert received.checksum == self.failedActivateOperatingSystem.checksum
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

        target = FailedActivateOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedActivateOperatingSystem.to_bytes()) == True
        assert target == self.failedActivateOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedActivateOperatingSystem.to_dict()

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
            alteredFailedActivateOperatingSystem = FailedActivateOperatingSystem(readOnly=False)
            assert alteredFailedActivateOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedActivateOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedActivateOperatingSystem.clone(readOnly=False)
        assert clone != self.failedActivateOperatingSystem

        clone._uuid = self.failedActivateOperatingSystem.uuid
        clone._instantiationDatetime = self.failedActivateOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedActivateOperatingSystem.lastModificationDatetime
        assert clone == self.failedActivateOperatingSystem
        assert self.failedActivateOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedActivateOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedActivateOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedActivateOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedActivateOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedActivateOperatingSystem.checksum

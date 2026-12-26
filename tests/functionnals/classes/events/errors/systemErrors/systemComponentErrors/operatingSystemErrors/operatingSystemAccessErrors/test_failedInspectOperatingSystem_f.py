"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedInspectOperatingSystem import *

class Test_failedInspectOperatingSystem_f(unittest.TestCase):
    """
        functional testing class of the FailedInspectOperatingSystem

            attribute:
                failedInspectOperatingSystem: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedInspectOperatingSystem(self, readOnly: bool = False):
        return FailedInspectOperatingSystem(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="failedInspectOperatingSystem",
            event="failed inspect operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectOperatingSystem",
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
            self.failedInspectOperatingSystem = self.build_failedInspectOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedInspectOperatingSystem.set_target_from_instance(source) == True
        assert self.failedInspectOperatingSystem.targetId == 55
        assert self.failedInspectOperatingSystem.targetClassUuid == source.uuid
        assert self.failedInspectOperatingSystem.targetComponentName == source.componentName
        assert self.failedInspectOperatingSystem.targetComponentType == source.componentType
        assert self.failedInspectOperatingSystem.targetSystemId == source.systemId
        assert self.failedInspectOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedInspectOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedInspectOperatingSystem.treat() == True
        assert self.failedInspectOperatingSystem.processed == True
        assert self.failedInspectOperatingSystem.untreat() == True
        assert self.failedInspectOperatingSystem.processed == False

        assert self.failedInspectOperatingSystem.lock() == True
        assert self.failedInspectOperatingSystem.set_target_from_instance(source) == False
        assert self.failedInspectOperatingSystem.update({"targetId": 1}) == False
        assert self.failedInspectOperatingSystem.unlock() == True
        assert self.failedInspectOperatingSystem.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedInspectOperatingSystem
        except FailedInspectOperatingSystem as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemAccessError):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(FailedInspectSystemComponent):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(ClassAccessError):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(ClassAccessEvent):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(ClassError):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(ClassEvent):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(Error):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(Event):
            raise self.failedInspectOperatingSystem
        with self.assertRaises(Exception):
            raise self.failedInspectOperatingSystem

    def test_scenario_serialization_pipeline(self):
        received = self.failedInspectOperatingSystem

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedInspectOperatingSystem.__init_from_bytes__(received.to_bytes())
                received = FailedInspectOperatingSystem.__init_from_json__(received.to_json())

        assert received == self.failedInspectOperatingSystem
        assert received.checksum == self.failedInspectOperatingSystem.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = FailedInspectOperatingSystem(readOnly=False)
        assert target.from_bytes(self.failedInspectOperatingSystem.to_bytes()) == True
        assert target == self.failedInspectOperatingSystem

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedInspectOperatingSystem.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredFailedInspectOperatingSystem = FailedInspectOperatingSystem(readOnly=False)
            assert alteredFailedInspectOperatingSystem.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedInspectOperatingSystem.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedInspectOperatingSystem.clone(readOnly=False)
        assert clone != self.failedInspectOperatingSystem

        clone._uuid = self.failedInspectOperatingSystem.uuid
        clone._instantiationDatetime = self.failedInspectOperatingSystem.instantiationDatetime
        clone._lastModificationDatetime = self.failedInspectOperatingSystem.lastModificationDatetime
        assert clone == self.failedInspectOperatingSystem
        assert self.failedInspectOperatingSystem.diff(clone) == {}

        clone.targetId = 88
        assert self.failedInspectOperatingSystem.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedInspectOperatingSystem(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedInspectOperatingSystem.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedInspectOperatingSystem.to_dict()) == True
        assert target.checksum == self.failedInspectOperatingSystem.checksum

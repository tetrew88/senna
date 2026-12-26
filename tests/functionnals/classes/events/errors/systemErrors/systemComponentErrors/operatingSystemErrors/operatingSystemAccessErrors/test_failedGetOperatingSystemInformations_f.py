"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedGetOperatingSystemInformations import *

class Test_failedGetOperatingSystemInformations_f(unittest.TestCase):
    """
        functional testing class of the FailedGetOperatingSystemInformations

            attribute:
                failedGetOperatingSystemInformations: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedGetOperatingSystemInformations(self, readOnly: bool = False):
        return FailedGetOperatingSystemInformations(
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
            eventType="failedGetOperatingSystemInformations",
            event="failed get operating system informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetOperatingSystemInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetOperatingSystemInformations",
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
            self.failedGetOperatingSystemInformations = self.build_failedGetOperatingSystemInformations()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedGetOperatingSystemInformations.set_target_from_instance(source) == True
        assert self.failedGetOperatingSystemInformations.targetId == 55
        assert self.failedGetOperatingSystemInformations.targetClassUuid == source.uuid
        assert self.failedGetOperatingSystemInformations.targetComponentName == source.componentName
        assert self.failedGetOperatingSystemInformations.targetComponentType == source.componentType
        assert self.failedGetOperatingSystemInformations.targetSystemId == source.systemId
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedGetOperatingSystemInformations.treat() == True
        assert self.failedGetOperatingSystemInformations.processed == True
        assert self.failedGetOperatingSystemInformations.untreat() == True
        assert self.failedGetOperatingSystemInformations.processed == False

        assert self.failedGetOperatingSystemInformations.lock() == True
        assert self.failedGetOperatingSystemInformations.set_target_from_instance(source) == False
        assert self.failedGetOperatingSystemInformations.update({"targetId": 1}) == False
        assert self.failedGetOperatingSystemInformations.unlock() == True
        assert self.failedGetOperatingSystemInformations.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedGetOperatingSystemInformations
        except FailedGetOperatingSystemInformations as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemAccessError):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(OperatingSystemError):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(SystemComponentError):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(SystemComponentEvent):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(ClassAccessError):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(ClassAccessEvent):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(ClassError):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(ClassEvent):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(Error):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(Event):
            raise self.failedGetOperatingSystemInformations
        with self.assertRaises(Exception):
            raise self.failedGetOperatingSystemInformations

    def test_scenario_serialization_pipeline(self):
        received = self.failedGetOperatingSystemInformations

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedGetOperatingSystemInformations.__init_from_bytes__(received.to_bytes())
                received = FailedGetOperatingSystemInformations.__init_from_json__(received.to_json())

        assert received == self.failedGetOperatingSystemInformations
        assert received.checksum == self.failedGetOperatingSystemInformations.checksum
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

        target = FailedGetOperatingSystemInformations(readOnly=False)
        assert target.from_bytes(self.failedGetOperatingSystemInformations.to_bytes()) == True
        assert target == self.failedGetOperatingSystemInformations

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedGetOperatingSystemInformations.to_dict()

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
            alteredFailedGetOperatingSystemInformations = FailedGetOperatingSystemInformations(readOnly=False)
            assert alteredFailedGetOperatingSystemInformations.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedGetOperatingSystemInformations.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedGetOperatingSystemInformations.clone(readOnly=False)
        assert clone != self.failedGetOperatingSystemInformations

        clone._uuid = self.failedGetOperatingSystemInformations.uuid
        clone._instantiationDatetime = self.failedGetOperatingSystemInformations.instantiationDatetime
        clone._lastModificationDatetime = self.failedGetOperatingSystemInformations.lastModificationDatetime
        assert clone == self.failedGetOperatingSystemInformations
        assert self.failedGetOperatingSystemInformations.diff(clone) == {}

        clone.targetId = 88
        assert self.failedGetOperatingSystemInformations.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedGetOperatingSystemInformations(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedGetOperatingSystemInformations.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedGetOperatingSystemInformations.to_dict()) == True
        assert target.checksum == self.failedGetOperatingSystemInformations.checksum

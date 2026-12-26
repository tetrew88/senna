"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystemTimeToLive import *

class Test_failedUpdateOperatingSystemTimeToLive_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemTimeToLive

            attribute:
                failedUpdateOperatingSystemTimeToLive: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystemTimeToLive(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemTimeToLive(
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
            eventType="failedUpdateOperatingSystemTimeToLive",
            event="failed update operating system time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemTimeToLive",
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
            self.failedUpdateOperatingSystemTimeToLive = self.build_failedUpdateOperatingSystemTimeToLive()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemTimeToLive.targetId == 55
        assert self.failedUpdateOperatingSystemTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemTimeToLive.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystemTimeToLive.treat() == True
        assert self.failedUpdateOperatingSystemTimeToLive.processed == True
        assert self.failedUpdateOperatingSystemTimeToLive.untreat() == True
        assert self.failedUpdateOperatingSystemTimeToLive.processed == False

        assert self.failedUpdateOperatingSystemTimeToLive.lock() == True
        assert self.failedUpdateOperatingSystemTimeToLive.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystemTimeToLive.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystemTimeToLive.unlock() == True
        assert self.failedUpdateOperatingSystemTimeToLive.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystemTimeToLive
        except FailedUpdateOperatingSystemTimeToLive as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemLifeCycleError):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystemTimeToLive
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystemTimeToLive

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystemTimeToLive

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystemTimeToLive.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystemTimeToLive.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystemTimeToLive
        assert received.checksum == self.failedUpdateOperatingSystemTimeToLive.checksum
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

        target = FailedUpdateOperatingSystemTimeToLive(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystemTimeToLive.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystemTimeToLive

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystemTimeToLive.to_dict()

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
            alteredFailedUpdateOperatingSystemTimeToLive = FailedUpdateOperatingSystemTimeToLive(readOnly=False)
            assert alteredFailedUpdateOperatingSystemTimeToLive.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystemTimeToLive.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystemTimeToLive.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystemTimeToLive

        clone._uuid = self.failedUpdateOperatingSystemTimeToLive.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystemTimeToLive.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystemTimeToLive.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystemTimeToLive
        assert self.failedUpdateOperatingSystemTimeToLive.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystemTimeToLive.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystemTimeToLive(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystemTimeToLive.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystemTimeToLive.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystemTimeToLive.checksum

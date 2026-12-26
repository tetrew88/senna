"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedChangeOperatingSystemPriority import *

class Test_failedChangeOperatingSystemPriority_f(unittest.TestCase):
    """
        functional testing class of the FailedChangeOperatingSystemPriority

            attribute:
                failedChangeOperatingSystemPriority: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedChangeOperatingSystemPriority(self, readOnly: bool = False):
        return FailedChangeOperatingSystemPriority(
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
            eventType="failedChangeOperatingSystemPriority",
            event="failed change operating system priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeOperatingSystemPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeOperatingSystemPriority",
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
            self.failedChangeOperatingSystemPriority = self.build_failedChangeOperatingSystemPriority()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedChangeOperatingSystemPriority.set_target_from_instance(source) == True
        assert self.failedChangeOperatingSystemPriority.targetId == 55
        assert self.failedChangeOperatingSystemPriority.targetClassUuid == source.uuid
        assert self.failedChangeOperatingSystemPriority.targetComponentName == source.componentName
        assert self.failedChangeOperatingSystemPriority.targetComponentType == source.componentType
        assert self.failedChangeOperatingSystemPriority.targetSystemId == source.systemId
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedChangeOperatingSystemPriority.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedChangeOperatingSystemPriority.treat() == True
        assert self.failedChangeOperatingSystemPriority.processed == True
        assert self.failedChangeOperatingSystemPriority.untreat() == True
        assert self.failedChangeOperatingSystemPriority.processed == False

        assert self.failedChangeOperatingSystemPriority.lock() == True
        assert self.failedChangeOperatingSystemPriority.set_target_from_instance(source) == False
        assert self.failedChangeOperatingSystemPriority.update({"targetId": 1}) == False
        assert self.failedChangeOperatingSystemPriority.unlock() == True
        assert self.failedChangeOperatingSystemPriority.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedChangeOperatingSystemPriority
        except FailedChangeOperatingSystemPriority as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(OperatingSystemError):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(SystemComponentStateError):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(SystemComponentError):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(SystemComponentEvent):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(ClassStateError):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(ClassStateEvent):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(ClassError):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(ClassEvent):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(Error):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(Event):
            raise self.failedChangeOperatingSystemPriority
        with self.assertRaises(Exception):
            raise self.failedChangeOperatingSystemPriority

    def test_scenario_serialization_pipeline(self):
        received = self.failedChangeOperatingSystemPriority

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedChangeOperatingSystemPriority.__init_from_bytes__(received.to_bytes())
                received = FailedChangeOperatingSystemPriority.__init_from_json__(received.to_json())

        assert received == self.failedChangeOperatingSystemPriority
        assert received.checksum == self.failedChangeOperatingSystemPriority.checksum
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

        target = FailedChangeOperatingSystemPriority(readOnly=False)
        assert target.from_bytes(self.failedChangeOperatingSystemPriority.to_bytes()) == True
        assert target == self.failedChangeOperatingSystemPriority

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedChangeOperatingSystemPriority.to_dict()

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
            alteredFailedChangeOperatingSystemPriority = FailedChangeOperatingSystemPriority(readOnly=False)
            assert alteredFailedChangeOperatingSystemPriority.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedChangeOperatingSystemPriority.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedChangeOperatingSystemPriority.clone(readOnly=False)
        assert clone != self.failedChangeOperatingSystemPriority

        clone._uuid = self.failedChangeOperatingSystemPriority.uuid
        clone._instantiationDatetime = self.failedChangeOperatingSystemPriority.instantiationDatetime
        clone._lastModificationDatetime = self.failedChangeOperatingSystemPriority.lastModificationDatetime
        assert clone == self.failedChangeOperatingSystemPriority
        assert self.failedChangeOperatingSystemPriority.diff(clone) == {}

        clone.targetId = 88
        assert self.failedChangeOperatingSystemPriority.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedChangeOperatingSystemPriority(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedChangeOperatingSystemPriority.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedChangeOperatingSystemPriority.to_dict()) == True
        assert target.checksum == self.failedChangeOperatingSystemPriority.checksum

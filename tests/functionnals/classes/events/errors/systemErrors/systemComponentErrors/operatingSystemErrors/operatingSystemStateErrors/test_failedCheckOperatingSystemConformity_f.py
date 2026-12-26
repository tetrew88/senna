"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedCheckOperatingSystemConformity import *

class Test_failedCheckOperatingSystemConformity_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckOperatingSystemConformity

            attribute:
                failedCheckOperatingSystemConformity: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckOperatingSystemConformity(self, readOnly: bool = False):
        return FailedCheckOperatingSystemConformity(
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
            eventType="failedCheckOperatingSystemConformity",
            event="failed check operating system conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemConformity",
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
            self.failedCheckOperatingSystemConformity = self.build_failedCheckOperatingSystemConformity()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemConformity.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemConformity.targetId == 55
        assert self.failedCheckOperatingSystemConformity.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemConformity.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemConformity.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemConformity.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemConformity.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedCheckOperatingSystemConformity.treat() == True
        assert self.failedCheckOperatingSystemConformity.processed == True
        assert self.failedCheckOperatingSystemConformity.untreat() == True
        assert self.failedCheckOperatingSystemConformity.processed == False

        assert self.failedCheckOperatingSystemConformity.lock() == True
        assert self.failedCheckOperatingSystemConformity.set_target_from_instance(source) == False
        assert self.failedCheckOperatingSystemConformity.update({"targetId": 1}) == False
        assert self.failedCheckOperatingSystemConformity.unlock() == True
        assert self.failedCheckOperatingSystemConformity.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckOperatingSystemConformity
        except FailedCheckOperatingSystemConformity as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemStateError):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(OperatingSystemError):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(SystemComponentStateError):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(ClassStateError):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(ClassStateEvent):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(ClassError):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(ClassEvent):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(Error):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(Event):
            raise self.failedCheckOperatingSystemConformity
        with self.assertRaises(Exception):
            raise self.failedCheckOperatingSystemConformity

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckOperatingSystemConformity

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckOperatingSystemConformity.__init_from_bytes__(received.to_bytes())
                received = FailedCheckOperatingSystemConformity.__init_from_json__(received.to_json())

        assert received == self.failedCheckOperatingSystemConformity
        assert received.checksum == self.failedCheckOperatingSystemConformity.checksum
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

        target = FailedCheckOperatingSystemConformity(readOnly=False)
        assert target.from_bytes(self.failedCheckOperatingSystemConformity.to_bytes()) == True
        assert target == self.failedCheckOperatingSystemConformity

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckOperatingSystemConformity.to_dict()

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
            alteredFailedCheckOperatingSystemConformity = FailedCheckOperatingSystemConformity(readOnly=False)
            assert alteredFailedCheckOperatingSystemConformity.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckOperatingSystemConformity.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckOperatingSystemConformity.clone(readOnly=False)
        assert clone != self.failedCheckOperatingSystemConformity

        clone._uuid = self.failedCheckOperatingSystemConformity.uuid
        clone._instantiationDatetime = self.failedCheckOperatingSystemConformity.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckOperatingSystemConformity.lastModificationDatetime
        assert clone == self.failedCheckOperatingSystemConformity
        assert self.failedCheckOperatingSystemConformity.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckOperatingSystemConformity.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckOperatingSystemConformity(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckOperatingSystemConformity.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckOperatingSystemConformity.to_dict()) == True
        assert target.checksum == self.failedCheckOperatingSystemConformity.checksum

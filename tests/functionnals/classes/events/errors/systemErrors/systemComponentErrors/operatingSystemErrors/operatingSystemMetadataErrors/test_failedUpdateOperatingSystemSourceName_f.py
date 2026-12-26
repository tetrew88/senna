"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemSourceName import *

class Test_failedUpdateOperatingSystemSourceName_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemSourceName

            attribute:
                failedUpdateOperatingSystemSourceName: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystemSourceName(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemSourceName(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateOperatingSystemSourceName",
            event="failed update operating system source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemSourceName",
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
            self.failedUpdateOperatingSystemSourceName = self.build_failedUpdateOperatingSystemSourceName()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemSourceName.targetId == 55
        assert self.failedUpdateOperatingSystemSourceName.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemSourceName.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemSourceName.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemSourceName.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemSourceName.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystemSourceName.treat() == True
        assert self.failedUpdateOperatingSystemSourceName.processed == True
        assert self.failedUpdateOperatingSystemSourceName.untreat() == True
        assert self.failedUpdateOperatingSystemSourceName.processed == False

        assert self.failedUpdateOperatingSystemSourceName.lock() == True
        assert self.failedUpdateOperatingSystemSourceName.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystemSourceName.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystemSourceName.unlock() == True
        assert self.failedUpdateOperatingSystemSourceName.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystemSourceName
        except FailedUpdateOperatingSystemSourceName as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataError):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(FailedUpdateSystemComponentSourceName):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystemSourceName
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystemSourceName

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystemSourceName

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystemSourceName.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystemSourceName.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystemSourceName
        assert received.checksum == self.failedUpdateOperatingSystemSourceName.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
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

        target = FailedUpdateOperatingSystemSourceName(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystemSourceName.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystemSourceName

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystemSourceName.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
            alteredFailedUpdateOperatingSystemSourceName = FailedUpdateOperatingSystemSourceName(readOnly=False)
            assert alteredFailedUpdateOperatingSystemSourceName.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystemSourceName.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystemSourceName.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystemSourceName

        clone._uuid = self.failedUpdateOperatingSystemSourceName.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystemSourceName.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystemSourceName.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystemSourceName
        assert self.failedUpdateOperatingSystemSourceName.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystemSourceName.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystemSourceName(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystemSourceName.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystemSourceName.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystemSourceName.checksum

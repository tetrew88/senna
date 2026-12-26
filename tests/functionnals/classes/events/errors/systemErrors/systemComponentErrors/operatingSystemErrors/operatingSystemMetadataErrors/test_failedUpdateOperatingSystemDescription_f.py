"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemDescription import *

class Test_failedUpdateOperatingSystemDescription_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemDescription

            attribute:
                failedUpdateOperatingSystemDescription: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystemDescription(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemDescription(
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
            eventType="failedUpdateOperatingSystemDescription",
            event="failed update operating system description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemDescription",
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
            self.failedUpdateOperatingSystemDescription = self.build_failedUpdateOperatingSystemDescription()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemDescription.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemDescription.targetId == 55
        assert self.failedUpdateOperatingSystemDescription.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemDescription.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemDescription.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemDescription.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemDescription.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystemDescription.treat() == True
        assert self.failedUpdateOperatingSystemDescription.processed == True
        assert self.failedUpdateOperatingSystemDescription.untreat() == True
        assert self.failedUpdateOperatingSystemDescription.processed == False

        assert self.failedUpdateOperatingSystemDescription.lock() == True
        assert self.failedUpdateOperatingSystemDescription.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystemDescription.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystemDescription.unlock() == True
        assert self.failedUpdateOperatingSystemDescription.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystemDescription
        except FailedUpdateOperatingSystemDescription as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataError):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystemDescription
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystemDescription

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystemDescription

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystemDescription.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystemDescription.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystemDescription
        assert received.checksum == self.failedUpdateOperatingSystemDescription.checksum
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

        target = FailedUpdateOperatingSystemDescription(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystemDescription.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystemDescription

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystemDescription.to_dict()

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
            alteredFailedUpdateOperatingSystemDescription = FailedUpdateOperatingSystemDescription(readOnly=False)
            assert alteredFailedUpdateOperatingSystemDescription.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystemDescription.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystemDescription.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystemDescription

        clone._uuid = self.failedUpdateOperatingSystemDescription.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystemDescription.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystemDescription.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystemDescription
        assert self.failedUpdateOperatingSystemDescription.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystemDescription.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystemDescription(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystemDescription.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystemDescription.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystemDescription.checksum

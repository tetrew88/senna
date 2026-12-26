"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemMetadataErrors.failedUpdateOperatingSystemExtraData import *

class Test_failedUpdateOperatingSystemExtraData_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemExtraData

            attribute:
                failedUpdateOperatingSystemExtraData: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystemExtraData(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemExtraData(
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
            eventType="failedUpdateOperatingSystemExtraData",
            event="failed update operating system extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemExtraData",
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
            self.failedUpdateOperatingSystemExtraData = self.build_failedUpdateOperatingSystemExtraData()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemExtraData.targetId == 55
        assert self.failedUpdateOperatingSystemExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemExtraData.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemExtraData.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemExtraData.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemExtraData.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystemExtraData.treat() == True
        assert self.failedUpdateOperatingSystemExtraData.processed == True
        assert self.failedUpdateOperatingSystemExtraData.untreat() == True
        assert self.failedUpdateOperatingSystemExtraData.processed == False

        assert self.failedUpdateOperatingSystemExtraData.lock() == True
        assert self.failedUpdateOperatingSystemExtraData.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystemExtraData.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystemExtraData.unlock() == True
        assert self.failedUpdateOperatingSystemExtraData.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystemExtraData
        except FailedUpdateOperatingSystemExtraData as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemMetadataError):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(FailedUpdateSystemComponentExtraData):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(SystemComponentMetadataError):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassMetadataError):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystemExtraData
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystemExtraData

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystemExtraData

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystemExtraData.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystemExtraData.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystemExtraData
        assert received.checksum == self.failedUpdateOperatingSystemExtraData.checksum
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

        target = FailedUpdateOperatingSystemExtraData(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystemExtraData.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystemExtraData

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystemExtraData.to_dict()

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
            alteredFailedUpdateOperatingSystemExtraData = FailedUpdateOperatingSystemExtraData(readOnly=False)
            assert alteredFailedUpdateOperatingSystemExtraData.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystemExtraData.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystemExtraData.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystemExtraData

        clone._uuid = self.failedUpdateOperatingSystemExtraData.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystemExtraData.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystemExtraData.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystemExtraData
        assert self.failedUpdateOperatingSystemExtraData.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystemExtraData.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystemExtraData(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystemExtraData.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystemExtraData.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystemExtraData.checksum

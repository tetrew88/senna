"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedUpdateOperatingSystemTags import *

class Test_failedUpdateOperatingSystemTags_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateOperatingSystemTags

            attribute:
                failedUpdateOperatingSystemTags: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateOperatingSystemTags(self, readOnly: bool = False):
        return FailedUpdateOperatingSystemTags(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="failedUpdateOperatingSystemTags",
            event="failed update operating system tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystemTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystemTags",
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
            self.failedUpdateOperatingSystemTags = self.build_failedUpdateOperatingSystemTags()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystemTags.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystemTags.targetId == 55
        assert self.failedUpdateOperatingSystemTags.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystemTags.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystemTags.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystemTags.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystemTags.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedUpdateOperatingSystemTags.treat() == True
        assert self.failedUpdateOperatingSystemTags.processed == True
        assert self.failedUpdateOperatingSystemTags.untreat() == True
        assert self.failedUpdateOperatingSystemTags.processed == False

        assert self.failedUpdateOperatingSystemTags.lock() == True
        assert self.failedUpdateOperatingSystemTags.set_target_from_instance(source) == False
        assert self.failedUpdateOperatingSystemTags.update({"targetId": 1}) == False
        assert self.failedUpdateOperatingSystemTags.unlock() == True
        assert self.failedUpdateOperatingSystemTags.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateOperatingSystemTags
        except FailedUpdateOperatingSystemTags as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemTagsError):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(OperatingSystemError):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(FailedUpdateSystemComponentTags):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(ClassTagsError):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(ClassTagsEvent):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(ClassError):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(Error):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(Event):
            raise self.failedUpdateOperatingSystemTags
        with self.assertRaises(Exception):
            raise self.failedUpdateOperatingSystemTags

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateOperatingSystemTags

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateOperatingSystemTags.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateOperatingSystemTags.__init_from_json__(received.to_json())

        assert received == self.failedUpdateOperatingSystemTags
        assert received.checksum == self.failedUpdateOperatingSystemTags.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = FailedUpdateOperatingSystemTags(readOnly=False)
        assert target.from_bytes(self.failedUpdateOperatingSystemTags.to_bytes()) == True
        assert target == self.failedUpdateOperatingSystemTags

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateOperatingSystemTags.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredFailedUpdateOperatingSystemTags = FailedUpdateOperatingSystemTags(readOnly=False)
            assert alteredFailedUpdateOperatingSystemTags.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateOperatingSystemTags.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateOperatingSystemTags.clone(readOnly=False)
        assert clone != self.failedUpdateOperatingSystemTags

        clone._uuid = self.failedUpdateOperatingSystemTags.uuid
        clone._instantiationDatetime = self.failedUpdateOperatingSystemTags.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateOperatingSystemTags.lastModificationDatetime
        assert clone == self.failedUpdateOperatingSystemTags
        assert self.failedUpdateOperatingSystemTags.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateOperatingSystemTags.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateOperatingSystemTags(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateOperatingSystemTags.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateOperatingSystemTags.to_dict()) == True
        assert target.checksum == self.failedUpdateOperatingSystemTags.checksum

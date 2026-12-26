"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedRemoveOperatingSystemTag import *

class Test_failedRemoveOperatingSystemTag_f(unittest.TestCase):
    """
        functional testing class of the FailedRemoveOperatingSystemTag

            attribute:
                failedRemoveOperatingSystemTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRemoveOperatingSystemTag(self, readOnly: bool = False):
        return FailedRemoveOperatingSystemTag(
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
            eventType="failedRemoveOperatingSystemTag",
            event="failed remove operating system tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveOperatingSystemTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveOperatingSystemTag",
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
            self.failedRemoveOperatingSystemTag = self.build_failedRemoveOperatingSystemTag()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRemoveOperatingSystemTag.set_target_from_instance(source) == True
        assert self.failedRemoveOperatingSystemTag.targetId == 55
        assert self.failedRemoveOperatingSystemTag.targetClassUuid == source.uuid
        assert self.failedRemoveOperatingSystemTag.targetComponentName == source.componentName
        assert self.failedRemoveOperatingSystemTag.targetComponentType == source.componentType
        assert self.failedRemoveOperatingSystemTag.targetSystemId == source.systemId
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRemoveOperatingSystemTag.targetOperatingSystemVersion == source.operatingSystemVersion

        assert self.failedRemoveOperatingSystemTag.treat() == True
        assert self.failedRemoveOperatingSystemTag.processed == True
        assert self.failedRemoveOperatingSystemTag.untreat() == True
        assert self.failedRemoveOperatingSystemTag.processed == False

        assert self.failedRemoveOperatingSystemTag.lock() == True
        assert self.failedRemoveOperatingSystemTag.set_target_from_instance(source) == False
        assert self.failedRemoveOperatingSystemTag.update({"targetId": 1}) == False
        assert self.failedRemoveOperatingSystemTag.unlock() == True
        assert self.failedRemoveOperatingSystemTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRemoveOperatingSystemTag
        except FailedRemoveOperatingSystemTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(OperatingSystemTagsError):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(OperatingSystemError):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(OperatingSystemEvent):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(SystemComponentTagsError):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(SystemComponentError):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(ClassTagsError):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(ClassError):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(ClassEvent):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(Error):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(Event):
            raise self.failedRemoveOperatingSystemTag
        with self.assertRaises(Exception):
            raise self.failedRemoveOperatingSystemTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedRemoveOperatingSystemTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRemoveOperatingSystemTag.__init_from_bytes__(received.to_bytes())
                received = FailedRemoveOperatingSystemTag.__init_from_json__(received.to_json())

        assert received == self.failedRemoveOperatingSystemTag
        assert received.checksum == self.failedRemoveOperatingSystemTag.checksum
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

        target = FailedRemoveOperatingSystemTag(readOnly=False)
        assert target.from_bytes(self.failedRemoveOperatingSystemTag.to_bytes()) == True
        assert target == self.failedRemoveOperatingSystemTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRemoveOperatingSystemTag.to_dict()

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
            alteredFailedRemoveOperatingSystemTag = FailedRemoveOperatingSystemTag(readOnly=False)
            assert alteredFailedRemoveOperatingSystemTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRemoveOperatingSystemTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRemoveOperatingSystemTag.clone(readOnly=False)
        assert clone != self.failedRemoveOperatingSystemTag

        clone._uuid = self.failedRemoveOperatingSystemTag.uuid
        clone._instantiationDatetime = self.failedRemoveOperatingSystemTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedRemoveOperatingSystemTag.lastModificationDatetime
        assert clone == self.failedRemoveOperatingSystemTag
        assert self.failedRemoveOperatingSystemTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRemoveOperatingSystemTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRemoveOperatingSystemTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRemoveOperatingSystemTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRemoveOperatingSystemTag.to_dict()) == True
        assert target.checksum == self.failedRemoveOperatingSystemTag.checksum

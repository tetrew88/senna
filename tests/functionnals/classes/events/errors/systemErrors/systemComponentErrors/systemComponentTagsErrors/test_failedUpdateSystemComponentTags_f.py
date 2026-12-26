"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedUpdateSystemComponentTags import *

class Test_failedUpdateSystemComponentTags_f(unittest.TestCase):
    """
        functional testing class of the FailedUpdateSystemComponentTags

            attribute:
                failedUpdateSystemComponentTags: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUpdateSystemComponentTags(self, readOnly: bool = False):
        return FailedUpdateSystemComponentTags(
            id=1,
            targetTag="office",
            tagAction="added",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemComponentTags",
            event="failed update system component tags",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentTags",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentTags",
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
            self.failedUpdateSystemComponentTags = self.build_failedUpdateSystemComponentTags()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUpdateSystemComponentTags.set_target_from_instance(source) == True
        assert self.failedUpdateSystemComponentTags.targetId == 55
        assert self.failedUpdateSystemComponentTags.targetClassUuid == source.uuid
        assert self.failedUpdateSystemComponentTags.targetComponentName == source.componentName
        assert self.failedUpdateSystemComponentTags.targetComponentType == source.componentType
        assert self.failedUpdateSystemComponentTags.targetSystemId == source.systemId

        assert self.failedUpdateSystemComponentTags.treat() == True
        assert self.failedUpdateSystemComponentTags.processed == True
        assert self.failedUpdateSystemComponentTags.untreat() == True
        assert self.failedUpdateSystemComponentTags.processed == False

        assert self.failedUpdateSystemComponentTags.lock() == True
        assert self.failedUpdateSystemComponentTags.set_target_from_instance(source) == False
        assert self.failedUpdateSystemComponentTags.update({"targetId": 1}) == False
        assert self.failedUpdateSystemComponentTags.unlock() == True
        assert self.failedUpdateSystemComponentTags.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUpdateSystemComponentTags
        except FailedUpdateSystemComponentTags as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTagsError):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(SystemComponentError):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(ClassTagsError):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(ClassTagsEvent):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(ClassError):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(ClassEvent):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(Error):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(Event):
            raise self.failedUpdateSystemComponentTags
        with self.assertRaises(Exception):
            raise self.failedUpdateSystemComponentTags

    def test_scenario_serialization_pipeline(self):
        received = self.failedUpdateSystemComponentTags

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUpdateSystemComponentTags.__init_from_bytes__(received.to_bytes())
                received = FailedUpdateSystemComponentTags.__init_from_json__(received.to_json())

        assert received == self.failedUpdateSystemComponentTags
        assert received.checksum == self.failedUpdateSystemComponentTags.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedUpdateSystemComponentTags(readOnly=False)
        assert target.from_bytes(self.failedUpdateSystemComponentTags.to_bytes()) == True
        assert target == self.failedUpdateSystemComponentTags

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUpdateSystemComponentTags.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredFailedUpdateSystemComponentTags = FailedUpdateSystemComponentTags(readOnly=False)
            assert alteredFailedUpdateSystemComponentTags.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUpdateSystemComponentTags.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUpdateSystemComponentTags.clone(readOnly=False)
        assert clone != self.failedUpdateSystemComponentTags

        clone._uuid = self.failedUpdateSystemComponentTags.uuid
        clone._instantiationDatetime = self.failedUpdateSystemComponentTags.instantiationDatetime
        clone._lastModificationDatetime = self.failedUpdateSystemComponentTags.lastModificationDatetime
        assert clone == self.failedUpdateSystemComponentTags
        assert self.failedUpdateSystemComponentTags.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUpdateSystemComponentTags.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUpdateSystemComponentTags(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUpdateSystemComponentTags.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUpdateSystemComponentTags.to_dict()) == True
        assert target.checksum == self.failedUpdateSystemComponentTags.checksum

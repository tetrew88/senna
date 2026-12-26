"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedAddSystemComponentTag import *

class Test_failedAddSystemComponentTag_f(unittest.TestCase):
    """
        functional testing class of the FailedAddSystemComponentTag

            attribute:
                failedAddSystemComponentTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedAddSystemComponentTag(self, readOnly: bool = False):
        return FailedAddSystemComponentTag(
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
            eventType="failedAddSystemComponentTag",
            event="failed add system component tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemComponentTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemComponentTag",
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
            self.failedAddSystemComponentTag = self.build_failedAddSystemComponentTag()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedAddSystemComponentTag.set_target_from_instance(source) == True
        assert self.failedAddSystemComponentTag.targetId == 55
        assert self.failedAddSystemComponentTag.targetClassUuid == source.uuid
        assert self.failedAddSystemComponentTag.targetComponentName == source.componentName
        assert self.failedAddSystemComponentTag.targetComponentType == source.componentType
        assert self.failedAddSystemComponentTag.targetSystemId == source.systemId

        assert self.failedAddSystemComponentTag.treat() == True
        assert self.failedAddSystemComponentTag.processed == True
        assert self.failedAddSystemComponentTag.untreat() == True
        assert self.failedAddSystemComponentTag.processed == False

        assert self.failedAddSystemComponentTag.lock() == True
        assert self.failedAddSystemComponentTag.set_target_from_instance(source) == False
        assert self.failedAddSystemComponentTag.update({"targetId": 1}) == False
        assert self.failedAddSystemComponentTag.unlock() == True
        assert self.failedAddSystemComponentTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedAddSystemComponentTag
        except FailedAddSystemComponentTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTagsError):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(SystemComponentError):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(ClassTagsError):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(ClassError):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(ClassEvent):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(Error):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(Event):
            raise self.failedAddSystemComponentTag
        with self.assertRaises(Exception):
            raise self.failedAddSystemComponentTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedAddSystemComponentTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedAddSystemComponentTag.__init_from_bytes__(received.to_bytes())
                received = FailedAddSystemComponentTag.__init_from_json__(received.to_json())

        assert received == self.failedAddSystemComponentTag
        assert received.checksum == self.failedAddSystemComponentTag.checksum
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

        target = FailedAddSystemComponentTag(readOnly=False)
        assert target.from_bytes(self.failedAddSystemComponentTag.to_bytes()) == True
        assert target == self.failedAddSystemComponentTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedAddSystemComponentTag.to_dict()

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
            alteredFailedAddSystemComponentTag = FailedAddSystemComponentTag(readOnly=False)
            assert alteredFailedAddSystemComponentTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedAddSystemComponentTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedAddSystemComponentTag.clone(readOnly=False)
        assert clone != self.failedAddSystemComponentTag

        clone._uuid = self.failedAddSystemComponentTag.uuid
        clone._instantiationDatetime = self.failedAddSystemComponentTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedAddSystemComponentTag.lastModificationDatetime
        assert clone == self.failedAddSystemComponentTag
        assert self.failedAddSystemComponentTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedAddSystemComponentTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedAddSystemComponentTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedAddSystemComponentTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedAddSystemComponentTag.to_dict()) == True
        assert target.checksum == self.failedAddSystemComponentTag.checksum

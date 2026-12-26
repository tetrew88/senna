"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedRemoveSystemComponentTag import *

class Test_failedRemoveSystemComponentTag_f(unittest.TestCase):
    """
        functional testing class of the FailedRemoveSystemComponentTag

            attribute:
                failedRemoveSystemComponentTag: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedRemoveSystemComponentTag(self, readOnly: bool = False):
        return FailedRemoveSystemComponentTag(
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
            eventType="failedRemoveSystemComponentTag",
            event="failed remove system component tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveSystemComponentTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveSystemComponentTag",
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
            self.failedRemoveSystemComponentTag = self.build_failedRemoveSystemComponentTag()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedRemoveSystemComponentTag.set_target_from_instance(source) == True
        assert self.failedRemoveSystemComponentTag.targetId == 55
        assert self.failedRemoveSystemComponentTag.targetClassUuid == source.uuid
        assert self.failedRemoveSystemComponentTag.targetComponentName == source.componentName
        assert self.failedRemoveSystemComponentTag.targetComponentType == source.componentType
        assert self.failedRemoveSystemComponentTag.targetSystemId == source.systemId

        assert self.failedRemoveSystemComponentTag.treat() == True
        assert self.failedRemoveSystemComponentTag.processed == True
        assert self.failedRemoveSystemComponentTag.untreat() == True
        assert self.failedRemoveSystemComponentTag.processed == False

        assert self.failedRemoveSystemComponentTag.lock() == True
        assert self.failedRemoveSystemComponentTag.set_target_from_instance(source) == False
        assert self.failedRemoveSystemComponentTag.update({"targetId": 1}) == False
        assert self.failedRemoveSystemComponentTag.unlock() == True
        assert self.failedRemoveSystemComponentTag.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedRemoveSystemComponentTag
        except FailedRemoveSystemComponentTag as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentTagsError):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(SystemComponentError):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(SystemComponentEvent):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(ClassTagsError):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(ClassTagsEvent):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(ClassError):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(ClassEvent):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(Error):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(Event):
            raise self.failedRemoveSystemComponentTag
        with self.assertRaises(Exception):
            raise self.failedRemoveSystemComponentTag

    def test_scenario_serialization_pipeline(self):
        received = self.failedRemoveSystemComponentTag

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedRemoveSystemComponentTag.__init_from_bytes__(received.to_bytes())
                received = FailedRemoveSystemComponentTag.__init_from_json__(received.to_json())

        assert received == self.failedRemoveSystemComponentTag
        assert received.checksum == self.failedRemoveSystemComponentTag.checksum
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

        target = FailedRemoveSystemComponentTag(readOnly=False)
        assert target.from_bytes(self.failedRemoveSystemComponentTag.to_bytes()) == True
        assert target == self.failedRemoveSystemComponentTag

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedRemoveSystemComponentTag.to_dict()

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
            alteredFailedRemoveSystemComponentTag = FailedRemoveSystemComponentTag(readOnly=False)
            assert alteredFailedRemoveSystemComponentTag.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedRemoveSystemComponentTag.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedRemoveSystemComponentTag.clone(readOnly=False)
        assert clone != self.failedRemoveSystemComponentTag

        clone._uuid = self.failedRemoveSystemComponentTag.uuid
        clone._instantiationDatetime = self.failedRemoveSystemComponentTag.instantiationDatetime
        clone._lastModificationDatetime = self.failedRemoveSystemComponentTag.lastModificationDatetime
        assert clone == self.failedRemoveSystemComponentTag
        assert self.failedRemoveSystemComponentTag.diff(clone) == {}

        clone.targetId = 88
        assert self.failedRemoveSystemComponentTag.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedRemoveSystemComponentTag(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedRemoveSystemComponentTag.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedRemoveSystemComponentTag.to_dict()) == True
        assert target.checksum == self.failedRemoveSystemComponentTag.checksum

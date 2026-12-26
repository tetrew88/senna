"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.systemComponentTagsError import *

class Test_systemComponentTagsError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentTagsError

            attribute:
                systemComponentTagsError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentTagsError(self, readOnly: bool = False):
        return SystemComponentTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTagsError",
            event="system component tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTagsError",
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
            self.systemComponentTagsError = self.build_systemComponentTagsError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentTagsError.set_target_from_instance(source) == True
        assert self.systemComponentTagsError.targetId == 55
        assert self.systemComponentTagsError.targetClassUuid == source.uuid
        assert self.systemComponentTagsError.targetComponentName == source.componentName
        assert self.systemComponentTagsError.targetComponentType == source.componentType
        assert self.systemComponentTagsError.targetSystemId == source.systemId

        assert self.systemComponentTagsError.treat() == True
        assert self.systemComponentTagsError.processed == True
        assert self.systemComponentTagsError.untreat() == True
        assert self.systemComponentTagsError.processed == False

        assert self.systemComponentTagsError.lock() == True
        assert self.systemComponentTagsError.set_target_from_instance(source) == False
        assert self.systemComponentTagsError.update({"targetId": 1}) == False
        assert self.systemComponentTagsError.unlock() == True
        assert self.systemComponentTagsError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentTagsError
        except SystemComponentTagsError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentTagsError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentTagsError
        with self.assertRaises(ClassTagsError):
            raise self.systemComponentTagsError
        with self.assertRaises(ClassTagsEvent):
            raise self.systemComponentTagsError
        with self.assertRaises(ClassError):
            raise self.systemComponentTagsError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentTagsError
        with self.assertRaises(Error):
            raise self.systemComponentTagsError
        with self.assertRaises(Event):
            raise self.systemComponentTagsError
        with self.assertRaises(Exception):
            raise self.systemComponentTagsError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentTagsError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentTagsError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentTagsError.__init_from_json__(received.to_json())

        assert received == self.systemComponentTagsError
        assert received.checksum == self.systemComponentTagsError.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentTagsError(readOnly=False)
        assert target.from_bytes(self.systemComponentTagsError.to_bytes()) == True
        assert target == self.systemComponentTagsError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentTagsError.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentTagsError = SystemComponentTagsError(readOnly=False)
            assert alteredSystemComponentTagsError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentTagsError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentTagsError.clone(readOnly=False)
        assert clone != self.systemComponentTagsError

        clone._uuid = self.systemComponentTagsError.uuid
        clone._instantiationDatetime = self.systemComponentTagsError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentTagsError.lastModificationDatetime
        assert clone == self.systemComponentTagsError
        assert self.systemComponentTagsError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentTagsError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentTagsError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentTagsError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentTagsError.to_dict()) == True
        assert target.checksum == self.systemComponentTagsError.checksum

"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemTagsErrors.systemTagsError import *

class Test_systemTagsError_f(unittest.TestCase):
    """
        functional testing class of the SystemTagsError

            attribute:
                systemTagsError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemTagsError(self, readOnly: bool = False):
        return SystemTagsError(
            id=1,
            tagAction="added",
            targetTag="office",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemTagsError",
            event="system tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemTagsError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemTagsError",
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
            self.systemTagsError = self.build_systemTagsError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemTagsError.set_target_from_instance(source) == True
        assert self.systemTagsError.targetId == 55
        assert self.systemTagsError.targetClassUuid == source.uuid
        assert self.systemTagsError.targetSystemName == source.systemName
        assert self.systemTagsError.targetSystemMachine == source.systemMachine
        assert self.systemTagsError.targetSystemComponentCount == 1

        assert self.systemTagsError.treat() == True
        assert self.systemTagsError.processed == True
        assert self.systemTagsError.untreat() == True
        assert self.systemTagsError.processed == False

        assert self.systemTagsError.lock() == True
        assert self.systemTagsError.set_target_from_instance(source) == False
        assert self.systemTagsError.update({"targetId": 1}) == False
        assert self.systemTagsError.unlock() == True
        assert self.systemTagsError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemTagsError
        except SystemTagsError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemError):
            raise self.systemTagsError
        with self.assertRaises(SystemEvent):
            raise self.systemTagsError
        with self.assertRaises(ClassTagsError):
            raise self.systemTagsError
        with self.assertRaises(ClassTagsEvent):
            raise self.systemTagsError
        with self.assertRaises(ClassError):
            raise self.systemTagsError
        with self.assertRaises(ClassEvent):
            raise self.systemTagsError
        with self.assertRaises(Error):
            raise self.systemTagsError
        with self.assertRaises(Event):
            raise self.systemTagsError
        with self.assertRaises(Exception):
            raise self.systemTagsError

    def test_scenario_serialization_pipeline(self):
        received = self.systemTagsError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemTagsError.__init_from_bytes__(received.to_bytes())
                received = SystemTagsError.__init_from_json__(received.to_json())

        assert received == self.systemTagsError
        assert received.checksum == self.systemTagsError.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
        assert received.targetSystemName == "office-computer"
        assert received.targetSystemMachine == "AMD64"
        assert received.targetSystemComponentCount == 4
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemTagsError(readOnly=False)
        assert target.from_bytes(self.systemTagsError.to_bytes()) == True
        assert target == self.systemTagsError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemTagsError.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemTagsError = SystemTagsError(readOnly=False)
            assert alteredSystemTagsError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemTagsError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemTagsError.clone(readOnly=False)
        assert clone != self.systemTagsError

        clone._uuid = self.systemTagsError.uuid
        clone._instantiationDatetime = self.systemTagsError.instantiationDatetime
        clone._lastModificationDatetime = self.systemTagsError.lastModificationDatetime
        assert clone == self.systemTagsError
        assert self.systemTagsError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemTagsError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemTagsError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemTagsError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemTagsError.to_dict()) == True
        assert target.checksum == self.systemTagsError.checksum

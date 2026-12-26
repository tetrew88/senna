"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentActiveError import *

class Test_systemComponentActiveError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentActiveError

            attribute:
                systemComponentActiveError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentActiveError(self, readOnly: bool = False):
        return SystemComponentActiveError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentActiveError",
            event="system component active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentActiveError",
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
            self.systemComponentActiveError = self.build_systemComponentActiveError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentActiveError.set_target_from_instance(source) == True
        assert self.systemComponentActiveError.targetId == 55
        assert self.systemComponentActiveError.targetClassUuid == source.uuid
        assert self.systemComponentActiveError.targetComponentName == source.componentName
        assert self.systemComponentActiveError.targetComponentType == source.componentType
        assert self.systemComponentActiveError.targetSystemId == source.systemId

        assert self.systemComponentActiveError.treat() == True
        assert self.systemComponentActiveError.processed == True
        assert self.systemComponentActiveError.untreat() == True
        assert self.systemComponentActiveError.processed == False

        assert self.systemComponentActiveError.lock() == True
        assert self.systemComponentActiveError.set_target_from_instance(source) == False
        assert self.systemComponentActiveError.update({"targetId": 1}) == False
        assert self.systemComponentActiveError.unlock() == True
        assert self.systemComponentActiveError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentActiveError
        except SystemComponentActiveError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.systemComponentActiveError
        with self.assertRaises(SystemComponentError):
            raise self.systemComponentActiveError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentActiveError
        with self.assertRaises(ClassStateError):
            raise self.systemComponentActiveError
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentActiveError
        with self.assertRaises(ClassError):
            raise self.systemComponentActiveError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentActiveError
        with self.assertRaises(Error):
            raise self.systemComponentActiveError
        with self.assertRaises(Event):
            raise self.systemComponentActiveError
        with self.assertRaises(Exception):
            raise self.systemComponentActiveError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentActiveError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentActiveError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentActiveError.__init_from_json__(received.to_json())

        assert received == self.systemComponentActiveError
        assert received.checksum == self.systemComponentActiveError.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentActiveError(readOnly=False)
        assert target.from_bytes(self.systemComponentActiveError.to_bytes()) == True
        assert target == self.systemComponentActiveError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentActiveError.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentActiveError = SystemComponentActiveError(readOnly=False)
            assert alteredSystemComponentActiveError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentActiveError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentActiveError.clone(readOnly=False)
        assert clone != self.systemComponentActiveError

        clone._uuid = self.systemComponentActiveError.uuid
        clone._instantiationDatetime = self.systemComponentActiveError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentActiveError.lastModificationDatetime
        assert clone == self.systemComponentActiveError
        assert self.systemComponentActiveError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentActiveError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentActiveError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentActiveError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentActiveError.to_dict()) == True
        assert target.checksum == self.systemComponentActiveError.checksum

"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentReadOnlyError import *

class Test_systemComponentReadOnlyError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentReadOnlyError

            attribute:
                systemComponentReadOnlyError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentReadOnlyError(self, readOnly: bool = False):
        return SystemComponentReadOnlyError(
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
            eventType="systemComponentReadOnlyError",
            event="system component read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentReadOnlyError",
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
            self.systemComponentReadOnlyError = self.build_systemComponentReadOnlyError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentReadOnlyError.set_target_from_instance(source) == True
        assert self.systemComponentReadOnlyError.targetId == 55
        assert self.systemComponentReadOnlyError.targetClassUuid == source.uuid
        assert self.systemComponentReadOnlyError.targetComponentName == source.componentName
        assert self.systemComponentReadOnlyError.targetComponentType == source.componentType
        assert self.systemComponentReadOnlyError.targetSystemId == source.systemId

        assert self.systemComponentReadOnlyError.treat() == True
        assert self.systemComponentReadOnlyError.processed == True
        assert self.systemComponentReadOnlyError.untreat() == True
        assert self.systemComponentReadOnlyError.processed == False

        assert self.systemComponentReadOnlyError.lock() == True
        assert self.systemComponentReadOnlyError.set_target_from_instance(source) == False
        assert self.systemComponentReadOnlyError.update({"targetId": 1}) == False
        assert self.systemComponentReadOnlyError.unlock() == True
        assert self.systemComponentReadOnlyError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentReadOnlyError
        except SystemComponentReadOnlyError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateError):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(ClassStateError):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(ClassError):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(Error):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(Event):
            raise self.systemComponentReadOnlyError
        with self.assertRaises(Exception):
            raise self.systemComponentReadOnlyError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentReadOnlyError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentReadOnlyError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentReadOnlyError.__init_from_json__(received.to_json())

        assert received == self.systemComponentReadOnlyError
        assert received.checksum == self.systemComponentReadOnlyError.checksum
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

        target = SystemComponentReadOnlyError(readOnly=False)
        assert target.from_bytes(self.systemComponentReadOnlyError.to_bytes()) == True
        assert target == self.systemComponentReadOnlyError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentReadOnlyError.to_dict()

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
            alteredSystemComponentReadOnlyError = SystemComponentReadOnlyError(readOnly=False)
            assert alteredSystemComponentReadOnlyError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentReadOnlyError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentReadOnlyError.clone(readOnly=False)
        assert clone != self.systemComponentReadOnlyError

        clone._uuid = self.systemComponentReadOnlyError.uuid
        clone._instantiationDatetime = self.systemComponentReadOnlyError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentReadOnlyError.lastModificationDatetime
        assert clone == self.systemComponentReadOnlyError
        assert self.systemComponentReadOnlyError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentReadOnlyError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentReadOnlyError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentReadOnlyError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentReadOnlyError.to_dict()) == True
        assert target.checksum == self.systemComponentReadOnlyError.checksum

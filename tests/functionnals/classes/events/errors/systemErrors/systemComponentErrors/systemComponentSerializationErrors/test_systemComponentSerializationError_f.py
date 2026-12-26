"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.systemComponentSerializationError import *

class Test_systemComponentSerializationError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentSerializationError

            attribute:
                systemComponentSerializationError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentSerializationError(self, readOnly: bool = False):
        return SystemComponentSerializationError(
            id=1,
            serializationFormat="json",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentSerializationError",
            event="system component serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentSerializationError",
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
            self.systemComponentSerializationError = self.build_systemComponentSerializationError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentSerializationError.set_target_from_instance(source) == True
        assert self.systemComponentSerializationError.targetId == 55
        assert self.systemComponentSerializationError.targetClassUuid == source.uuid
        assert self.systemComponentSerializationError.targetComponentName == source.componentName
        assert self.systemComponentSerializationError.targetComponentType == source.componentType
        assert self.systemComponentSerializationError.targetSystemId == source.systemId

        assert self.systemComponentSerializationError.treat() == True
        assert self.systemComponentSerializationError.processed == True
        assert self.systemComponentSerializationError.untreat() == True
        assert self.systemComponentSerializationError.processed == False

        assert self.systemComponentSerializationError.lock() == True
        assert self.systemComponentSerializationError.set_target_from_instance(source) == False
        assert self.systemComponentSerializationError.update({"targetId": 1}) == False
        assert self.systemComponentSerializationError.unlock() == True
        assert self.systemComponentSerializationError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentSerializationError
        except SystemComponentSerializationError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentError):
            raise self.systemComponentSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentSerializationError
        with self.assertRaises(ClassSerializationError):
            raise self.systemComponentSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise self.systemComponentSerializationError
        with self.assertRaises(ClassError):
            raise self.systemComponentSerializationError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentSerializationError
        with self.assertRaises(Error):
            raise self.systemComponentSerializationError
        with self.assertRaises(Event):
            raise self.systemComponentSerializationError
        with self.assertRaises(Exception):
            raise self.systemComponentSerializationError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentSerializationError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentSerializationError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentSerializationError.__init_from_json__(received.to_json())

        assert received == self.systemComponentSerializationError
        assert received.checksum == self.systemComponentSerializationError.checksum
        assert received.serializationFormat == "json"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentSerializationError(readOnly=False)
        assert target.from_bytes(self.systemComponentSerializationError.to_bytes()) == True
        assert target == self.systemComponentSerializationError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentSerializationError.to_dict()

        for key, alteredValue in [
            ("serializationFormat", "bytes"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentSerializationError = SystemComponentSerializationError(readOnly=False)
            assert alteredSystemComponentSerializationError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentSerializationError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentSerializationError.clone(readOnly=False)
        assert clone != self.systemComponentSerializationError

        clone._uuid = self.systemComponentSerializationError.uuid
        clone._instantiationDatetime = self.systemComponentSerializationError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentSerializationError.lastModificationDatetime
        assert clone == self.systemComponentSerializationError
        assert self.systemComponentSerializationError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentSerializationError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentSerializationError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentSerializationError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentSerializationError.to_dict()) == True
        assert target.checksum == self.systemComponentSerializationError.checksum

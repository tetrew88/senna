"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedDeserializeSystemComponent import *

class Test_failedDeserializeSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSystemComponent

            attribute:
                failedDeserializeSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedDeserializeSystemComponent(self, readOnly: bool = False):
        return FailedDeserializeSystemComponent(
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
            eventType="failedDeserializeSystemComponent",
            event="failed deserialize system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeSystemComponent",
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
            self.failedDeserializeSystemComponent = self.build_failedDeserializeSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedDeserializeSystemComponent.set_target_from_instance(source) == True
        assert self.failedDeserializeSystemComponent.targetId == 55
        assert self.failedDeserializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedDeserializeSystemComponent.targetComponentName == source.componentName
        assert self.failedDeserializeSystemComponent.targetComponentType == source.componentType
        assert self.failedDeserializeSystemComponent.targetSystemId == source.systemId

        assert self.failedDeserializeSystemComponent.treat() == True
        assert self.failedDeserializeSystemComponent.processed == True
        assert self.failedDeserializeSystemComponent.untreat() == True
        assert self.failedDeserializeSystemComponent.processed == False

        assert self.failedDeserializeSystemComponent.lock() == True
        assert self.failedDeserializeSystemComponent.set_target_from_instance(source) == False
        assert self.failedDeserializeSystemComponent.update({"targetId": 1}) == False
        assert self.failedDeserializeSystemComponent.unlock() == True
        assert self.failedDeserializeSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedDeserializeSystemComponent
        except FailedDeserializeSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(ClassSerializationError):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(Error):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(Event):
            raise self.failedDeserializeSystemComponent
        with self.assertRaises(Exception):
            raise self.failedDeserializeSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedDeserializeSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedDeserializeSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedDeserializeSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedDeserializeSystemComponent
        assert received.checksum == self.failedDeserializeSystemComponent.checksum
        assert received.serializationFormat == "json"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedDeserializeSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedDeserializeSystemComponent.to_bytes()) == True
        assert target == self.failedDeserializeSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedDeserializeSystemComponent.to_dict()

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
            alteredFailedDeserializeSystemComponent = FailedDeserializeSystemComponent(readOnly=False)
            assert alteredFailedDeserializeSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedDeserializeSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedDeserializeSystemComponent.clone(readOnly=False)
        assert clone != self.failedDeserializeSystemComponent

        clone._uuid = self.failedDeserializeSystemComponent.uuid
        clone._instantiationDatetime = self.failedDeserializeSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedDeserializeSystemComponent.lastModificationDatetime
        assert clone == self.failedDeserializeSystemComponent
        assert self.failedDeserializeSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedDeserializeSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedDeserializeSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedDeserializeSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedDeserializeSystemComponent.to_dict()) == True
        assert target.checksum == self.failedDeserializeSystemComponent.checksum

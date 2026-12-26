"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentSerializationErrors.failedSerializeSystemComponent import *

class Test_failedSerializeSystemComponent_f(unittest.TestCase):
    """
        functional testing class of the FailedSerializeSystemComponent

            attribute:
                failedSerializeSystemComponent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSerializeSystemComponent(self, readOnly: bool = False):
        return FailedSerializeSystemComponent(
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
            eventType="failedSerializeSystemComponent",
            event="failed serialize system component",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeSystemComponent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeSystemComponent",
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
            self.failedSerializeSystemComponent = self.build_failedSerializeSystemComponent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSerializeSystemComponent.set_target_from_instance(source) == True
        assert self.failedSerializeSystemComponent.targetId == 55
        assert self.failedSerializeSystemComponent.targetClassUuid == source.uuid
        assert self.failedSerializeSystemComponent.targetComponentName == source.componentName
        assert self.failedSerializeSystemComponent.targetComponentType == source.componentType
        assert self.failedSerializeSystemComponent.targetSystemId == source.systemId

        assert self.failedSerializeSystemComponent.treat() == True
        assert self.failedSerializeSystemComponent.processed == True
        assert self.failedSerializeSystemComponent.untreat() == True
        assert self.failedSerializeSystemComponent.processed == False

        assert self.failedSerializeSystemComponent.lock() == True
        assert self.failedSerializeSystemComponent.set_target_from_instance(source) == False
        assert self.failedSerializeSystemComponent.update({"targetId": 1}) == False
        assert self.failedSerializeSystemComponent.unlock() == True
        assert self.failedSerializeSystemComponent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSerializeSystemComponent
        except FailedSerializeSystemComponent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentSerializationError):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(SystemComponentError):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(ClassSerializationError):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(ClassSerializationEvent):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(ClassError):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(ClassEvent):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(Error):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(Event):
            raise self.failedSerializeSystemComponent
        with self.assertRaises(Exception):
            raise self.failedSerializeSystemComponent

    def test_scenario_serialization_pipeline(self):
        received = self.failedSerializeSystemComponent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSerializeSystemComponent.__init_from_bytes__(received.to_bytes())
                received = FailedSerializeSystemComponent.__init_from_json__(received.to_json())

        assert received == self.failedSerializeSystemComponent
        assert received.checksum == self.failedSerializeSystemComponent.checksum
        assert received.serializationFormat == "json"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = FailedSerializeSystemComponent(readOnly=False)
        assert target.from_bytes(self.failedSerializeSystemComponent.to_bytes()) == True
        assert target == self.failedSerializeSystemComponent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSerializeSystemComponent.to_dict()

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
            alteredFailedSerializeSystemComponent = FailedSerializeSystemComponent(readOnly=False)
            assert alteredFailedSerializeSystemComponent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSerializeSystemComponent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSerializeSystemComponent.clone(readOnly=False)
        assert clone != self.failedSerializeSystemComponent

        clone._uuid = self.failedSerializeSystemComponent.uuid
        clone._instantiationDatetime = self.failedSerializeSystemComponent.instantiationDatetime
        clone._lastModificationDatetime = self.failedSerializeSystemComponent.lastModificationDatetime
        assert clone == self.failedSerializeSystemComponent
        assert self.failedSerializeSystemComponent.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSerializeSystemComponent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSerializeSystemComponent(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSerializeSystemComponent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSerializeSystemComponent.to_dict()) == True
        assert target.checksum == self.failedSerializeSystemComponent.checksum

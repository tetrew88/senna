"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorMetadataEvent import *

class Test_processorMetadataEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorMetadataEvent

            attribute:
                processorMetadataEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorMetadataEvent(self, readOnly: bool = False):
        return ProcessorMetadataEvent(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorMetadataEvent",
            event="processor metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorMetadataEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorMetadataEvent",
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
            self.processorMetadataEvent = self.build_processorMetadataEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorMetadataEvent.set_target_from_instance(source) == True
        assert self.processorMetadataEvent.targetId == 55
        assert self.processorMetadataEvent.targetClassUuid == source.uuid
        assert self.processorMetadataEvent.targetComponentName == source.componentName
        assert self.processorMetadataEvent.targetComponentType == source.componentType
        assert self.processorMetadataEvent.targetSystemId == source.systemId
        assert self.processorMetadataEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorMetadataEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorMetadataEvent.treat() == True
        assert self.processorMetadataEvent.processed == True
        assert self.processorMetadataEvent.untreat() == True
        assert self.processorMetadataEvent.processed == False

        assert self.processorMetadataEvent.lock() == True
        assert self.processorMetadataEvent.set_target_from_instance(source) == False
        assert self.processorMetadataEvent.update({"targetId": 1}) == False
        assert self.processorMetadataEvent.unlock() == True
        assert self.processorMetadataEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorMetadataEvent
        except ProcessorMetadataEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorMetadataEvent
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.processorMetadataEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorMetadataEvent
        with self.assertRaises(ClassMetadataEvent):
            raise self.processorMetadataEvent
        with self.assertRaises(ClassEvent):
            raise self.processorMetadataEvent
        with self.assertRaises(Event):
            raise self.processorMetadataEvent
        with self.assertRaises(Exception):
            raise self.processorMetadataEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorMetadataEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorMetadataEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorMetadataEvent.__init_from_json__(received.to_json())

        assert received == self.processorMetadataEvent
        assert received.checksum == self.processorMetadataEvent.checksum
        assert received.metadataField == "description"
        assert received.modifiedKeys == ["description"]
        assert received.targetProcessorCurrentFrequency == 3600.0
        assert received.targetProcessorUsagePercentage == 12.5
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = ProcessorMetadataEvent(readOnly=False)
        assert target.from_bytes(self.processorMetadataEvent.to_bytes()) == True
        assert target == self.processorMetadataEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorMetadataEvent.to_dict()

        for key, alteredValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
            ("targetProcessorCurrentFrequency", 4200.5),
            ("targetProcessorUsagePercentage", 95.5),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredProcessorMetadataEvent = ProcessorMetadataEvent(readOnly=False)
            assert alteredProcessorMetadataEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorMetadataEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorMetadataEvent.clone(readOnly=False)
        assert clone != self.processorMetadataEvent

        clone._uuid = self.processorMetadataEvent.uuid
        clone._instantiationDatetime = self.processorMetadataEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorMetadataEvent.lastModificationDatetime
        assert clone == self.processorMetadataEvent
        assert self.processorMetadataEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorMetadataEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorMetadataEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorMetadataEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorMetadataEvent.to_dict()) == True
        assert target.checksum == self.processorMetadataEvent.checksum

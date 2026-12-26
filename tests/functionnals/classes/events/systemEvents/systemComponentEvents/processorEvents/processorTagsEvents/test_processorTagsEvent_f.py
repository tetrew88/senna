"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsEvent import *

class Test_processorTagsEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTagsEvent

            attribute:
                processorTagsEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTagsEvent(self, readOnly: bool = False):
        return ProcessorTagsEvent(
            id=1,
            tagAction="added",
            targetTag="office",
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
            eventType="processorTagsEvent",
            event="processor tags event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagsEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagsEvent",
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
            self.processorTagsEvent = self.build_processorTagsEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTagsEvent.set_target_from_instance(source) == True
        assert self.processorTagsEvent.targetId == 55
        assert self.processorTagsEvent.targetClassUuid == source.uuid
        assert self.processorTagsEvent.targetComponentName == source.componentName
        assert self.processorTagsEvent.targetComponentType == source.componentType
        assert self.processorTagsEvent.targetSystemId == source.systemId
        assert self.processorTagsEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTagsEvent.treat() == True
        assert self.processorTagsEvent.processed == True
        assert self.processorTagsEvent.untreat() == True
        assert self.processorTagsEvent.processed == False

        assert self.processorTagsEvent.lock() == True
        assert self.processorTagsEvent.set_target_from_instance(source) == False
        assert self.processorTagsEvent.update({"targetId": 1}) == False
        assert self.processorTagsEvent.unlock() == True
        assert self.processorTagsEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTagsEvent
        except ProcessorTagsEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorTagsEvent
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.processorTagsEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTagsEvent
        with self.assertRaises(ClassTagsEvent):
            raise self.processorTagsEvent
        with self.assertRaises(ClassEvent):
            raise self.processorTagsEvent
        with self.assertRaises(Event):
            raise self.processorTagsEvent
        with self.assertRaises(Exception):
            raise self.processorTagsEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorTagsEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTagsEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorTagsEvent.__init_from_json__(received.to_json())

        assert received == self.processorTagsEvent
        assert received.checksum == self.processorTagsEvent.checksum
        assert received.tagAction == "added"
        assert received.targetTag == "office"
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

        target = ProcessorTagsEvent(readOnly=False)
        assert target.from_bytes(self.processorTagsEvent.to_bytes()) == True
        assert target == self.processorTagsEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTagsEvent.to_dict()

        for key, alteredValue in [
            ("tagAction", "removed"),
            ("targetTag", "home"),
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
            alteredProcessorTagsEvent = ProcessorTagsEvent(readOnly=False)
            assert alteredProcessorTagsEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTagsEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTagsEvent.clone(readOnly=False)
        assert clone != self.processorTagsEvent

        clone._uuid = self.processorTagsEvent.uuid
        clone._instantiationDatetime = self.processorTagsEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorTagsEvent.lastModificationDatetime
        assert clone == self.processorTagsEvent
        assert self.processorTagsEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTagsEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTagsEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTagsEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTagsEvent.to_dict()) == True
        assert target.checksum == self.processorTagsEvent.checksum

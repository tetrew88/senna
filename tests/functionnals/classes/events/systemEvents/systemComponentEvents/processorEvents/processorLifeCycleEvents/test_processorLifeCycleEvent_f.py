"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorLifeCycleEvent import *

class Test_processorLifeCycleEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorLifeCycleEvent

            attribute:
                processorLifeCycleEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorLifeCycleEvent(self, readOnly: bool = False):
        return ProcessorLifeCycleEvent(
            id=1,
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
            eventType="processorLifeCycleEvent",
            event="processor life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLifeCycleEvent",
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
            self.processorLifeCycleEvent = self.build_processorLifeCycleEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorLifeCycleEvent.set_target_from_instance(source) == True
        assert self.processorLifeCycleEvent.targetId == 55
        assert self.processorLifeCycleEvent.targetClassUuid == source.uuid
        assert self.processorLifeCycleEvent.targetComponentName == source.componentName
        assert self.processorLifeCycleEvent.targetComponentType == source.componentType
        assert self.processorLifeCycleEvent.targetSystemId == source.systemId
        assert self.processorLifeCycleEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLifeCycleEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorLifeCycleEvent.treat() == True
        assert self.processorLifeCycleEvent.processed == True
        assert self.processorLifeCycleEvent.untreat() == True
        assert self.processorLifeCycleEvent.processed == False

        assert self.processorLifeCycleEvent.lock() == True
        assert self.processorLifeCycleEvent.set_target_from_instance(source) == False
        assert self.processorLifeCycleEvent.update({"targetId": 1}) == False
        assert self.processorLifeCycleEvent.unlock() == True
        assert self.processorLifeCycleEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorLifeCycleEvent
        except ProcessorLifeCycleEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.processorLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.processorLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise self.processorLifeCycleEvent
        with self.assertRaises(Event):
            raise self.processorLifeCycleEvent
        with self.assertRaises(Exception):
            raise self.processorLifeCycleEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorLifeCycleEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorLifeCycleEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorLifeCycleEvent.__init_from_json__(received.to_json())

        assert received == self.processorLifeCycleEvent
        assert received.checksum == self.processorLifeCycleEvent.checksum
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

        target = ProcessorLifeCycleEvent(readOnly=False)
        assert target.from_bytes(self.processorLifeCycleEvent.to_bytes()) == True
        assert target == self.processorLifeCycleEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorLifeCycleEvent.to_dict()

        for key, alteredValue in [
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
            alteredProcessorLifeCycleEvent = ProcessorLifeCycleEvent(readOnly=False)
            assert alteredProcessorLifeCycleEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorLifeCycleEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorLifeCycleEvent.clone(readOnly=False)
        assert clone != self.processorLifeCycleEvent

        clone._uuid = self.processorLifeCycleEvent.uuid
        clone._instantiationDatetime = self.processorLifeCycleEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorLifeCycleEvent.lastModificationDatetime
        assert clone == self.processorLifeCycleEvent
        assert self.processorLifeCycleEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorLifeCycleEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorLifeCycleEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorLifeCycleEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorLifeCycleEvent.to_dict()) == True
        assert target.checksum == self.processorLifeCycleEvent.checksum

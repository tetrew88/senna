"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateEvent import *

class Test_processorStateEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorStateEvent

            attribute:
                processorStateEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorStateEvent(self, readOnly: bool = False):
        return ProcessorStateEvent(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="processorStateEvent",
            event="processor state event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStateEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStateEvent",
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
            self.processorStateEvent = self.build_processorStateEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorStateEvent.set_target_from_instance(source) == True
        assert self.processorStateEvent.targetId == 55
        assert self.processorStateEvent.targetClassUuid == source.uuid
        assert self.processorStateEvent.targetComponentName == source.componentName
        assert self.processorStateEvent.targetComponentType == source.componentType
        assert self.processorStateEvent.targetSystemId == source.systemId
        assert self.processorStateEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorStateEvent.treat() == True
        assert self.processorStateEvent.processed == True
        assert self.processorStateEvent.untreat() == True
        assert self.processorStateEvent.processed == False

        assert self.processorStateEvent.lock() == True
        assert self.processorStateEvent.set_target_from_instance(source) == False
        assert self.processorStateEvent.update({"targetId": 1}) == False
        assert self.processorStateEvent.unlock() == True
        assert self.processorStateEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorStateEvent
        except ProcessorStateEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorStateEvent
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorStateEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorStateEvent
        with self.assertRaises(ClassStateEvent):
            raise self.processorStateEvent
        with self.assertRaises(ClassEvent):
            raise self.processorStateEvent
        with self.assertRaises(Event):
            raise self.processorStateEvent
        with self.assertRaises(Exception):
            raise self.processorStateEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorStateEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorStateEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorStateEvent.__init_from_json__(received.to_json())

        assert received == self.processorStateEvent
        assert received.checksum == self.processorStateEvent.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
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

        target = ProcessorStateEvent(readOnly=False)
        assert target.from_bytes(self.processorStateEvent.to_bytes()) == True
        assert target == self.processorStateEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorStateEvent.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
            alteredProcessorStateEvent = ProcessorStateEvent(readOnly=False)
            assert alteredProcessorStateEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorStateEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorStateEvent.clone(readOnly=False)
        assert clone != self.processorStateEvent

        clone._uuid = self.processorStateEvent.uuid
        clone._instantiationDatetime = self.processorStateEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorStateEvent.lastModificationDatetime
        assert clone == self.processorStateEvent
        assert self.processorStateEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorStateEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorStateEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorStateEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorStateEvent.to_dict()) == True
        assert target.checksum == self.processorStateEvent.checksum

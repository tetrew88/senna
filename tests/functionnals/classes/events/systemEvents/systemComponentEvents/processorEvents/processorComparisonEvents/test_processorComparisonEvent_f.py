"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorComparisonEvent import *

class Test_processorComparisonEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorComparisonEvent

            attribute:
                processorComparisonEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorComparisonEvent(self, readOnly: bool = False):
        return ProcessorComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="processorComparisonEvent",
            event="processor comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorComparisonEvent",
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
            self.processorComparisonEvent = self.build_processorComparisonEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorComparisonEvent.set_target_from_instance(source) == True
        assert self.processorComparisonEvent.targetId == 55
        assert self.processorComparisonEvent.targetClassUuid == source.uuid
        assert self.processorComparisonEvent.targetComponentName == source.componentName
        assert self.processorComparisonEvent.targetComponentType == source.componentType
        assert self.processorComparisonEvent.targetSystemId == source.systemId
        assert self.processorComparisonEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorComparisonEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorComparisonEvent.treat() == True
        assert self.processorComparisonEvent.processed == True
        assert self.processorComparisonEvent.untreat() == True
        assert self.processorComparisonEvent.processed == False

        assert self.processorComparisonEvent.lock() == True
        assert self.processorComparisonEvent.set_target_from_instance(source) == False
        assert self.processorComparisonEvent.update({"targetId": 1}) == False
        assert self.processorComparisonEvent.unlock() == True
        assert self.processorComparisonEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorComparisonEvent
        except ProcessorComparisonEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorEvent):
            raise self.processorComparisonEvent
        with self.assertRaises(SystemComponentComparisonEvent):
            raise self.processorComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise self.processorComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise self.processorComparisonEvent
        with self.assertRaises(ClassEvent):
            raise self.processorComparisonEvent
        with self.assertRaises(Event):
            raise self.processorComparisonEvent
        with self.assertRaises(Exception):
            raise self.processorComparisonEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorComparisonEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorComparisonEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorComparisonEvent.__init_from_json__(received.to_json())

        assert received == self.processorComparisonEvent
        assert received.checksum == self.processorComparisonEvent.checksum
        assert received.comparedId == 50
        assert received.comparedClassUuid == "test-compared-uuid"
        assert received.comparedClassName == "TestCompared"
        assert received.comparedClassId == 14
        assert received.comparedClassCode == 320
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

        target = ProcessorComparisonEvent(readOnly=False)
        assert target.from_bytes(self.processorComparisonEvent.to_bytes()) == True
        assert target == self.processorComparisonEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorComparisonEvent.to_dict()

        for key, alteredValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
            alteredProcessorComparisonEvent = ProcessorComparisonEvent(readOnly=False)
            assert alteredProcessorComparisonEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorComparisonEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorComparisonEvent.clone(readOnly=False)
        assert clone != self.processorComparisonEvent

        clone._uuid = self.processorComparisonEvent.uuid
        clone._instantiationDatetime = self.processorComparisonEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorComparisonEvent.lastModificationDatetime
        assert clone == self.processorComparisonEvent
        assert self.processorComparisonEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorComparisonEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorComparisonEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorComparisonEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorComparisonEvent.to_dict()) == True
        assert target.checksum == self.processorComparisonEvent.checksum

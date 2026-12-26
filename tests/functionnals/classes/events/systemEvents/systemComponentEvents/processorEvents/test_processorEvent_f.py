"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorEvent import *
from classes.systems.systemComponents.processors.mainProcessor import *

class Test_processorEvent_f(unittest.TestCase):
    """
        functional testing class of the ProcessorEvent

            attribute:
                processorEvent: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_processorEvent(self, readOnly: bool = False):
        return ProcessorEvent(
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
            eventType="processorEvent",
            event="processor event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorEvent",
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
            self.processorEvent = self.build_processorEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorEvent.set_target_from_instance(source) == True
        assert self.processorEvent.targetId == 55
        assert self.processorEvent.targetClassUuid == source.uuid
        assert self.processorEvent.targetComponentName == source.componentName
        assert self.processorEvent.targetComponentType == source.componentType
        assert self.processorEvent.targetSystemId == source.systemId
        assert self.processorEvent.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorEvent.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorEvent.treat() == True
        assert self.processorEvent.processed == True
        assert self.processorEvent.untreat() == True
        assert self.processorEvent.processed == False

        assert self.processorEvent.lock() == True
        assert self.processorEvent.set_target_from_instance(source) == False
        assert self.processorEvent.update({"targetId": 1}) == False
        assert self.processorEvent.unlock() == True
        assert self.processorEvent.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorEvent
        except ProcessorEvent as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentEvent):
            raise self.processorEvent
        with self.assertRaises(ClassEvent):
            raise self.processorEvent
        with self.assertRaises(Event):
            raise self.processorEvent
        with self.assertRaises(Exception):
            raise self.processorEvent

    def test_scenario_serialization_pipeline(self):
        received = self.processorEvent

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorEvent.__init_from_bytes__(received.to_bytes())
                received = ProcessorEvent.__init_from_json__(received.to_json())

        assert received == self.processorEvent
        assert received.checksum == self.processorEvent.checksum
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

        target = ProcessorEvent(readOnly=False)
        assert target.from_bytes(self.processorEvent.to_bytes()) == True
        assert target == self.processorEvent

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorEvent.to_dict()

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
            alteredProcessorEvent = ProcessorEvent(readOnly=False)
            assert alteredProcessorEvent.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorEvent.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorEvent.clone(readOnly=False)
        assert clone != self.processorEvent

        clone._uuid = self.processorEvent.uuid
        clone._instantiationDatetime = self.processorEvent.instantiationDatetime
        clone._lastModificationDatetime = self.processorEvent.lastModificationDatetime
        assert clone == self.processorEvent
        assert self.processorEvent.diff(clone) == {}

        clone.targetId = 88
        assert self.processorEvent.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorEvent(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorEvent.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorEvent.to_dict()) == True
        assert target.checksum == self.processorEvent.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainProcessor(id=70)
        assert self.processorEvent.set_target_from_instance(mainInstance) == True
        assert self.processorEvent.targetId == 70
        assert self.processorEvent.targetClassName == "MainProcessor"
        assert self.processorEvent.isConform == True

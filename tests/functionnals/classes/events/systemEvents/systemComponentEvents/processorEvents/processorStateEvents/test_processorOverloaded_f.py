"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverloaded import *

class Test_processorOverloaded_f(unittest.TestCase):
    """
        functional testing class of the ProcessorOverloaded

            attribute:
                processorOverloaded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorOverloaded(self, readOnly: bool = False):
        return ProcessorOverloaded(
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
            eventType="processorOverloaded",
            event="processor overloaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorOverloaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorOverloaded",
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
            self.processorOverloaded = self.build_processorOverloaded()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorOverloaded.set_target_from_instance(source) == True
        assert self.processorOverloaded.targetId == 55
        assert self.processorOverloaded.targetClassUuid == source.uuid
        assert self.processorOverloaded.targetComponentName == source.componentName
        assert self.processorOverloaded.targetComponentType == source.componentType
        assert self.processorOverloaded.targetSystemId == source.systemId
        assert self.processorOverloaded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorOverloaded.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorOverloaded.treat() == True
        assert self.processorOverloaded.processed == True
        assert self.processorOverloaded.untreat() == True
        assert self.processorOverloaded.processed == False

        assert self.processorOverloaded.lock() == True
        assert self.processorOverloaded.set_target_from_instance(source) == False
        assert self.processorOverloaded.update({"targetId": 1}) == False
        assert self.processorOverloaded.unlock() == True
        assert self.processorOverloaded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorOverloaded
        except ProcessorOverloaded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateEvent):
            raise self.processorOverloaded
        with self.assertRaises(ProcessorEvent):
            raise self.processorOverloaded
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorOverloaded
        with self.assertRaises(SystemComponentEvent):
            raise self.processorOverloaded
        with self.assertRaises(ClassStateEvent):
            raise self.processorOverloaded
        with self.assertRaises(ClassEvent):
            raise self.processorOverloaded
        with self.assertRaises(Event):
            raise self.processorOverloaded
        with self.assertRaises(Exception):
            raise self.processorOverloaded

    def test_scenario_serialization_pipeline(self):
        received = self.processorOverloaded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorOverloaded.__init_from_bytes__(received.to_bytes())
                received = ProcessorOverloaded.__init_from_json__(received.to_json())

        assert received == self.processorOverloaded
        assert received.checksum == self.processorOverloaded.checksum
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

        target = ProcessorOverloaded(readOnly=False)
        assert target.from_bytes(self.processorOverloaded.to_bytes()) == True
        assert target == self.processorOverloaded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorOverloaded.to_dict()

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
            alteredProcessorOverloaded = ProcessorOverloaded(readOnly=False)
            assert alteredProcessorOverloaded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorOverloaded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorOverloaded.clone(readOnly=False)
        assert clone != self.processorOverloaded

        clone._uuid = self.processorOverloaded.uuid
        clone._instantiationDatetime = self.processorOverloaded.instantiationDatetime
        clone._lastModificationDatetime = self.processorOverloaded.lastModificationDatetime
        assert clone == self.processorOverloaded
        assert self.processorOverloaded.diff(clone) == {}

        clone.targetId = 88
        assert self.processorOverloaded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorOverloaded(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorOverloaded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorOverloaded.to_dict()) == True
        assert target.checksum == self.processorOverloaded.checksum

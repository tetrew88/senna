"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorUnlocked import *

class Test_processorUnlocked_f(unittest.TestCase):
    """
        functional testing class of the ProcessorUnlocked

            attribute:
                processorUnlocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorUnlocked(self, readOnly: bool = False):
        return ProcessorUnlocked(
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
            eventType="processorUnlocked",
            event="processor unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUnlocked",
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
            self.processorUnlocked = self.build_processorUnlocked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorUnlocked.set_target_from_instance(source) == True
        assert self.processorUnlocked.targetId == 55
        assert self.processorUnlocked.targetClassUuid == source.uuid
        assert self.processorUnlocked.targetComponentName == source.componentName
        assert self.processorUnlocked.targetComponentType == source.componentType
        assert self.processorUnlocked.targetSystemId == source.systemId
        assert self.processorUnlocked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnlocked.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorUnlocked.treat() == True
        assert self.processorUnlocked.processed == True
        assert self.processorUnlocked.untreat() == True
        assert self.processorUnlocked.processed == False

        assert self.processorUnlocked.lock() == True
        assert self.processorUnlocked.set_target_from_instance(source) == False
        assert self.processorUnlocked.update({"targetId": 1}) == False
        assert self.processorUnlocked.unlock() == True
        assert self.processorUnlocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorUnlocked
        except ProcessorUnlocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateChanged):
            raise self.processorUnlocked
        with self.assertRaises(ProcessorStateEvent):
            raise self.processorUnlocked
        with self.assertRaises(ProcessorEvent):
            raise self.processorUnlocked
        with self.assertRaises(SystemComponentUnlocked):
            raise self.processorUnlocked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.processorUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise self.processorUnlocked
        with self.assertRaises(ClassStateEvent):
            raise self.processorUnlocked
        with self.assertRaises(ClassEvent):
            raise self.processorUnlocked
        with self.assertRaises(Event):
            raise self.processorUnlocked
        with self.assertRaises(Exception):
            raise self.processorUnlocked

    def test_scenario_serialization_pipeline(self):
        received = self.processorUnlocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorUnlocked.__init_from_bytes__(received.to_bytes())
                received = ProcessorUnlocked.__init_from_json__(received.to_json())

        assert received == self.processorUnlocked
        assert received.checksum == self.processorUnlocked.checksum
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

        target = ProcessorUnlocked(readOnly=False)
        assert target.from_bytes(self.processorUnlocked.to_bytes()) == True
        assert target == self.processorUnlocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorUnlocked.to_dict()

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
            alteredProcessorUnlocked = ProcessorUnlocked(readOnly=False)
            assert alteredProcessorUnlocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorUnlocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorUnlocked.clone(readOnly=False)
        assert clone != self.processorUnlocked

        clone._uuid = self.processorUnlocked.uuid
        clone._instantiationDatetime = self.processorUnlocked.instantiationDatetime
        clone._lastModificationDatetime = self.processorUnlocked.lastModificationDatetime
        assert clone == self.processorUnlocked
        assert self.processorUnlocked.diff(clone) == {}

        clone.targetId = 88
        assert self.processorUnlocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorUnlocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorUnlocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorUnlocked.to_dict()) == True
        assert target.checksum == self.processorUnlocked.checksum

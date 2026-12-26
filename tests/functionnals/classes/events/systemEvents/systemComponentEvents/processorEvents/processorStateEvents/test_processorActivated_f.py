"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorActivated import *

class Test_processorActivated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorActivated

            attribute:
                processorActivated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorActivated(self, readOnly: bool = False):
        return ProcessorActivated(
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
            eventType="processorActivated",
            event="processor activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorActivated",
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
            self.processorActivated = self.build_processorActivated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorActivated.set_target_from_instance(source) == True
        assert self.processorActivated.targetId == 55
        assert self.processorActivated.targetClassUuid == source.uuid
        assert self.processorActivated.targetComponentName == source.componentName
        assert self.processorActivated.targetComponentType == source.componentType
        assert self.processorActivated.targetSystemId == source.systemId
        assert self.processorActivated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorActivated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorActivated.treat() == True
        assert self.processorActivated.processed == True
        assert self.processorActivated.untreat() == True
        assert self.processorActivated.processed == False

        assert self.processorActivated.lock() == True
        assert self.processorActivated.set_target_from_instance(source) == False
        assert self.processorActivated.update({"targetId": 1}) == False
        assert self.processorActivated.unlock() == True
        assert self.processorActivated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorActivated
        except ProcessorActivated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateChanged):
            raise self.processorActivated
        with self.assertRaises(ProcessorStateEvent):
            raise self.processorActivated
        with self.assertRaises(ProcessorEvent):
            raise self.processorActivated
        with self.assertRaises(SystemComponentActivated):
            raise self.processorActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise self.processorActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorActivated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorActivated
        with self.assertRaises(ClassStateEvent):
            raise self.processorActivated
        with self.assertRaises(ClassEvent):
            raise self.processorActivated
        with self.assertRaises(Event):
            raise self.processorActivated
        with self.assertRaises(Exception):
            raise self.processorActivated

    def test_scenario_serialization_pipeline(self):
        received = self.processorActivated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorActivated.__init_from_bytes__(received.to_bytes())
                received = ProcessorActivated.__init_from_json__(received.to_json())

        assert received == self.processorActivated
        assert received.checksum == self.processorActivated.checksum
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

        target = ProcessorActivated(readOnly=False)
        assert target.from_bytes(self.processorActivated.to_bytes()) == True
        assert target == self.processorActivated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorActivated.to_dict()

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
            alteredProcessorActivated = ProcessorActivated(readOnly=False)
            assert alteredProcessorActivated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorActivated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorActivated.clone(readOnly=False)
        assert clone != self.processorActivated

        clone._uuid = self.processorActivated.uuid
        clone._instantiationDatetime = self.processorActivated.instantiationDatetime
        clone._lastModificationDatetime = self.processorActivated.lastModificationDatetime
        assert clone == self.processorActivated
        assert self.processorActivated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorActivated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorActivated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorActivated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorActivated.to_dict()) == True
        assert target.checksum == self.processorActivated.checksum

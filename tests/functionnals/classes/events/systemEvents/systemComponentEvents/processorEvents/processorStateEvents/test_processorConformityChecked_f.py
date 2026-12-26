"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorConformityChecked import *

class Test_processorConformityChecked_f(unittest.TestCase):
    """
        functional testing class of the ProcessorConformityChecked

            attribute:
                processorConformityChecked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorConformityChecked(self, readOnly: bool = False):
        return ProcessorConformityChecked(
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
            eventType="processorConformityChecked",
            event="processor conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorConformityChecked",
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
            self.processorConformityChecked = self.build_processorConformityChecked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorConformityChecked.set_target_from_instance(source) == True
        assert self.processorConformityChecked.targetId == 55
        assert self.processorConformityChecked.targetClassUuid == source.uuid
        assert self.processorConformityChecked.targetComponentName == source.componentName
        assert self.processorConformityChecked.targetComponentType == source.componentType
        assert self.processorConformityChecked.targetSystemId == source.systemId
        assert self.processorConformityChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorConformityChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorConformityChecked.treat() == True
        assert self.processorConformityChecked.processed == True
        assert self.processorConformityChecked.untreat() == True
        assert self.processorConformityChecked.processed == False

        assert self.processorConformityChecked.lock() == True
        assert self.processorConformityChecked.set_target_from_instance(source) == False
        assert self.processorConformityChecked.update({"targetId": 1}) == False
        assert self.processorConformityChecked.unlock() == True
        assert self.processorConformityChecked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorConformityChecked
        except ProcessorConformityChecked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateChanged):
            raise self.processorConformityChecked
        with self.assertRaises(ProcessorStateEvent):
            raise self.processorConformityChecked
        with self.assertRaises(ProcessorEvent):
            raise self.processorConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise self.processorConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise self.processorConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise self.processorConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise self.processorConformityChecked
        with self.assertRaises(ClassEvent):
            raise self.processorConformityChecked
        with self.assertRaises(Event):
            raise self.processorConformityChecked
        with self.assertRaises(Exception):
            raise self.processorConformityChecked

    def test_scenario_serialization_pipeline(self):
        received = self.processorConformityChecked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorConformityChecked.__init_from_bytes__(received.to_bytes())
                received = ProcessorConformityChecked.__init_from_json__(received.to_json())

        assert received == self.processorConformityChecked
        assert received.checksum == self.processorConformityChecked.checksum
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

        target = ProcessorConformityChecked(readOnly=False)
        assert target.from_bytes(self.processorConformityChecked.to_bytes()) == True
        assert target == self.processorConformityChecked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorConformityChecked.to_dict()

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
            alteredProcessorConformityChecked = ProcessorConformityChecked(readOnly=False)
            assert alteredProcessorConformityChecked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorConformityChecked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorConformityChecked.clone(readOnly=False)
        assert clone != self.processorConformityChecked

        clone._uuid = self.processorConformityChecked.uuid
        clone._instantiationDatetime = self.processorConformityChecked.instantiationDatetime
        clone._lastModificationDatetime = self.processorConformityChecked.lastModificationDatetime
        assert clone == self.processorConformityChecked
        assert self.processorConformityChecked.diff(clone) == {}

        clone.targetId = 88
        assert self.processorConformityChecked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorConformityChecked(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorConformityChecked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorConformityChecked.to_dict()) == True
        assert target.checksum == self.processorConformityChecked.checksum

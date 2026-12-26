"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorPriorityChanged import *

class Test_processorPriorityChanged_f(unittest.TestCase):
    """
        functional testing class of the ProcessorPriorityChanged

            attribute:
                processorPriorityChanged: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorPriorityChanged(self, readOnly: bool = False):
        return ProcessorPriorityChanged(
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
            eventType="processorPriorityChanged",
            event="processor priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorPriorityChanged",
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
            self.processorPriorityChanged = self.build_processorPriorityChanged()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorPriorityChanged.set_target_from_instance(source) == True
        assert self.processorPriorityChanged.targetId == 55
        assert self.processorPriorityChanged.targetClassUuid == source.uuid
        assert self.processorPriorityChanged.targetComponentName == source.componentName
        assert self.processorPriorityChanged.targetComponentType == source.componentType
        assert self.processorPriorityChanged.targetSystemId == source.systemId
        assert self.processorPriorityChanged.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorPriorityChanged.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorPriorityChanged.treat() == True
        assert self.processorPriorityChanged.processed == True
        assert self.processorPriorityChanged.untreat() == True
        assert self.processorPriorityChanged.processed == False

        assert self.processorPriorityChanged.lock() == True
        assert self.processorPriorityChanged.set_target_from_instance(source) == False
        assert self.processorPriorityChanged.update({"targetId": 1}) == False
        assert self.processorPriorityChanged.unlock() == True
        assert self.processorPriorityChanged.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorPriorityChanged
        except ProcessorPriorityChanged as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateChanged):
            raise self.processorPriorityChanged
        with self.assertRaises(ProcessorStateEvent):
            raise self.processorPriorityChanged
        with self.assertRaises(ProcessorEvent):
            raise self.processorPriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise self.processorPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise self.processorPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise self.processorPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise self.processorPriorityChanged
        with self.assertRaises(ClassEvent):
            raise self.processorPriorityChanged
        with self.assertRaises(Event):
            raise self.processorPriorityChanged
        with self.assertRaises(Exception):
            raise self.processorPriorityChanged

    def test_scenario_serialization_pipeline(self):
        received = self.processorPriorityChanged

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorPriorityChanged.__init_from_bytes__(received.to_bytes())
                received = ProcessorPriorityChanged.__init_from_json__(received.to_json())

        assert received == self.processorPriorityChanged
        assert received.checksum == self.processorPriorityChanged.checksum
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

        target = ProcessorPriorityChanged(readOnly=False)
        assert target.from_bytes(self.processorPriorityChanged.to_bytes()) == True
        assert target == self.processorPriorityChanged

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorPriorityChanged.to_dict()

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
            alteredProcessorPriorityChanged = ProcessorPriorityChanged(readOnly=False)
            assert alteredProcessorPriorityChanged.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorPriorityChanged.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorPriorityChanged.clone(readOnly=False)
        assert clone != self.processorPriorityChanged

        clone._uuid = self.processorPriorityChanged.uuid
        clone._instantiationDatetime = self.processorPriorityChanged.instantiationDatetime
        clone._lastModificationDatetime = self.processorPriorityChanged.lastModificationDatetime
        assert clone == self.processorPriorityChanged
        assert self.processorPriorityChanged.diff(clone) == {}

        clone.targetId = 88
        assert self.processorPriorityChanged.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorPriorityChanged(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorPriorityChanged.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorPriorityChanged.to_dict()) == True
        assert target.checksum == self.processorPriorityChanged.checksum

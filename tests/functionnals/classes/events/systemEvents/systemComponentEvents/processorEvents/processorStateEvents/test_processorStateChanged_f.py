"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateChanged import *

class Test_processorStateChanged_f(unittest.TestCase):
    """
        functional testing class of the ProcessorStateChanged

            attribute:
                processorStateChanged: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorStateChanged(self, readOnly: bool = False):
        return ProcessorStateChanged(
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
            eventType="processorStateChanged",
            event="processor state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStateChanged",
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
            self.processorStateChanged = self.build_processorStateChanged()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorStateChanged.set_target_from_instance(source) == True
        assert self.processorStateChanged.targetId == 55
        assert self.processorStateChanged.targetClassUuid == source.uuid
        assert self.processorStateChanged.targetComponentName == source.componentName
        assert self.processorStateChanged.targetComponentType == source.componentType
        assert self.processorStateChanged.targetSystemId == source.systemId
        assert self.processorStateChanged.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateChanged.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorStateChanged.treat() == True
        assert self.processorStateChanged.processed == True
        assert self.processorStateChanged.untreat() == True
        assert self.processorStateChanged.processed == False

        assert self.processorStateChanged.lock() == True
        assert self.processorStateChanged.set_target_from_instance(source) == False
        assert self.processorStateChanged.update({"targetId": 1}) == False
        assert self.processorStateChanged.unlock() == True
        assert self.processorStateChanged.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorStateChanged
        except ProcessorStateChanged as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateEvent):
            raise self.processorStateChanged
        with self.assertRaises(ProcessorEvent):
            raise self.processorStateChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise self.processorStateChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorStateChanged
        with self.assertRaises(SystemComponentEvent):
            raise self.processorStateChanged
        with self.assertRaises(ClassStateEvent):
            raise self.processorStateChanged
        with self.assertRaises(ClassEvent):
            raise self.processorStateChanged
        with self.assertRaises(Event):
            raise self.processorStateChanged
        with self.assertRaises(Exception):
            raise self.processorStateChanged

    def test_scenario_serialization_pipeline(self):
        received = self.processorStateChanged

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorStateChanged.__init_from_bytes__(received.to_bytes())
                received = ProcessorStateChanged.__init_from_json__(received.to_json())

        assert received == self.processorStateChanged
        assert received.checksum == self.processorStateChanged.checksum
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

        target = ProcessorStateChanged(readOnly=False)
        assert target.from_bytes(self.processorStateChanged.to_bytes()) == True
        assert target == self.processorStateChanged

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorStateChanged.to_dict()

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
            alteredProcessorStateChanged = ProcessorStateChanged(readOnly=False)
            assert alteredProcessorStateChanged.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorStateChanged.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorStateChanged.clone(readOnly=False)
        assert clone != self.processorStateChanged

        clone._uuid = self.processorStateChanged.uuid
        clone._instantiationDatetime = self.processorStateChanged.instantiationDatetime
        clone._lastModificationDatetime = self.processorStateChanged.lastModificationDatetime
        assert clone == self.processorStateChanged
        assert self.processorStateChanged.diff(clone) == {}

        clone.targetId = 88
        assert self.processorStateChanged.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorStateChanged(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorStateChanged.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorStateChanged.to_dict()) == True
        assert target.checksum == self.processorStateChanged.checksum

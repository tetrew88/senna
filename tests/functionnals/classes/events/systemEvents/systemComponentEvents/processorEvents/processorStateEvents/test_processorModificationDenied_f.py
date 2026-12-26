"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorModificationDenied import *

class Test_processorModificationDenied_f(unittest.TestCase):
    """
        functional testing class of the ProcessorModificationDenied

            attribute:
                processorModificationDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorModificationDenied(self, readOnly: bool = False):
        return ProcessorModificationDenied(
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
            eventType="processorModificationDenied",
            event="processor modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorModificationDenied",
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
            self.processorModificationDenied = self.build_processorModificationDenied()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorModificationDenied.set_target_from_instance(source) == True
        assert self.processorModificationDenied.targetId == 55
        assert self.processorModificationDenied.targetClassUuid == source.uuid
        assert self.processorModificationDenied.targetComponentName == source.componentName
        assert self.processorModificationDenied.targetComponentType == source.componentType
        assert self.processorModificationDenied.targetSystemId == source.systemId
        assert self.processorModificationDenied.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorModificationDenied.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorModificationDenied.treat() == True
        assert self.processorModificationDenied.processed == True
        assert self.processorModificationDenied.untreat() == True
        assert self.processorModificationDenied.processed == False

        assert self.processorModificationDenied.lock() == True
        assert self.processorModificationDenied.set_target_from_instance(source) == False
        assert self.processorModificationDenied.update({"targetId": 1}) == False
        assert self.processorModificationDenied.unlock() == True
        assert self.processorModificationDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorModificationDenied
        except ProcessorModificationDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStateEvent):
            raise self.processorModificationDenied
        with self.assertRaises(ProcessorEvent):
            raise self.processorModificationDenied
        with self.assertRaises(SystemComponentModificationDenied):
            raise self.processorModificationDenied
        with self.assertRaises(SystemComponentStateEvent):
            raise self.processorModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.processorModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise self.processorModificationDenied
        with self.assertRaises(ClassEvent):
            raise self.processorModificationDenied
        with self.assertRaises(Event):
            raise self.processorModificationDenied
        with self.assertRaises(Exception):
            raise self.processorModificationDenied

    def test_scenario_serialization_pipeline(self):
        received = self.processorModificationDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorModificationDenied.__init_from_bytes__(received.to_bytes())
                received = ProcessorModificationDenied.__init_from_json__(received.to_json())

        assert received == self.processorModificationDenied
        assert received.checksum == self.processorModificationDenied.checksum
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

        target = ProcessorModificationDenied(readOnly=False)
        assert target.from_bytes(self.processorModificationDenied.to_bytes()) == True
        assert target == self.processorModificationDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorModificationDenied.to_dict()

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
            alteredProcessorModificationDenied = ProcessorModificationDenied(readOnly=False)
            assert alteredProcessorModificationDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorModificationDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorModificationDenied.clone(readOnly=False)
        assert clone != self.processorModificationDenied

        clone._uuid = self.processorModificationDenied.uuid
        clone._instantiationDatetime = self.processorModificationDenied.instantiationDatetime
        clone._lastModificationDatetime = self.processorModificationDenied.lastModificationDatetime
        assert clone == self.processorModificationDenied
        assert self.processorModificationDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.processorModificationDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorModificationDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorModificationDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorModificationDenied.to_dict()) == True
        assert target.checksum == self.processorModificationDenied.checksum

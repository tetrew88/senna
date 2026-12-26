"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsUpdated import *

class Test_processorTagsUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorTagsUpdated

            attribute:
                processorTagsUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorTagsUpdated(self, readOnly: bool = False):
        return ProcessorTagsUpdated(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="processorTagsUpdated",
            event="processor tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagsUpdated",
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
            self.processorTagsUpdated = self.build_processorTagsUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorTagsUpdated.set_target_from_instance(source) == True
        assert self.processorTagsUpdated.targetId == 55
        assert self.processorTagsUpdated.targetClassUuid == source.uuid
        assert self.processorTagsUpdated.targetComponentName == source.componentName
        assert self.processorTagsUpdated.targetComponentType == source.componentType
        assert self.processorTagsUpdated.targetSystemId == source.systemId
        assert self.processorTagsUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorTagsUpdated.treat() == True
        assert self.processorTagsUpdated.processed == True
        assert self.processorTagsUpdated.untreat() == True
        assert self.processorTagsUpdated.processed == False

        assert self.processorTagsUpdated.lock() == True
        assert self.processorTagsUpdated.set_target_from_instance(source) == False
        assert self.processorTagsUpdated.update({"targetId": 1}) == False
        assert self.processorTagsUpdated.unlock() == True
        assert self.processorTagsUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorTagsUpdated
        except ProcessorTagsUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorTagsEvent):
            raise self.processorTagsUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise self.processorTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise self.processorTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise self.processorTagsUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorTagsUpdated
        with self.assertRaises(Event):
            raise self.processorTagsUpdated
        with self.assertRaises(Exception):
            raise self.processorTagsUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorTagsUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorTagsUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorTagsUpdated.__init_from_json__(received.to_json())

        assert received == self.processorTagsUpdated
        assert received.checksum == self.processorTagsUpdated.checksum
        assert received.targetTag == "office"
        assert received.tagAction == "added"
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

        target = ProcessorTagsUpdated(readOnly=False)
        assert target.from_bytes(self.processorTagsUpdated.to_bytes()) == True
        assert target == self.processorTagsUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorTagsUpdated.to_dict()

        for key, alteredValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
            alteredProcessorTagsUpdated = ProcessorTagsUpdated(readOnly=False)
            assert alteredProcessorTagsUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorTagsUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorTagsUpdated.clone(readOnly=False)
        assert clone != self.processorTagsUpdated

        clone._uuid = self.processorTagsUpdated.uuid
        clone._instantiationDatetime = self.processorTagsUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorTagsUpdated.lastModificationDatetime
        assert clone == self.processorTagsUpdated
        assert self.processorTagsUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorTagsUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorTagsUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorTagsUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorTagsUpdated.to_dict()) == True
        assert target.checksum == self.processorTagsUpdated.checksum

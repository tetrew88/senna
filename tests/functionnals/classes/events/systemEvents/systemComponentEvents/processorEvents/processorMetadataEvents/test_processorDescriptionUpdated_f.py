"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorDescriptionUpdated import *

class Test_processorDescriptionUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorDescriptionUpdated

            attribute:
                processorDescriptionUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorDescriptionUpdated(self, readOnly: bool = False):
        return ProcessorDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="processorDescriptionUpdated",
            event="processor description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorDescriptionUpdated",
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
            self.processorDescriptionUpdated = self.build_processorDescriptionUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorDescriptionUpdated.set_target_from_instance(source) == True
        assert self.processorDescriptionUpdated.targetId == 55
        assert self.processorDescriptionUpdated.targetClassUuid == source.uuid
        assert self.processorDescriptionUpdated.targetComponentName == source.componentName
        assert self.processorDescriptionUpdated.targetComponentType == source.componentType
        assert self.processorDescriptionUpdated.targetSystemId == source.systemId
        assert self.processorDescriptionUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDescriptionUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorDescriptionUpdated.treat() == True
        assert self.processorDescriptionUpdated.processed == True
        assert self.processorDescriptionUpdated.untreat() == True
        assert self.processorDescriptionUpdated.processed == False

        assert self.processorDescriptionUpdated.lock() == True
        assert self.processorDescriptionUpdated.set_target_from_instance(source) == False
        assert self.processorDescriptionUpdated.update({"targetId": 1}) == False
        assert self.processorDescriptionUpdated.unlock() == True
        assert self.processorDescriptionUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorDescriptionUpdated
        except ProcessorDescriptionUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataEvent):
            raise self.processorDescriptionUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise self.processorDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.processorDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.processorDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorDescriptionUpdated
        with self.assertRaises(Event):
            raise self.processorDescriptionUpdated
        with self.assertRaises(Exception):
            raise self.processorDescriptionUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorDescriptionUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorDescriptionUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorDescriptionUpdated.__init_from_json__(received.to_json())

        assert received == self.processorDescriptionUpdated
        assert received.checksum == self.processorDescriptionUpdated.checksum
        assert received.modifiedKeys == ["description"]
        assert received.metadataField == "description"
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

        target = ProcessorDescriptionUpdated(readOnly=False)
        assert target.from_bytes(self.processorDescriptionUpdated.to_bytes()) == True
        assert target == self.processorDescriptionUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorDescriptionUpdated.to_dict()

        for key, alteredValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
            alteredProcessorDescriptionUpdated = ProcessorDescriptionUpdated(readOnly=False)
            assert alteredProcessorDescriptionUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorDescriptionUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorDescriptionUpdated.clone(readOnly=False)
        assert clone != self.processorDescriptionUpdated

        clone._uuid = self.processorDescriptionUpdated.uuid
        clone._instantiationDatetime = self.processorDescriptionUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorDescriptionUpdated.lastModificationDatetime
        assert clone == self.processorDescriptionUpdated
        assert self.processorDescriptionUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorDescriptionUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorDescriptionUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorDescriptionUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorDescriptionUpdated.to_dict()) == True
        assert target.checksum == self.processorDescriptionUpdated.checksum

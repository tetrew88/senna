"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorIdentityUpdated import *

class Test_processorIdentityUpdated_f(unittest.TestCase):
    """
        functional testing class of the ProcessorIdentityUpdated

            attribute:
                processorIdentityUpdated: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorIdentityUpdated(self, readOnly: bool = False):
        return ProcessorIdentityUpdated(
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
            eventType="processorIdentityUpdated",
            event="processor identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorIdentityUpdated",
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
            self.processorIdentityUpdated = self.build_processorIdentityUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorIdentityUpdated.set_target_from_instance(source) == True
        assert self.processorIdentityUpdated.targetId == 55
        assert self.processorIdentityUpdated.targetClassUuid == source.uuid
        assert self.processorIdentityUpdated.targetComponentName == source.componentName
        assert self.processorIdentityUpdated.targetComponentType == source.componentType
        assert self.processorIdentityUpdated.targetSystemId == source.systemId
        assert self.processorIdentityUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorIdentityUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorIdentityUpdated.treat() == True
        assert self.processorIdentityUpdated.processed == True
        assert self.processorIdentityUpdated.untreat() == True
        assert self.processorIdentityUpdated.processed == False

        assert self.processorIdentityUpdated.lock() == True
        assert self.processorIdentityUpdated.set_target_from_instance(source) == False
        assert self.processorIdentityUpdated.update({"targetId": 1}) == False
        assert self.processorIdentityUpdated.unlock() == True
        assert self.processorIdentityUpdated.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorIdentityUpdated
        except ProcessorIdentityUpdated as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorMetadataEvent):
            raise self.processorIdentityUpdated
        with self.assertRaises(ProcessorEvent):
            raise self.processorIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise self.processorIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise self.processorIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise self.processorIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise self.processorIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise self.processorIdentityUpdated
        with self.assertRaises(Event):
            raise self.processorIdentityUpdated
        with self.assertRaises(Exception):
            raise self.processorIdentityUpdated

    def test_scenario_serialization_pipeline(self):
        received = self.processorIdentityUpdated

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorIdentityUpdated.__init_from_bytes__(received.to_bytes())
                received = ProcessorIdentityUpdated.__init_from_json__(received.to_json())

        assert received == self.processorIdentityUpdated
        assert received.checksum == self.processorIdentityUpdated.checksum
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

        target = ProcessorIdentityUpdated(readOnly=False)
        assert target.from_bytes(self.processorIdentityUpdated.to_bytes()) == True
        assert target == self.processorIdentityUpdated

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorIdentityUpdated.to_dict()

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
            alteredProcessorIdentityUpdated = ProcessorIdentityUpdated(readOnly=False)
            assert alteredProcessorIdentityUpdated.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorIdentityUpdated.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorIdentityUpdated.clone(readOnly=False)
        assert clone != self.processorIdentityUpdated

        clone._uuid = self.processorIdentityUpdated.uuid
        clone._instantiationDatetime = self.processorIdentityUpdated.instantiationDatetime
        clone._lastModificationDatetime = self.processorIdentityUpdated.lastModificationDatetime
        assert clone == self.processorIdentityUpdated
        assert self.processorIdentityUpdated.diff(clone) == {}

        clone.targetId = 88
        assert self.processorIdentityUpdated.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorIdentityUpdated(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorIdentityUpdated.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorIdentityUpdated.to_dict()) == True
        assert target.checksum == self.processorIdentityUpdated.checksum

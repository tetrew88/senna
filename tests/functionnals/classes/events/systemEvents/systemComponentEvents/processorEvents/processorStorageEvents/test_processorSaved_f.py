"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorSaved import *

class Test_processorSaved_f(unittest.TestCase):
    """
        functional testing class of the ProcessorSaved

            attribute:
                processorSaved: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorSaved(self, readOnly: bool = False):
        return ProcessorSaved(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="processorSaved",
            event="processor saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSaved",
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
            self.processorSaved = self.build_processorSaved()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorSaved.set_target_from_instance(source) == True
        assert self.processorSaved.targetId == 55
        assert self.processorSaved.targetClassUuid == source.uuid
        assert self.processorSaved.targetComponentName == source.componentName
        assert self.processorSaved.targetComponentType == source.componentType
        assert self.processorSaved.targetSystemId == source.systemId
        assert self.processorSaved.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSaved.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorSaved.treat() == True
        assert self.processorSaved.processed == True
        assert self.processorSaved.untreat() == True
        assert self.processorSaved.processed == False

        assert self.processorSaved.lock() == True
        assert self.processorSaved.set_target_from_instance(source) == False
        assert self.processorSaved.update({"targetId": 1}) == False
        assert self.processorSaved.unlock() == True
        assert self.processorSaved.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorSaved
        except ProcessorSaved as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStorageEvent):
            raise self.processorSaved
        with self.assertRaises(ProcessorEvent):
            raise self.processorSaved
        with self.assertRaises(SystemComponentSaved):
            raise self.processorSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.processorSaved
        with self.assertRaises(SystemComponentEvent):
            raise self.processorSaved
        with self.assertRaises(ClassStorageEvent):
            raise self.processorSaved
        with self.assertRaises(ClassEvent):
            raise self.processorSaved
        with self.assertRaises(Event):
            raise self.processorSaved
        with self.assertRaises(Exception):
            raise self.processorSaved

    def test_scenario_serialization_pipeline(self):
        received = self.processorSaved

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorSaved.__init_from_bytes__(received.to_bytes())
                received = ProcessorSaved.__init_from_json__(received.to_json())

        assert received == self.processorSaved
        assert received.checksum == self.processorSaved.checksum
        assert received.storageName == "test storage"
        assert received.storageAction == "saved"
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

        target = ProcessorSaved(readOnly=False)
        assert target.from_bytes(self.processorSaved.to_bytes()) == True
        assert target == self.processorSaved

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorSaved.to_dict()

        for key, alteredValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
            alteredProcessorSaved = ProcessorSaved(readOnly=False)
            assert alteredProcessorSaved.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorSaved.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorSaved.clone(readOnly=False)
        assert clone != self.processorSaved

        clone._uuid = self.processorSaved.uuid
        clone._instantiationDatetime = self.processorSaved.instantiationDatetime
        clone._lastModificationDatetime = self.processorSaved.lastModificationDatetime
        assert clone == self.processorSaved
        assert self.processorSaved.diff(clone) == {}

        clone.targetId = 88
        assert self.processorSaved.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorSaved(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorSaved.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorSaved.to_dict()) == True
        assert target.checksum == self.processorSaved.checksum

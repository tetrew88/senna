"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorUnregistered import *

class Test_processorUnregistered_f(unittest.TestCase):
    """
        functional testing class of the ProcessorUnregistered

            attribute:
                processorUnregistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorUnregistered(self, readOnly: bool = False):
        return ProcessorUnregistered(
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
            eventType="processorUnregistered",
            event="processor unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUnregistered",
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
            self.processorUnregistered = self.build_processorUnregistered()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorUnregistered.set_target_from_instance(source) == True
        assert self.processorUnregistered.targetId == 55
        assert self.processorUnregistered.targetClassUuid == source.uuid
        assert self.processorUnregistered.targetComponentName == source.componentName
        assert self.processorUnregistered.targetComponentType == source.componentType
        assert self.processorUnregistered.targetSystemId == source.systemId
        assert self.processorUnregistered.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnregistered.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorUnregistered.treat() == True
        assert self.processorUnregistered.processed == True
        assert self.processorUnregistered.untreat() == True
        assert self.processorUnregistered.processed == False

        assert self.processorUnregistered.lock() == True
        assert self.processorUnregistered.set_target_from_instance(source) == False
        assert self.processorUnregistered.update({"targetId": 1}) == False
        assert self.processorUnregistered.unlock() == True
        assert self.processorUnregistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorUnregistered
        except ProcessorUnregistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStorageEvent):
            raise self.processorUnregistered
        with self.assertRaises(ProcessorEvent):
            raise self.processorUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise self.processorUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.processorUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise self.processorUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise self.processorUnregistered
        with self.assertRaises(ClassEvent):
            raise self.processorUnregistered
        with self.assertRaises(Event):
            raise self.processorUnregistered
        with self.assertRaises(Exception):
            raise self.processorUnregistered

    def test_scenario_serialization_pipeline(self):
        received = self.processorUnregistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorUnregistered.__init_from_bytes__(received.to_bytes())
                received = ProcessorUnregistered.__init_from_json__(received.to_json())

        assert received == self.processorUnregistered
        assert received.checksum == self.processorUnregistered.checksum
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

        target = ProcessorUnregistered(readOnly=False)
        assert target.from_bytes(self.processorUnregistered.to_bytes()) == True
        assert target == self.processorUnregistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorUnregistered.to_dict()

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
            alteredProcessorUnregistered = ProcessorUnregistered(readOnly=False)
            assert alteredProcessorUnregistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorUnregistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorUnregistered.clone(readOnly=False)
        assert clone != self.processorUnregistered

        clone._uuid = self.processorUnregistered.uuid
        clone._instantiationDatetime = self.processorUnregistered.instantiationDatetime
        clone._lastModificationDatetime = self.processorUnregistered.lastModificationDatetime
        assert clone == self.processorUnregistered
        assert self.processorUnregistered.diff(clone) == {}

        clone.targetId = 88
        assert self.processorUnregistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorUnregistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorUnregistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorUnregistered.to_dict()) == True
        assert target.checksum == self.processorUnregistered.checksum

"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorRegistered import *

class Test_processorRegistered_f(unittest.TestCase):
    """
        functional testing class of the ProcessorRegistered

            attribute:
                processorRegistered: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorRegistered(self, readOnly: bool = False):
        return ProcessorRegistered(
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
            eventType="processorRegistered",
            event="processor registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorRegistered",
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
            self.processorRegistered = self.build_processorRegistered()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorRegistered.set_target_from_instance(source) == True
        assert self.processorRegistered.targetId == 55
        assert self.processorRegistered.targetClassUuid == source.uuid
        assert self.processorRegistered.targetComponentName == source.componentName
        assert self.processorRegistered.targetComponentType == source.componentType
        assert self.processorRegistered.targetSystemId == source.systemId
        assert self.processorRegistered.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorRegistered.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorRegistered.treat() == True
        assert self.processorRegistered.processed == True
        assert self.processorRegistered.untreat() == True
        assert self.processorRegistered.processed == False

        assert self.processorRegistered.lock() == True
        assert self.processorRegistered.set_target_from_instance(source) == False
        assert self.processorRegistered.update({"targetId": 1}) == False
        assert self.processorRegistered.unlock() == True
        assert self.processorRegistered.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorRegistered
        except ProcessorRegistered as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStorageEvent):
            raise self.processorRegistered
        with self.assertRaises(ProcessorEvent):
            raise self.processorRegistered
        with self.assertRaises(SystemComponentRegistered):
            raise self.processorRegistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.processorRegistered
        with self.assertRaises(SystemComponentEvent):
            raise self.processorRegistered
        with self.assertRaises(ClassStorageEvent):
            raise self.processorRegistered
        with self.assertRaises(ClassEvent):
            raise self.processorRegistered
        with self.assertRaises(Event):
            raise self.processorRegistered
        with self.assertRaises(Exception):
            raise self.processorRegistered

    def test_scenario_serialization_pipeline(self):
        received = self.processorRegistered

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorRegistered.__init_from_bytes__(received.to_bytes())
                received = ProcessorRegistered.__init_from_json__(received.to_json())

        assert received == self.processorRegistered
        assert received.checksum == self.processorRegistered.checksum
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

        target = ProcessorRegistered(readOnly=False)
        assert target.from_bytes(self.processorRegistered.to_bytes()) == True
        assert target == self.processorRegistered

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorRegistered.to_dict()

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
            alteredProcessorRegistered = ProcessorRegistered(readOnly=False)
            assert alteredProcessorRegistered.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorRegistered.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorRegistered.clone(readOnly=False)
        assert clone != self.processorRegistered

        clone._uuid = self.processorRegistered.uuid
        clone._instantiationDatetime = self.processorRegistered.instantiationDatetime
        clone._lastModificationDatetime = self.processorRegistered.lastModificationDatetime
        assert clone == self.processorRegistered
        assert self.processorRegistered.diff(clone) == {}

        clone.targetId = 88
        assert self.processorRegistered.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorRegistered(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorRegistered.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorRegistered.to_dict()) == True
        assert target.checksum == self.processorRegistered.checksum

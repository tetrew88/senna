"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorLoaded import *

class Test_processorLoaded_f(unittest.TestCase):
    """
        functional testing class of the ProcessorLoaded

            attribute:
                processorLoaded: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorLoaded(self, readOnly: bool = False):
        return ProcessorLoaded(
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
            eventType="processorLoaded",
            event="processor loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLoaded",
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
            self.processorLoaded = self.build_processorLoaded()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorLoaded.set_target_from_instance(source) == True
        assert self.processorLoaded.targetId == 55
        assert self.processorLoaded.targetClassUuid == source.uuid
        assert self.processorLoaded.targetComponentName == source.componentName
        assert self.processorLoaded.targetComponentType == source.componentType
        assert self.processorLoaded.targetSystemId == source.systemId
        assert self.processorLoaded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLoaded.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorLoaded.treat() == True
        assert self.processorLoaded.processed == True
        assert self.processorLoaded.untreat() == True
        assert self.processorLoaded.processed == False

        assert self.processorLoaded.lock() == True
        assert self.processorLoaded.set_target_from_instance(source) == False
        assert self.processorLoaded.update({"targetId": 1}) == False
        assert self.processorLoaded.unlock() == True
        assert self.processorLoaded.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorLoaded
        except ProcessorLoaded as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStorageEvent):
            raise self.processorLoaded
        with self.assertRaises(ProcessorEvent):
            raise self.processorLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise self.processorLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise self.processorLoaded
        with self.assertRaises(SystemComponentEvent):
            raise self.processorLoaded
        with self.assertRaises(ClassStorageEvent):
            raise self.processorLoaded
        with self.assertRaises(ClassEvent):
            raise self.processorLoaded
        with self.assertRaises(Event):
            raise self.processorLoaded
        with self.assertRaises(Exception):
            raise self.processorLoaded

    def test_scenario_serialization_pipeline(self):
        received = self.processorLoaded

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorLoaded.__init_from_bytes__(received.to_bytes())
                received = ProcessorLoaded.__init_from_json__(received.to_json())

        assert received == self.processorLoaded
        assert received.checksum == self.processorLoaded.checksum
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

        target = ProcessorLoaded(readOnly=False)
        assert target.from_bytes(self.processorLoaded.to_bytes()) == True
        assert target == self.processorLoaded

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorLoaded.to_dict()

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
            alteredProcessorLoaded = ProcessorLoaded(readOnly=False)
            assert alteredProcessorLoaded.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorLoaded.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorLoaded.clone(readOnly=False)
        assert clone != self.processorLoaded

        clone._uuid = self.processorLoaded.uuid
        clone._instantiationDatetime = self.processorLoaded.instantiationDatetime
        clone._lastModificationDatetime = self.processorLoaded.lastModificationDatetime
        assert clone == self.processorLoaded
        assert self.processorLoaded.diff(clone) == {}

        clone.targetId = 88
        assert self.processorLoaded.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorLoaded(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorLoaded.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorLoaded.to_dict()) == True
        assert target.checksum == self.processorLoaded.checksum

"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedSaveProcessor import *

class Test_failedSaveProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedSaveProcessor

            attribute:
                failedSaveProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedSaveProcessor(self, readOnly: bool = False):
        return FailedSaveProcessor(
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
            eventType="failedSaveProcessor",
            event="failed save processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSaveProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSaveProcessor",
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
            self.failedSaveProcessor = self.build_failedSaveProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedSaveProcessor.set_target_from_instance(source) == True
        assert self.failedSaveProcessor.targetId == 55
        assert self.failedSaveProcessor.targetClassUuid == source.uuid
        assert self.failedSaveProcessor.targetComponentName == source.componentName
        assert self.failedSaveProcessor.targetComponentType == source.componentType
        assert self.failedSaveProcessor.targetSystemId == source.systemId
        assert self.failedSaveProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedSaveProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedSaveProcessor.treat() == True
        assert self.failedSaveProcessor.processed == True
        assert self.failedSaveProcessor.untreat() == True
        assert self.failedSaveProcessor.processed == False

        assert self.failedSaveProcessor.lock() == True
        assert self.failedSaveProcessor.set_target_from_instance(source) == False
        assert self.failedSaveProcessor.update({"targetId": 1}) == False
        assert self.failedSaveProcessor.unlock() == True
        assert self.failedSaveProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedSaveProcessor
        except FailedSaveProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStorageError):
            raise self.failedSaveProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedSaveProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedSaveProcessor
        with self.assertRaises(FailedSaveSystemComponent):
            raise self.failedSaveProcessor
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedSaveProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedSaveProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedSaveProcessor
        with self.assertRaises(ClassStorageError):
            raise self.failedSaveProcessor
        with self.assertRaises(ClassStorageEvent):
            raise self.failedSaveProcessor
        with self.assertRaises(ClassError):
            raise self.failedSaveProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedSaveProcessor
        with self.assertRaises(Error):
            raise self.failedSaveProcessor
        with self.assertRaises(Event):
            raise self.failedSaveProcessor
        with self.assertRaises(Exception):
            raise self.failedSaveProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedSaveProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedSaveProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedSaveProcessor.__init_from_json__(received.to_json())

        assert received == self.failedSaveProcessor
        assert received.checksum == self.failedSaveProcessor.checksum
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

        target = FailedSaveProcessor(readOnly=False)
        assert target.from_bytes(self.failedSaveProcessor.to_bytes()) == True
        assert target == self.failedSaveProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedSaveProcessor.to_dict()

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
            alteredFailedSaveProcessor = FailedSaveProcessor(readOnly=False)
            assert alteredFailedSaveProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedSaveProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedSaveProcessor.clone(readOnly=False)
        assert clone != self.failedSaveProcessor

        clone._uuid = self.failedSaveProcessor.uuid
        clone._instantiationDatetime = self.failedSaveProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedSaveProcessor.lastModificationDatetime
        assert clone == self.failedSaveProcessor
        assert self.failedSaveProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedSaveProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedSaveProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedSaveProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedSaveProcessor.to_dict()) == True
        assert target.checksum == self.failedSaveProcessor.checksum

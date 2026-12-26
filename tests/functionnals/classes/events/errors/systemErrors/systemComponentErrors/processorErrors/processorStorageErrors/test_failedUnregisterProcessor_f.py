"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.failedUnregisterProcessor import *

class Test_failedUnregisterProcessor_f(unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProcessor

            attribute:
                failedUnregisterProcessor: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedUnregisterProcessor(self, readOnly: bool = False):
        return FailedUnregisterProcessor(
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
            eventType="failedUnregisterProcessor",
            event="failed unregister processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterProcessor",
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
            self.failedUnregisterProcessor = self.build_failedUnregisterProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedUnregisterProcessor.set_target_from_instance(source) == True
        assert self.failedUnregisterProcessor.targetId == 55
        assert self.failedUnregisterProcessor.targetClassUuid == source.uuid
        assert self.failedUnregisterProcessor.targetComponentName == source.componentName
        assert self.failedUnregisterProcessor.targetComponentType == source.componentType
        assert self.failedUnregisterProcessor.targetSystemId == source.systemId
        assert self.failedUnregisterProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUnregisterProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedUnregisterProcessor.treat() == True
        assert self.failedUnregisterProcessor.processed == True
        assert self.failedUnregisterProcessor.untreat() == True
        assert self.failedUnregisterProcessor.processed == False

        assert self.failedUnregisterProcessor.lock() == True
        assert self.failedUnregisterProcessor.set_target_from_instance(source) == False
        assert self.failedUnregisterProcessor.update({"targetId": 1}) == False
        assert self.failedUnregisterProcessor.unlock() == True
        assert self.failedUnregisterProcessor.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedUnregisterProcessor
        except FailedUnregisterProcessor as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorStorageError):
            raise self.failedUnregisterProcessor
        with self.assertRaises(ProcessorError):
            raise self.failedUnregisterProcessor
        with self.assertRaises(ProcessorEvent):
            raise self.failedUnregisterProcessor
        with self.assertRaises(FailedUnregisterSystemComponent):
            raise self.failedUnregisterProcessor
        with self.assertRaises(SystemComponentStorageError):
            raise self.failedUnregisterProcessor
        with self.assertRaises(SystemComponentError):
            raise self.failedUnregisterProcessor
        with self.assertRaises(SystemComponentEvent):
            raise self.failedUnregisterProcessor
        with self.assertRaises(ClassStorageError):
            raise self.failedUnregisterProcessor
        with self.assertRaises(ClassStorageEvent):
            raise self.failedUnregisterProcessor
        with self.assertRaises(ClassError):
            raise self.failedUnregisterProcessor
        with self.assertRaises(ClassEvent):
            raise self.failedUnregisterProcessor
        with self.assertRaises(Error):
            raise self.failedUnregisterProcessor
        with self.assertRaises(Event):
            raise self.failedUnregisterProcessor
        with self.assertRaises(Exception):
            raise self.failedUnregisterProcessor

    def test_scenario_serialization_pipeline(self):
        received = self.failedUnregisterProcessor

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedUnregisterProcessor.__init_from_bytes__(received.to_bytes())
                received = FailedUnregisterProcessor.__init_from_json__(received.to_json())

        assert received == self.failedUnregisterProcessor
        assert received.checksum == self.failedUnregisterProcessor.checksum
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

        target = FailedUnregisterProcessor(readOnly=False)
        assert target.from_bytes(self.failedUnregisterProcessor.to_bytes()) == True
        assert target == self.failedUnregisterProcessor

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedUnregisterProcessor.to_dict()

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
            alteredFailedUnregisterProcessor = FailedUnregisterProcessor(readOnly=False)
            assert alteredFailedUnregisterProcessor.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedUnregisterProcessor.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedUnregisterProcessor.clone(readOnly=False)
        assert clone != self.failedUnregisterProcessor

        clone._uuid = self.failedUnregisterProcessor.uuid
        clone._instantiationDatetime = self.failedUnregisterProcessor.instantiationDatetime
        clone._lastModificationDatetime = self.failedUnregisterProcessor.lastModificationDatetime
        assert clone == self.failedUnregisterProcessor
        assert self.failedUnregisterProcessor.diff(clone) == {}

        clone.targetId = 88
        assert self.failedUnregisterProcessor.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedUnregisterProcessor(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedUnregisterProcessor.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedUnregisterProcessor.to_dict()) == True
        assert target.checksum == self.failedUnregisterProcessor.checksum

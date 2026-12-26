"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStorageErrors.processorStorageError import *

class Test_processorStorageError_f(unittest.TestCase):
    """
        functional testing class of the ProcessorStorageError

            attribute:
                processorStorageError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorStorageError(self, readOnly: bool = False):
        return ProcessorStorageError(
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
            eventType="processorStorageError",
            event="processor storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStorageError",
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
            self.processorStorageError = self.build_processorStorageError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorStorageError.set_target_from_instance(source) == True
        assert self.processorStorageError.targetId == 55
        assert self.processorStorageError.targetClassUuid == source.uuid
        assert self.processorStorageError.targetComponentName == source.componentName
        assert self.processorStorageError.targetComponentType == source.componentType
        assert self.processorStorageError.targetSystemId == source.systemId
        assert self.processorStorageError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStorageError.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorStorageError.treat() == True
        assert self.processorStorageError.processed == True
        assert self.processorStorageError.untreat() == True
        assert self.processorStorageError.processed == False

        assert self.processorStorageError.lock() == True
        assert self.processorStorageError.set_target_from_instance(source) == False
        assert self.processorStorageError.update({"targetId": 1}) == False
        assert self.processorStorageError.unlock() == True
        assert self.processorStorageError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorStorageError
        except ProcessorStorageError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorError):
            raise self.processorStorageError
        with self.assertRaises(ProcessorEvent):
            raise self.processorStorageError
        with self.assertRaises(SystemComponentStorageError):
            raise self.processorStorageError
        with self.assertRaises(SystemComponentError):
            raise self.processorStorageError
        with self.assertRaises(SystemComponentEvent):
            raise self.processorStorageError
        with self.assertRaises(ClassStorageError):
            raise self.processorStorageError
        with self.assertRaises(ClassStorageEvent):
            raise self.processorStorageError
        with self.assertRaises(ClassError):
            raise self.processorStorageError
        with self.assertRaises(ClassEvent):
            raise self.processorStorageError
        with self.assertRaises(Error):
            raise self.processorStorageError
        with self.assertRaises(Event):
            raise self.processorStorageError
        with self.assertRaises(Exception):
            raise self.processorStorageError

    def test_scenario_serialization_pipeline(self):
        received = self.processorStorageError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorStorageError.__init_from_bytes__(received.to_bytes())
                received = ProcessorStorageError.__init_from_json__(received.to_json())

        assert received == self.processorStorageError
        assert received.checksum == self.processorStorageError.checksum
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

        target = ProcessorStorageError(readOnly=False)
        assert target.from_bytes(self.processorStorageError.to_bytes()) == True
        assert target == self.processorStorageError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorStorageError.to_dict()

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
            alteredProcessorStorageError = ProcessorStorageError(readOnly=False)
            assert alteredProcessorStorageError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorStorageError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorStorageError.clone(readOnly=False)
        assert clone != self.processorStorageError

        clone._uuid = self.processorStorageError.uuid
        clone._instantiationDatetime = self.processorStorageError.instantiationDatetime
        clone._lastModificationDatetime = self.processorStorageError.lastModificationDatetime
        assert clone == self.processorStorageError
        assert self.processorStorageError.diff(clone) == {}

        clone.targetId = 88
        assert self.processorStorageError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorStorageError(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorStorageError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorStorageError.to_dict()) == True
        assert target.checksum == self.processorStorageError.checksum

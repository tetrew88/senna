"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedCheckProcessorChecksum import *

class Test_failedCheckProcessorChecksum_f(unittest.TestCase):
    """
        functional testing class of the FailedCheckProcessorChecksum

            attribute:
                failedCheckProcessorChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_failedCheckProcessorChecksum(self, readOnly: bool = False):
        return FailedCheckProcessorChecksum(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="failedCheckProcessorChecksum",
            event="failed check processor checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorChecksum",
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
            self.failedCheckProcessorChecksum = self.build_failedCheckProcessorChecksum()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.failedCheckProcessorChecksum.set_target_from_instance(source) == True
        assert self.failedCheckProcessorChecksum.targetId == 55
        assert self.failedCheckProcessorChecksum.targetClassUuid == source.uuid
        assert self.failedCheckProcessorChecksum.targetComponentName == source.componentName
        assert self.failedCheckProcessorChecksum.targetComponentType == source.componentType
        assert self.failedCheckProcessorChecksum.targetSystemId == source.systemId
        assert self.failedCheckProcessorChecksum.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorChecksum.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.failedCheckProcessorChecksum.treat() == True
        assert self.failedCheckProcessorChecksum.processed == True
        assert self.failedCheckProcessorChecksum.untreat() == True
        assert self.failedCheckProcessorChecksum.processed == False

        assert self.failedCheckProcessorChecksum.lock() == True
        assert self.failedCheckProcessorChecksum.set_target_from_instance(source) == False
        assert self.failedCheckProcessorChecksum.update({"targetId": 1}) == False
        assert self.failedCheckProcessorChecksum.unlock() == True
        assert self.failedCheckProcessorChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.failedCheckProcessorChecksum
        except FailedCheckProcessorChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessError):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(ProcessorError):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(ProcessorEvent):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(SystemComponentError):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(ClassAccessError):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(ClassError):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(ClassEvent):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(Error):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(Event):
            raise self.failedCheckProcessorChecksum
        with self.assertRaises(Exception):
            raise self.failedCheckProcessorChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.failedCheckProcessorChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = FailedCheckProcessorChecksum.__init_from_bytes__(received.to_bytes())
                received = FailedCheckProcessorChecksum.__init_from_json__(received.to_json())

        assert received == self.failedCheckProcessorChecksum
        assert received.checksum == self.failedCheckProcessorChecksum.checksum
        assert received.accessorName == "test user"
        assert received.accessType == "read"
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

        target = FailedCheckProcessorChecksum(readOnly=False)
        assert target.from_bytes(self.failedCheckProcessorChecksum.to_bytes()) == True
        assert target == self.failedCheckProcessorChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.failedCheckProcessorChecksum.to_dict()

        for key, alteredValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
            alteredFailedCheckProcessorChecksum = FailedCheckProcessorChecksum(readOnly=False)
            assert alteredFailedCheckProcessorChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredFailedCheckProcessorChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.failedCheckProcessorChecksum.clone(readOnly=False)
        assert clone != self.failedCheckProcessorChecksum

        clone._uuid = self.failedCheckProcessorChecksum.uuid
        clone._instantiationDatetime = self.failedCheckProcessorChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.failedCheckProcessorChecksum.lastModificationDatetime
        assert clone == self.failedCheckProcessorChecksum
        assert self.failedCheckProcessorChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.failedCheckProcessorChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = FailedCheckProcessorChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.failedCheckProcessorChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.failedCheckProcessorChecksum.to_dict()) == True
        assert target.checksum == self.failedCheckProcessorChecksum.checksum

"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.invalidProcessorChecksum import *

class Test_invalidProcessorChecksum_f(unittest.TestCase):
    """
        functional testing class of the InvalidProcessorChecksum

            attribute:
                invalidProcessorChecksum: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_invalidProcessorChecksum(self, readOnly: bool = False):
        return InvalidProcessorChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidProcessorChecksum",
            event="invalid processor checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidProcessorChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidProcessorChecksum",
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
            self.invalidProcessorChecksum = self.build_invalidProcessorChecksum()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.invalidProcessorChecksum.set_target_from_instance(source) == True
        assert self.invalidProcessorChecksum.targetId == 55
        assert self.invalidProcessorChecksum.targetClassUuid == source.uuid
        assert self.invalidProcessorChecksum.targetComponentName == source.componentName
        assert self.invalidProcessorChecksum.targetComponentType == source.componentType
        assert self.invalidProcessorChecksum.targetSystemId == source.systemId
        assert self.invalidProcessorChecksum.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.invalidProcessorChecksum.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.invalidProcessorChecksum.treat() == True
        assert self.invalidProcessorChecksum.processed == True
        assert self.invalidProcessorChecksum.untreat() == True
        assert self.invalidProcessorChecksum.processed == False

        assert self.invalidProcessorChecksum.lock() == True
        assert self.invalidProcessorChecksum.set_target_from_instance(source) == False
        assert self.invalidProcessorChecksum.update({"targetId": 1}) == False
        assert self.invalidProcessorChecksum.unlock() == True
        assert self.invalidProcessorChecksum.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.invalidProcessorChecksum
        except InvalidProcessorChecksum as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessError):
            raise self.invalidProcessorChecksum
        with self.assertRaises(ProcessorError):
            raise self.invalidProcessorChecksum
        with self.assertRaises(ProcessorEvent):
            raise self.invalidProcessorChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise self.invalidProcessorChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise self.invalidProcessorChecksum
        with self.assertRaises(SystemComponentError):
            raise self.invalidProcessorChecksum
        with self.assertRaises(SystemComponentEvent):
            raise self.invalidProcessorChecksum
        with self.assertRaises(ClassAccessError):
            raise self.invalidProcessorChecksum
        with self.assertRaises(ClassAccessEvent):
            raise self.invalidProcessorChecksum
        with self.assertRaises(ClassError):
            raise self.invalidProcessorChecksum
        with self.assertRaises(ClassEvent):
            raise self.invalidProcessorChecksum
        with self.assertRaises(Error):
            raise self.invalidProcessorChecksum
        with self.assertRaises(Event):
            raise self.invalidProcessorChecksum
        with self.assertRaises(Exception):
            raise self.invalidProcessorChecksum

    def test_scenario_serialization_pipeline(self):
        received = self.invalidProcessorChecksum

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = InvalidProcessorChecksum.__init_from_bytes__(received.to_bytes())
                received = InvalidProcessorChecksum.__init_from_json__(received.to_json())

        assert received == self.invalidProcessorChecksum
        assert received.checksum == self.invalidProcessorChecksum.checksum
        assert received.expectedChecksum == "aaaaaaaa"
        assert received.actualChecksum == "bbbbbbbb"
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

        target = InvalidProcessorChecksum(readOnly=False)
        assert target.from_bytes(self.invalidProcessorChecksum.to_bytes()) == True
        assert target == self.invalidProcessorChecksum

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.invalidProcessorChecksum.to_dict()

        for key, alteredValue in [
            ("expectedChecksum", "cccccccc"),
            ("actualChecksum", "dddddddd"),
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
            alteredInvalidProcessorChecksum = InvalidProcessorChecksum(readOnly=False)
            assert alteredInvalidProcessorChecksum.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredInvalidProcessorChecksum.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.invalidProcessorChecksum.clone(readOnly=False)
        assert clone != self.invalidProcessorChecksum

        clone._uuid = self.invalidProcessorChecksum.uuid
        clone._instantiationDatetime = self.invalidProcessorChecksum.instantiationDatetime
        clone._lastModificationDatetime = self.invalidProcessorChecksum.lastModificationDatetime
        assert clone == self.invalidProcessorChecksum
        assert self.invalidProcessorChecksum.diff(clone) == {}

        clone.targetId = 88
        assert self.invalidProcessorChecksum.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = InvalidProcessorChecksum(readOnly=False)
        checksum = target.checksum
        corrupted = self.invalidProcessorChecksum.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.invalidProcessorChecksum.to_dict()) == True
        assert target.checksum == self.invalidProcessorChecksum.checksum

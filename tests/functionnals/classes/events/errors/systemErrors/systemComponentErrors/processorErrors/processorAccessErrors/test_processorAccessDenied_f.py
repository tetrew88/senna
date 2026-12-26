"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessDenied import *

class Test_processorAccessDenied_f(unittest.TestCase):
    """
        functional testing class of the ProcessorAccessDenied

            attribute:
                processorAccessDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorAccessDenied(self, readOnly: bool = False):
        return ProcessorAccessDenied(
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
            eventType="processorAccessDenied",
            event="processor access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAccessDenied",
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
            self.processorAccessDenied = self.build_processorAccessDenied()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorAccessDenied.set_target_from_instance(source) == True
        assert self.processorAccessDenied.targetId == 55
        assert self.processorAccessDenied.targetClassUuid == source.uuid
        assert self.processorAccessDenied.targetComponentName == source.componentName
        assert self.processorAccessDenied.targetComponentType == source.componentType
        assert self.processorAccessDenied.targetSystemId == source.systemId
        assert self.processorAccessDenied.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessDenied.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorAccessDenied.treat() == True
        assert self.processorAccessDenied.processed == True
        assert self.processorAccessDenied.untreat() == True
        assert self.processorAccessDenied.processed == False

        assert self.processorAccessDenied.lock() == True
        assert self.processorAccessDenied.set_target_from_instance(source) == False
        assert self.processorAccessDenied.update({"targetId": 1}) == False
        assert self.processorAccessDenied.unlock() == True
        assert self.processorAccessDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorAccessDenied
        except ProcessorAccessDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessError):
            raise self.processorAccessDenied
        with self.assertRaises(ProcessorError):
            raise self.processorAccessDenied
        with self.assertRaises(ProcessorEvent):
            raise self.processorAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise self.processorAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise self.processorAccessDenied
        with self.assertRaises(SystemComponentError):
            raise self.processorAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.processorAccessDenied
        with self.assertRaises(ClassAccessError):
            raise self.processorAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise self.processorAccessDenied
        with self.assertRaises(ClassError):
            raise self.processorAccessDenied
        with self.assertRaises(ClassEvent):
            raise self.processorAccessDenied
        with self.assertRaises(Error):
            raise self.processorAccessDenied
        with self.assertRaises(Event):
            raise self.processorAccessDenied
        with self.assertRaises(Exception):
            raise self.processorAccessDenied

    def test_scenario_serialization_pipeline(self):
        received = self.processorAccessDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorAccessDenied.__init_from_bytes__(received.to_bytes())
                received = ProcessorAccessDenied.__init_from_json__(received.to_json())

        assert received == self.processorAccessDenied
        assert received.checksum == self.processorAccessDenied.checksum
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

        target = ProcessorAccessDenied(readOnly=False)
        assert target.from_bytes(self.processorAccessDenied.to_bytes()) == True
        assert target == self.processorAccessDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorAccessDenied.to_dict()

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
            alteredProcessorAccessDenied = ProcessorAccessDenied(readOnly=False)
            assert alteredProcessorAccessDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorAccessDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorAccessDenied.clone(readOnly=False)
        assert clone != self.processorAccessDenied

        clone._uuid = self.processorAccessDenied.uuid
        clone._instantiationDatetime = self.processorAccessDenied.instantiationDatetime
        clone._lastModificationDatetime = self.processorAccessDenied.lastModificationDatetime
        assert clone == self.processorAccessDenied
        assert self.processorAccessDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.processorAccessDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorAccessDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorAccessDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorAccessDenied.to_dict()) == True
        assert target.checksum == self.processorAccessDenied.checksum

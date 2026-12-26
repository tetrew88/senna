"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorInspected import *

class Test_processorInspected_f(unittest.TestCase):
    """
        functional testing class of the ProcessorInspected

            attribute:
                processorInspected: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_processorInspected(self, readOnly: bool = False):
        return ProcessorInspected(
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
            eventType="processorInspected",
            event="processor inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorInspected",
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
            self.processorInspected = self.build_processorInspected()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.processorInspected.set_target_from_instance(source) == True
        assert self.processorInspected.targetId == 55
        assert self.processorInspected.targetClassUuid == source.uuid
        assert self.processorInspected.targetComponentName == source.componentName
        assert self.processorInspected.targetComponentType == source.componentType
        assert self.processorInspected.targetSystemId == source.systemId
        assert self.processorInspected.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorInspected.targetProcessorUsagePercentage == source.processorUsagePercentage

        assert self.processorInspected.treat() == True
        assert self.processorInspected.processed == True
        assert self.processorInspected.untreat() == True
        assert self.processorInspected.processed == False

        assert self.processorInspected.lock() == True
        assert self.processorInspected.set_target_from_instance(source) == False
        assert self.processorInspected.update({"targetId": 1}) == False
        assert self.processorInspected.unlock() == True
        assert self.processorInspected.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.processorInspected
        except ProcessorInspected as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ProcessorAccessEvent):
            raise self.processorInspected
        with self.assertRaises(ProcessorEvent):
            raise self.processorInspected
        with self.assertRaises(SystemComponentInspected):
            raise self.processorInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise self.processorInspected
        with self.assertRaises(SystemComponentEvent):
            raise self.processorInspected
        with self.assertRaises(ClassAccessEvent):
            raise self.processorInspected
        with self.assertRaises(ClassEvent):
            raise self.processorInspected
        with self.assertRaises(Event):
            raise self.processorInspected
        with self.assertRaises(Exception):
            raise self.processorInspected

    def test_scenario_serialization_pipeline(self):
        received = self.processorInspected

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = ProcessorInspected.__init_from_bytes__(received.to_bytes())
                received = ProcessorInspected.__init_from_json__(received.to_json())

        assert received == self.processorInspected
        assert received.checksum == self.processorInspected.checksum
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

        target = ProcessorInspected(readOnly=False)
        assert target.from_bytes(self.processorInspected.to_bytes()) == True
        assert target == self.processorInspected

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.processorInspected.to_dict()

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
            alteredProcessorInspected = ProcessorInspected(readOnly=False)
            assert alteredProcessorInspected.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredProcessorInspected.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.processorInspected.clone(readOnly=False)
        assert clone != self.processorInspected

        clone._uuid = self.processorInspected.uuid
        clone._instantiationDatetime = self.processorInspected.instantiationDatetime
        clone._lastModificationDatetime = self.processorInspected.lastModificationDatetime
        assert clone == self.processorInspected
        assert self.processorInspected.diff(clone) == {}

        clone.targetId = 88
        assert self.processorInspected.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = ProcessorInspected(readOnly=False)
        checksum = target.checksum
        corrupted = self.processorInspected.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.processorInspected.to_dict()) == True
        assert target.checksum == self.processorInspected.checksum

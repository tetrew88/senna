"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentRefreshed import *

class Test_systemComponentRefreshed_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentRefreshed

            attribute:
                systemComponentRefreshed: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentRefreshed(self, readOnly: bool = False):
        return SystemComponentRefreshed(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentRefreshed",
            event="system component refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentRefreshed",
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
            self.systemComponentRefreshed = self.build_systemComponentRefreshed()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentRefreshed.set_target_from_instance(source) == True
        assert self.systemComponentRefreshed.targetId == 55
        assert self.systemComponentRefreshed.targetClassUuid == source.uuid
        assert self.systemComponentRefreshed.targetComponentName == source.componentName
        assert self.systemComponentRefreshed.targetComponentType == source.componentType
        assert self.systemComponentRefreshed.targetSystemId == source.systemId

        assert self.systemComponentRefreshed.treat() == True
        assert self.systemComponentRefreshed.processed == True
        assert self.systemComponentRefreshed.untreat() == True
        assert self.systemComponentRefreshed.processed == False

        assert self.systemComponentRefreshed.lock() == True
        assert self.systemComponentRefreshed.set_target_from_instance(source) == False
        assert self.systemComponentRefreshed.update({"targetId": 1}) == False
        assert self.systemComponentRefreshed.unlock() == True
        assert self.systemComponentRefreshed.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentRefreshed
        except SystemComponentRefreshed as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemComponentRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentRefreshed
        with self.assertRaises(ClassEvent):
            raise self.systemComponentRefreshed
        with self.assertRaises(Event):
            raise self.systemComponentRefreshed
        with self.assertRaises(Exception):
            raise self.systemComponentRefreshed

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentRefreshed

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentRefreshed.__init_from_bytes__(received.to_bytes())
                received = SystemComponentRefreshed.__init_from_json__(received.to_json())

        assert received == self.systemComponentRefreshed
        assert received.checksum == self.systemComponentRefreshed.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentRefreshed(readOnly=False)
        assert target.from_bytes(self.systemComponentRefreshed.to_bytes()) == True
        assert target == self.systemComponentRefreshed

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentRefreshed.to_dict()

        for key, alteredValue in [
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentRefreshed = SystemComponentRefreshed(readOnly=False)
            assert alteredSystemComponentRefreshed.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentRefreshed.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentRefreshed.clone(readOnly=False)
        assert clone != self.systemComponentRefreshed

        clone._uuid = self.systemComponentRefreshed.uuid
        clone._instantiationDatetime = self.systemComponentRefreshed.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentRefreshed.lastModificationDatetime
        assert clone == self.systemComponentRefreshed
        assert self.systemComponentRefreshed.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentRefreshed.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentRefreshed(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentRefreshed.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentRefreshed.to_dict()) == True
        assert target.checksum == self.systemComponentRefreshed.checksum

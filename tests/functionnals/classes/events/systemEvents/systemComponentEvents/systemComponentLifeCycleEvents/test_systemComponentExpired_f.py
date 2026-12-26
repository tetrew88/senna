"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentExpired import *

class Test_systemComponentExpired_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentExpired

            attribute:
                systemComponentExpired: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentExpired(self, readOnly: bool = False):
        return SystemComponentExpired(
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
            eventType="systemComponentExpired",
            event="system component expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentExpired",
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
            self.systemComponentExpired = self.build_systemComponentExpired()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentExpired.set_target_from_instance(source) == True
        assert self.systemComponentExpired.targetId == 55
        assert self.systemComponentExpired.targetClassUuid == source.uuid
        assert self.systemComponentExpired.targetComponentName == source.componentName
        assert self.systemComponentExpired.targetComponentType == source.componentType
        assert self.systemComponentExpired.targetSystemId == source.systemId

        assert self.systemComponentExpired.treat() == True
        assert self.systemComponentExpired.processed == True
        assert self.systemComponentExpired.untreat() == True
        assert self.systemComponentExpired.processed == False

        assert self.systemComponentExpired.lock() == True
        assert self.systemComponentExpired.set_target_from_instance(source) == False
        assert self.systemComponentExpired.update({"targetId": 1}) == False
        assert self.systemComponentExpired.unlock() == True
        assert self.systemComponentExpired.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentExpired
        except SystemComponentExpired as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise self.systemComponentExpired
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise self.systemComponentExpired
        with self.assertRaises(ClassEvent):
            raise self.systemComponentExpired
        with self.assertRaises(Event):
            raise self.systemComponentExpired
        with self.assertRaises(Exception):
            raise self.systemComponentExpired

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentExpired

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentExpired.__init_from_bytes__(received.to_bytes())
                received = SystemComponentExpired.__init_from_json__(received.to_json())

        assert received == self.systemComponentExpired
        assert received.checksum == self.systemComponentExpired.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentExpired(readOnly=False)
        assert target.from_bytes(self.systemComponentExpired.to_bytes()) == True
        assert target == self.systemComponentExpired

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentExpired.to_dict()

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
            alteredSystemComponentExpired = SystemComponentExpired(readOnly=False)
            assert alteredSystemComponentExpired.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentExpired.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentExpired.clone(readOnly=False)
        assert clone != self.systemComponentExpired

        clone._uuid = self.systemComponentExpired.uuid
        clone._instantiationDatetime = self.systemComponentExpired.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentExpired.lastModificationDatetime
        assert clone == self.systemComponentExpired
        assert self.systemComponentExpired.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentExpired.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentExpired(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentExpired.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentExpired.to_dict()) == True
        assert target.checksum == self.systemComponentExpired.checksum

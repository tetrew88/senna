"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentUnlocked import *

class Test_systemComponentUnlocked_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentUnlocked

            attribute:
                systemComponentUnlocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentUnlocked(self, readOnly: bool = False):
        return SystemComponentUnlocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentUnlocked",
            event="system component unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUnlocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUnlocked",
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
            self.systemComponentUnlocked = self.build_systemComponentUnlocked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentUnlocked.set_target_from_instance(source) == True
        assert self.systemComponentUnlocked.targetId == 55
        assert self.systemComponentUnlocked.targetClassUuid == source.uuid
        assert self.systemComponentUnlocked.targetComponentName == source.componentName
        assert self.systemComponentUnlocked.targetComponentType == source.componentType
        assert self.systemComponentUnlocked.targetSystemId == source.systemId

        assert self.systemComponentUnlocked.treat() == True
        assert self.systemComponentUnlocked.processed == True
        assert self.systemComponentUnlocked.untreat() == True
        assert self.systemComponentUnlocked.processed == False

        assert self.systemComponentUnlocked.lock() == True
        assert self.systemComponentUnlocked.set_target_from_instance(source) == False
        assert self.systemComponentUnlocked.update({"targetId": 1}) == False
        assert self.systemComponentUnlocked.unlock() == True
        assert self.systemComponentUnlocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentUnlocked
        except SystemComponentUnlocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemComponentUnlocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemComponentUnlocked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentUnlocked
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentUnlocked
        with self.assertRaises(ClassEvent):
            raise self.systemComponentUnlocked
        with self.assertRaises(Event):
            raise self.systemComponentUnlocked
        with self.assertRaises(Exception):
            raise self.systemComponentUnlocked

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentUnlocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentUnlocked.__init_from_bytes__(received.to_bytes())
                received = SystemComponentUnlocked.__init_from_json__(received.to_json())

        assert received == self.systemComponentUnlocked
        assert received.checksum == self.systemComponentUnlocked.checksum
        assert received.stateName == "readOnly"
        assert received.oldState == "False"
        assert received.newState == "True"
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentUnlocked(readOnly=False)
        assert target.from_bytes(self.systemComponentUnlocked.to_bytes()) == True
        assert target == self.systemComponentUnlocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentUnlocked.to_dict()

        for key, alteredValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257)
        ]:
            alteredSystemComponentUnlocked = SystemComponentUnlocked(readOnly=False)
            assert alteredSystemComponentUnlocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentUnlocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentUnlocked.clone(readOnly=False)
        assert clone != self.systemComponentUnlocked

        clone._uuid = self.systemComponentUnlocked.uuid
        clone._instantiationDatetime = self.systemComponentUnlocked.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentUnlocked.lastModificationDatetime
        assert clone == self.systemComponentUnlocked
        assert self.systemComponentUnlocked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentUnlocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentUnlocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentUnlocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentUnlocked.to_dict()) == True
        assert target.checksum == self.systemComponentUnlocked.checksum

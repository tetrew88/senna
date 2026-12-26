"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentLocked import *

class Test_systemComponentLocked_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentLocked

            attribute:
                systemComponentLocked: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentLocked(self, readOnly: bool = False):
        return SystemComponentLocked(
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
            eventType="systemComponentLocked",
            event="system component locked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentLocked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentLocked",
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
            self.systemComponentLocked = self.build_systemComponentLocked()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentLocked.set_target_from_instance(source) == True
        assert self.systemComponentLocked.targetId == 55
        assert self.systemComponentLocked.targetClassUuid == source.uuid
        assert self.systemComponentLocked.targetComponentName == source.componentName
        assert self.systemComponentLocked.targetComponentType == source.componentType
        assert self.systemComponentLocked.targetSystemId == source.systemId

        assert self.systemComponentLocked.treat() == True
        assert self.systemComponentLocked.processed == True
        assert self.systemComponentLocked.untreat() == True
        assert self.systemComponentLocked.processed == False

        assert self.systemComponentLocked.lock() == True
        assert self.systemComponentLocked.set_target_from_instance(source) == False
        assert self.systemComponentLocked.update({"targetId": 1}) == False
        assert self.systemComponentLocked.unlock() == True
        assert self.systemComponentLocked.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentLocked
        except SystemComponentLocked as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateChanged):
            raise self.systemComponentLocked
        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemComponentLocked
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentLocked
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentLocked
        with self.assertRaises(ClassEvent):
            raise self.systemComponentLocked
        with self.assertRaises(Event):
            raise self.systemComponentLocked
        with self.assertRaises(Exception):
            raise self.systemComponentLocked

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentLocked

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentLocked.__init_from_bytes__(received.to_bytes())
                received = SystemComponentLocked.__init_from_json__(received.to_json())

        assert received == self.systemComponentLocked
        assert received.checksum == self.systemComponentLocked.checksum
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

        target = SystemComponentLocked(readOnly=False)
        assert target.from_bytes(self.systemComponentLocked.to_bytes()) == True
        assert target == self.systemComponentLocked

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentLocked.to_dict()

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
            alteredSystemComponentLocked = SystemComponentLocked(readOnly=False)
            assert alteredSystemComponentLocked.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentLocked.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentLocked.clone(readOnly=False)
        assert clone != self.systemComponentLocked

        clone._uuid = self.systemComponentLocked.uuid
        clone._instantiationDatetime = self.systemComponentLocked.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentLocked.lastModificationDatetime
        assert clone == self.systemComponentLocked
        assert self.systemComponentLocked.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentLocked.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentLocked(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentLocked.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentLocked.to_dict()) == True
        assert target.checksum == self.systemComponentLocked.checksum

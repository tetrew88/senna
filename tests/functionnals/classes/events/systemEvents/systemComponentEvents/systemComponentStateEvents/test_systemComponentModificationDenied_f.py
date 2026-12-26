"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentModificationDenied import *

class Test_systemComponentModificationDenied_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentModificationDenied

            attribute:
                systemComponentModificationDenied: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
    """

    def build_systemComponentModificationDenied(self, readOnly: bool = False):
        return SystemComponentModificationDenied(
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
            eventType="systemComponentModificationDenied",
            event="system component modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentModificationDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentModificationDenied",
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
            self.systemComponentModificationDenied = self.build_systemComponentModificationDenied()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentModificationDenied.set_target_from_instance(source) == True
        assert self.systemComponentModificationDenied.targetId == 55
        assert self.systemComponentModificationDenied.targetClassUuid == source.uuid
        assert self.systemComponentModificationDenied.targetComponentName == source.componentName
        assert self.systemComponentModificationDenied.targetComponentType == source.componentType
        assert self.systemComponentModificationDenied.targetSystemId == source.systemId

        assert self.systemComponentModificationDenied.treat() == True
        assert self.systemComponentModificationDenied.processed == True
        assert self.systemComponentModificationDenied.untreat() == True
        assert self.systemComponentModificationDenied.processed == False

        assert self.systemComponentModificationDenied.lock() == True
        assert self.systemComponentModificationDenied.set_target_from_instance(source) == False
        assert self.systemComponentModificationDenied.update({"targetId": 1}) == False
        assert self.systemComponentModificationDenied.unlock() == True
        assert self.systemComponentModificationDenied.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentModificationDenied
        except SystemComponentModificationDenied as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(SystemComponentStateEvent):
            raise self.systemComponentModificationDenied
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentModificationDenied
        with self.assertRaises(ClassStateEvent):
            raise self.systemComponentModificationDenied
        with self.assertRaises(ClassEvent):
            raise self.systemComponentModificationDenied
        with self.assertRaises(Event):
            raise self.systemComponentModificationDenied
        with self.assertRaises(Exception):
            raise self.systemComponentModificationDenied

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentModificationDenied

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentModificationDenied.__init_from_bytes__(received.to_bytes())
                received = SystemComponentModificationDenied.__init_from_json__(received.to_json())

        assert received == self.systemComponentModificationDenied
        assert received.checksum == self.systemComponentModificationDenied.checksum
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

        target = SystemComponentModificationDenied(readOnly=False)
        assert target.from_bytes(self.systemComponentModificationDenied.to_bytes()) == True
        assert target == self.systemComponentModificationDenied

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentModificationDenied.to_dict()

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
            alteredSystemComponentModificationDenied = SystemComponentModificationDenied(readOnly=False)
            assert alteredSystemComponentModificationDenied.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentModificationDenied.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentModificationDenied.clone(readOnly=False)
        assert clone != self.systemComponentModificationDenied

        clone._uuid = self.systemComponentModificationDenied.uuid
        clone._instantiationDatetime = self.systemComponentModificationDenied.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentModificationDenied.lastModificationDatetime
        assert clone == self.systemComponentModificationDenied
        assert self.systemComponentModificationDenied.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentModificationDenied.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentModificationDenied(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentModificationDenied.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentModificationDenied.to_dict()) == True
        assert target.checksum == self.systemComponentModificationDenied.checksum

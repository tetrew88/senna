"""extra import"""
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentError import *
from classes.systems.systemComponents.mainSystemComponent import *

class Test_systemComponentError_f(unittest.TestCase):
    """
        functional testing class of the SystemComponentError

            attribute:
                systemComponentError: class to test

            test scenarios:
                lifecycle_and_target_binding
                exception_raising_and_catching
                serialization_pipeline
                checksum_integrity
                clone_and_diff_tracking
                failed_loading_then_successful_loading
                main_version_of_the_class
    """

    def build_systemComponentError(self, readOnly: bool = False):
        return SystemComponentError(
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
            eventType="systemComponentError",
            event="system component error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentError",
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
            self.systemComponentError = self.build_systemComponentError()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_scenario_lifecycle_and_target_binding(self):
        source = self.build_source()
        assert self.systemComponentError.set_target_from_instance(source) == True
        assert self.systemComponentError.targetId == 55
        assert self.systemComponentError.targetClassUuid == source.uuid
        assert self.systemComponentError.targetComponentName == source.componentName
        assert self.systemComponentError.targetComponentType == source.componentType
        assert self.systemComponentError.targetSystemId == source.systemId

        assert self.systemComponentError.treat() == True
        assert self.systemComponentError.processed == True
        assert self.systemComponentError.untreat() == True
        assert self.systemComponentError.processed == False

        assert self.systemComponentError.lock() == True
        assert self.systemComponentError.set_target_from_instance(source) == False
        assert self.systemComponentError.update({"targetId": 1}) == False
        assert self.systemComponentError.unlock() == True
        assert self.systemComponentError.update({"targetId": 1}) == True

    def test_scenario_exception_raising_and_catching(self):
        try:
            raise self.systemComponentError
        except SystemComponentError as caughtException:
            assert caughtException.id == 1
            assert "targetId: 42" in str(caughtException)

        with self.assertRaises(ClassError):
            raise self.systemComponentError
        with self.assertRaises(Error):
            raise self.systemComponentError
        with self.assertRaises(SystemComponentEvent):
            raise self.systemComponentError
        with self.assertRaises(ClassEvent):
            raise self.systemComponentError
        with self.assertRaises(Event):
            raise self.systemComponentError
        with self.assertRaises(Exception):
            raise self.systemComponentError

    def test_scenario_serialization_pipeline(self):
        received = self.systemComponentError

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = SystemComponentError.__init_from_bytes__(received.to_bytes())
                received = SystemComponentError.__init_from_json__(received.to_json())

        assert received == self.systemComponentError
        assert received.checksum == self.systemComponentError.checksum
        assert received.targetComponentName == "test component"
        assert received.targetComponentType == "graphicCard"
        assert received.targetSystemId == 7
        assert received.targetId == 42
        assert received.targetClassUuid == "test-target-uuid-1234"
        assert received.targetClassName == "TestTarget"
        assert received.targetClassId == 10
        assert received.targetClassCode == 256

        target = SystemComponentError(readOnly=False)
        assert target.from_bytes(self.systemComponentError.to_bytes()) == True
        assert target == self.systemComponentError

    def test_scenario_checksum_integrity(self):
        transmittedDict = self.systemComponentError.to_dict()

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
            alteredSystemComponentError = SystemComponentError(readOnly=False)
            assert alteredSystemComponentError.from_dict(transmittedDict | {key: alteredValue}) == True
            assert alteredSystemComponentError.checksum != transmittedDict["checksum"]

    def test_scenario_clone_and_diff_tracking(self):
        clone = self.systemComponentError.clone(readOnly=False)
        assert clone != self.systemComponentError

        clone._uuid = self.systemComponentError.uuid
        clone._instantiationDatetime = self.systemComponentError.instantiationDatetime
        clone._lastModificationDatetime = self.systemComponentError.lastModificationDatetime
        assert clone == self.systemComponentError
        assert self.systemComponentError.diff(clone) == {}

        clone.targetId = 88
        assert self.systemComponentError.diff(clone)["targetId"] == {"old": 42, "new": 88}

    def test_scenario_failed_loading_then_successful_loading(self):
        target = SystemComponentError(readOnly=False)
        checksum = target.checksum
        corrupted = self.systemComponentError.to_dict() | {"lastModificationDatetimeIsoFormat": "corrupted"}

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(self.systemComponentError.to_dict()) == True
        assert target.checksum == self.systemComponentError.checksum

    def test_scenario_main_version_of_the_class(self):
        # the instance of the computer in progress can also be the target
        mainInstance = MainSystemComponent(id=70)
        assert self.systemComponentError.set_target_from_instance(mainInstance) == True
        assert self.systemComponentError.targetId == 70
        assert self.systemComponentError.targetClassName == "MainSystemComponent"
        assert self.systemComponentError.isConform == True

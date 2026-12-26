"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemState import *

class Test_failedChangeSystemState_u(unittest.TestCase):
    """
        testing class of the FailedChangeSystemState

            attribute:
                failedChangeSystemState: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedChangeSystemState(self, readOnly: bool = False):
        return FailedChangeSystemState(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedChangeSystemState",
            event="failed change system state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemState",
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
            self.failedChangeSystemState = self.build_failedChangeSystemState()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeSystemState, FailedChangeSystemState)
        assert isinstance(self.failedChangeSystemState, SystemStateError)
        assert isinstance(self.failedChangeSystemState, SystemError)
        assert isinstance(self.failedChangeSystemState, SystemEvent)
        assert isinstance(self.failedChangeSystemState, ClassStateError)
        assert isinstance(self.failedChangeSystemState, ClassStateEvent)
        assert isinstance(self.failedChangeSystemState, ClassError)
        assert isinstance(self.failedChangeSystemState, ClassEvent)
        assert isinstance(self.failedChangeSystemState, Error)
        assert isinstance(self.failedChangeSystemState, Event)
        assert isinstance(self.failedChangeSystemState, MainClass)
        assert isinstance(self.failedChangeSystemState, Exception)

        assert self.failedChangeSystemState.id == 1
        assert self.failedChangeSystemState.stateName == "readOnly"
        assert self.failedChangeSystemState.oldState == "False"
        assert self.failedChangeSystemState.newState == "True"
        assert self.failedChangeSystemState.targetSystemName == "office-computer"
        assert self.failedChangeSystemState.targetSystemMachine == "AMD64"
        assert self.failedChangeSystemState.targetSystemComponentCount == 4
        assert self.failedChangeSystemState.targetId == 42
        assert self.failedChangeSystemState.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeSystemState.targetClassName == "TestTarget"
        assert self.failedChangeSystemState.targetClassId == 10
        assert self.failedChangeSystemState.targetClassCode == 256
        assert self.failedChangeSystemState.eventType == "failedChangeSystemState"
        assert self.failedChangeSystemState.event == "failed change system state"
        assert self.failedChangeSystemState.classType == "FailedChangeSystemState"
        assert self.failedChangeSystemState.className == "FailedChangeSystemState"
        assert self.failedChangeSystemState.isConform == True

    def test_creation(self):
        defaultFailedChangeSystemState = FailedChangeSystemState()
        assert defaultFailedChangeSystemState.id == 0
        assert defaultFailedChangeSystemState.readOnly == True
        assert defaultFailedChangeSystemState.stateName == ""
        assert defaultFailedChangeSystemState.oldState == ""
        assert defaultFailedChangeSystemState.newState == ""
        assert defaultFailedChangeSystemState.targetSystemName == ""
        assert defaultFailedChangeSystemState.targetSystemMachine == ""
        assert defaultFailedChangeSystemState.targetSystemComponentCount == 0
        assert defaultFailedChangeSystemState.targetId == 0
        assert defaultFailedChangeSystemState.targetClassUuid == ""
        assert defaultFailedChangeSystemState.targetClassName == ""
        assert defaultFailedChangeSystemState.targetClassId == 0
        assert defaultFailedChangeSystemState.targetClassCode == 0
        assert defaultFailedChangeSystemState.eventType == "systemStateError"
        assert defaultFailedChangeSystemState.event == "failed change system state"
        assert defaultFailedChangeSystemState.eventCode == 500
        assert defaultFailedChangeSystemState.eventLevel == 2
        assert defaultFailedChangeSystemState.classType == "FailedChangeSystemState"
        assert defaultFailedChangeSystemState.className == "FailedChangeSystemState"
        assert defaultFailedChangeSystemState.isConform == True

        with self.assertRaises(FailedChangeSystemState):
            raise defaultFailedChangeSystemState
        with self.assertRaises(SystemStateError):
            raise defaultFailedChangeSystemState
        with self.assertRaises(SystemError):
            raise defaultFailedChangeSystemState
        with self.assertRaises(SystemEvent):
            raise defaultFailedChangeSystemState
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeSystemState
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeSystemState
        with self.assertRaises(ClassError):
            raise defaultFailedChangeSystemState
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeSystemState
        with self.assertRaises(Error):
            raise defaultFailedChangeSystemState
        with self.assertRaises(Event):
            raise defaultFailedChangeSystemState

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                FailedChangeSystemState(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeSystemState.to_dict()
        createdFailedChangeSystemState = FailedChangeSystemState.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeSystemState, FailedChangeSystemState)
        assert createdFailedChangeSystemState == self.failedChangeSystemState
        assert createdFailedChangeSystemState.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeSystemState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemState.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeSystemState = FailedChangeSystemState.__init_from_json__(self.failedChangeSystemState.to_json())
        assert isinstance(createdFailedChangeSystemState, FailedChangeSystemState)
        assert createdFailedChangeSystemState == self.failedChangeSystemState

        with self.assertRaises(TypeError):
            FailedChangeSystemState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemState.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeSystemState = FailedChangeSystemState.__init_from_bytes__(self.failedChangeSystemState.to_bytes())
        assert isinstance(createdFailedChangeSystemState, FailedChangeSystemState)
        assert createdFailedChangeSystemState == self.failedChangeSystemState

        with self.assertRaises(TypeError):
            FailedChangeSystemState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemState.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedChangeSystemState, attributeName, newValue)
            assert getattr(self.failedChangeSystemState, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeSystemState, attributeName, badValue)
            assert getattr(self.failedChangeSystemState, attributeName) == newValue

            self.failedChangeSystemState.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeSystemState, attributeName, newValue)
            self.failedChangeSystemState.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeSystemState.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedChangeSystemState, attributeName)
            setattr(self.failedChangeSystemState, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeSystemState, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeSystemState.check_attributes_conformity() == False
            assert self.failedChangeSystemState.isConform == False
            assert str(self.failedChangeSystemState) == NOT_CONFORM_TEXT

            setattr(self.failedChangeSystemState, f"_{attributeName}", value)
            assert getattr(self.failedChangeSystemState, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeSystemState.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeSystemState.set_target_from_instance(source) == True
        assert self.failedChangeSystemState.targetId == 55
        assert self.failedChangeSystemState.targetClassUuid == source.uuid
        assert self.failedChangeSystemState.targetClassName == source.className
        assert self.failedChangeSystemState.targetClassId == 12
        assert self.failedChangeSystemState.targetClassCode == 0x120
        assert self.failedChangeSystemState.targetSystemName == source.systemName
        assert self.failedChangeSystemState.targetSystemMachine == source.systemMachine
        assert self.failedChangeSystemState.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedChangeSystemState.set_target_from_instance(badSource) == False
        assert self.failedChangeSystemState.targetId == 55

        source._systemName = 123
        assert self.failedChangeSystemState.set_target_from_instance(source) == False

        self.failedChangeSystemState.lock()
        assert self.failedChangeSystemState.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedChangeSystemState.set_target_from_system(source) == True
        assert self.failedChangeSystemState.targetId == 55
        assert self.failedChangeSystemState.targetClassUuid == source.uuid
        assert self.failedChangeSystemState.targetClassName == source.className
        assert self.failedChangeSystemState.targetClassId == 12
        assert self.failedChangeSystemState.targetClassCode == 0x120
        assert self.failedChangeSystemState.targetSystemName == source.systemName
        assert self.failedChangeSystemState.targetSystemMachine == source.systemMachine
        assert self.failedChangeSystemState.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedChangeSystemState.set_target_from_system(badSource) == False
        assert self.failedChangeSystemState.targetId == 55

        source._systemName = 123
        assert self.failedChangeSystemState.set_target_from_system(source) == False

        self.failedChangeSystemState.lock()
        assert self.failedChangeSystemState.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeSystemState.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.failedChangeSystemState.stateName == "isActive"
        assert self.failedChangeSystemState.oldState == "old"
        assert self.failedChangeSystemState.newState == "new"
        assert self.failedChangeSystemState.targetSystemName == "new-computer"
        assert self.failedChangeSystemState.targetSystemMachine == "arm64"
        assert self.failedChangeSystemState.targetSystemComponentCount == 5
        assert self.failedChangeSystemState.targetId == 43
        assert self.failedChangeSystemState.targetClassUuid == "new-target-uuid"
        assert self.failedChangeSystemState.targetClassName == "NewTarget"
        assert self.failedChangeSystemState.targetClassId == 11
        assert self.failedChangeSystemState.targetClassCode == 257
        assert self.failedChangeSystemState.description == "updated"

        assert self.failedChangeSystemState.update({"unknownKey": 1}) == False
        assert self.failedChangeSystemState.update("not_a_dict") == False
        assert self.failedChangeSystemState.update({"readOnly": True}) == True
        assert self.failedChangeSystemState.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeSystemState.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedChangeSystemState.checksum
        assert "checksum" not in self.failedChangeSystemState.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeSystemState(readOnly=False)
        assert target.from_dict(self.failedChangeSystemState.to_dict()) == True
        assert target == self.failedChangeSystemState

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeSystemState.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeSystemState.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeSystemState)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.failedChangeSystemState.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeSystemState.uuid == "restored-uuid"
        assert self.failedChangeSystemState.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeSystemState.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeSystemState.checksum
        assert self.failedChangeSystemState.restore_identity({}) == False
        assert self.failedChangeSystemState.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeSystemState.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeSystemState.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeSystemState.clone()
            assert clone.uuid != self.failedChangeSystemState.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeSystemState.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeSystemState = self.build_failedChangeSystemState(readOnly=True)
        assert lockedFailedChangeSystemState.unlock() == True
        assert lockedFailedChangeSystemState.instanceVersion == 2
        assert lockedFailedChangeSystemState.unlock() == False
        assert lockedFailedChangeSystemState.instanceVersion == 2

"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedChangeSystemComponentState import *

class Test_failedChangeSystemComponentState_u(unittest.TestCase):
    """
        testing class of the FailedChangeSystemComponentState

            attribute:
                failedChangeSystemComponentState: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedChangeSystemComponentState(self, readOnly: bool = False):
        return FailedChangeSystemComponentState(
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
            eventType="failedChangeSystemComponentState",
            event="failed change system component state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemComponentState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemComponentState",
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
            self.failedChangeSystemComponentState = self.build_failedChangeSystemComponentState()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeSystemComponentState, FailedChangeSystemComponentState)
        assert isinstance(self.failedChangeSystemComponentState, SystemComponentStateError)
        assert isinstance(self.failedChangeSystemComponentState, SystemComponentError)
        assert isinstance(self.failedChangeSystemComponentState, SystemComponentEvent)
        assert isinstance(self.failedChangeSystemComponentState, ClassStateError)
        assert isinstance(self.failedChangeSystemComponentState, ClassStateEvent)
        assert isinstance(self.failedChangeSystemComponentState, ClassError)
        assert isinstance(self.failedChangeSystemComponentState, ClassEvent)
        assert isinstance(self.failedChangeSystemComponentState, Error)
        assert isinstance(self.failedChangeSystemComponentState, Event)
        assert isinstance(self.failedChangeSystemComponentState, MainClass)
        assert isinstance(self.failedChangeSystemComponentState, Exception)

        assert self.failedChangeSystemComponentState.id == 1
        assert self.failedChangeSystemComponentState.stateName == "readOnly"
        assert self.failedChangeSystemComponentState.oldState == "False"
        assert self.failedChangeSystemComponentState.newState == "True"
        assert self.failedChangeSystemComponentState.targetComponentName == "test component"
        assert self.failedChangeSystemComponentState.targetComponentType == "graphicCard"
        assert self.failedChangeSystemComponentState.targetSystemId == 7
        assert self.failedChangeSystemComponentState.targetId == 42
        assert self.failedChangeSystemComponentState.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeSystemComponentState.targetClassName == "TestTarget"
        assert self.failedChangeSystemComponentState.targetClassId == 10
        assert self.failedChangeSystemComponentState.targetClassCode == 256
        assert self.failedChangeSystemComponentState.eventType == "failedChangeSystemComponentState"
        assert self.failedChangeSystemComponentState.event == "failed change system component state"
        assert self.failedChangeSystemComponentState.classType == "FailedChangeSystemComponentState"
        assert self.failedChangeSystemComponentState.className == "FailedChangeSystemComponentState"
        assert self.failedChangeSystemComponentState.isConform == True

    def test_creation(self):
        defaultFailedChangeSystemComponentState = FailedChangeSystemComponentState()
        assert defaultFailedChangeSystemComponentState.id == 0
        assert defaultFailedChangeSystemComponentState.readOnly == True
        assert defaultFailedChangeSystemComponentState.stateName == ""
        assert defaultFailedChangeSystemComponentState.oldState == ""
        assert defaultFailedChangeSystemComponentState.newState == ""
        assert defaultFailedChangeSystemComponentState.targetComponentName == ""
        assert defaultFailedChangeSystemComponentState.targetComponentType == ""
        assert defaultFailedChangeSystemComponentState.targetSystemId == 0
        assert defaultFailedChangeSystemComponentState.targetId == 0
        assert defaultFailedChangeSystemComponentState.targetClassUuid == ""
        assert defaultFailedChangeSystemComponentState.targetClassName == ""
        assert defaultFailedChangeSystemComponentState.targetClassId == 0
        assert defaultFailedChangeSystemComponentState.targetClassCode == 0
        assert defaultFailedChangeSystemComponentState.eventType == "systemComponentStateError"
        assert defaultFailedChangeSystemComponentState.event == "failed change system component state"
        assert defaultFailedChangeSystemComponentState.eventCode == 500
        assert defaultFailedChangeSystemComponentState.eventLevel == 2
        assert defaultFailedChangeSystemComponentState.classType == "FailedChangeSystemComponentState"
        assert defaultFailedChangeSystemComponentState.className == "FailedChangeSystemComponentState"
        assert defaultFailedChangeSystemComponentState.isConform == True

        with self.assertRaises(FailedChangeSystemComponentState):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(ClassError):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(Error):
            raise defaultFailedChangeSystemComponentState
        with self.assertRaises(Event):
            raise defaultFailedChangeSystemComponentState

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                FailedChangeSystemComponentState(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeSystemComponentState.to_dict()
        createdFailedChangeSystemComponentState = FailedChangeSystemComponentState.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeSystemComponentState, FailedChangeSystemComponentState)
        assert createdFailedChangeSystemComponentState == self.failedChangeSystemComponentState
        assert createdFailedChangeSystemComponentState.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeSystemComponentState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemComponentState.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeSystemComponentState = FailedChangeSystemComponentState.__init_from_json__(self.failedChangeSystemComponentState.to_json())
        assert isinstance(createdFailedChangeSystemComponentState, FailedChangeSystemComponentState)
        assert createdFailedChangeSystemComponentState == self.failedChangeSystemComponentState

        with self.assertRaises(TypeError):
            FailedChangeSystemComponentState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemComponentState.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeSystemComponentState = FailedChangeSystemComponentState.__init_from_bytes__(self.failedChangeSystemComponentState.to_bytes())
        assert isinstance(createdFailedChangeSystemComponentState, FailedChangeSystemComponentState)
        assert createdFailedChangeSystemComponentState == self.failedChangeSystemComponentState

        with self.assertRaises(TypeError):
            FailedChangeSystemComponentState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeSystemComponentState.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedChangeSystemComponentState, attributeName, newValue)
            assert getattr(self.failedChangeSystemComponentState, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeSystemComponentState, attributeName, badValue)
            assert getattr(self.failedChangeSystemComponentState, attributeName) == newValue

            self.failedChangeSystemComponentState.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeSystemComponentState, attributeName, newValue)
            self.failedChangeSystemComponentState.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeSystemComponentState.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedChangeSystemComponentState, attributeName)
            setattr(self.failedChangeSystemComponentState, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeSystemComponentState, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeSystemComponentState.check_attributes_conformity() == False
            assert self.failedChangeSystemComponentState.isConform == False
            assert str(self.failedChangeSystemComponentState) == NOT_CONFORM_TEXT

            setattr(self.failedChangeSystemComponentState, f"_{attributeName}", value)
            assert getattr(self.failedChangeSystemComponentState, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeSystemComponentState.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeSystemComponentState.set_target_from_instance(source) == True
        assert self.failedChangeSystemComponentState.targetId == 55
        assert self.failedChangeSystemComponentState.targetClassUuid == source.uuid
        assert self.failedChangeSystemComponentState.targetClassName == source.className
        assert self.failedChangeSystemComponentState.targetClassId == 12
        assert self.failedChangeSystemComponentState.targetClassCode == 0x120
        assert self.failedChangeSystemComponentState.targetComponentName == source.componentName
        assert self.failedChangeSystemComponentState.targetComponentType == source.componentType
        assert self.failedChangeSystemComponentState.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedChangeSystemComponentState.set_target_from_instance(badSource) == False
        assert self.failedChangeSystemComponentState.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemComponentState.set_target_from_instance(source) == False

        self.failedChangeSystemComponentState.lock()
        assert self.failedChangeSystemComponentState.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeSystemComponentState.set_target_from_component(source) == True
        assert self.failedChangeSystemComponentState.targetId == 55
        assert self.failedChangeSystemComponentState.targetClassUuid == source.uuid
        assert self.failedChangeSystemComponentState.targetClassName == source.className
        assert self.failedChangeSystemComponentState.targetClassId == 12
        assert self.failedChangeSystemComponentState.targetClassCode == 0x120
        assert self.failedChangeSystemComponentState.targetComponentName == source.componentName
        assert self.failedChangeSystemComponentState.targetComponentType == source.componentType
        assert self.failedChangeSystemComponentState.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedChangeSystemComponentState.set_target_from_component(badSource) == False
        assert self.failedChangeSystemComponentState.targetId == 55

        source._componentName = 123
        assert self.failedChangeSystemComponentState.set_target_from_component(source) == False

        self.failedChangeSystemComponentState.lock()
        assert self.failedChangeSystemComponentState.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeSystemComponentState.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.failedChangeSystemComponentState.stateName == "isActive"
        assert self.failedChangeSystemComponentState.oldState == "old"
        assert self.failedChangeSystemComponentState.newState == "new"
        assert self.failedChangeSystemComponentState.targetComponentName == "new component"
        assert self.failedChangeSystemComponentState.targetComponentType == "soundCard"
        assert self.failedChangeSystemComponentState.targetSystemId == 8
        assert self.failedChangeSystemComponentState.targetId == 43
        assert self.failedChangeSystemComponentState.targetClassUuid == "new-target-uuid"
        assert self.failedChangeSystemComponentState.targetClassName == "NewTarget"
        assert self.failedChangeSystemComponentState.targetClassId == 11
        assert self.failedChangeSystemComponentState.targetClassCode == 257
        assert self.failedChangeSystemComponentState.description == "updated"

        assert self.failedChangeSystemComponentState.update({"unknownKey": 1}) == False
        assert self.failedChangeSystemComponentState.update("not_a_dict") == False
        assert self.failedChangeSystemComponentState.update({"readOnly": True}) == True
        assert self.failedChangeSystemComponentState.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeSystemComponentState.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedChangeSystemComponentState.checksum
        assert "checksum" not in self.failedChangeSystemComponentState.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeSystemComponentState(readOnly=False)
        assert target.from_dict(self.failedChangeSystemComponentState.to_dict()) == True
        assert target == self.failedChangeSystemComponentState

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeSystemComponentState.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeSystemComponentState.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeSystemComponentState)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.failedChangeSystemComponentState.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeSystemComponentState.uuid == "restored-uuid"
        assert self.failedChangeSystemComponentState.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeSystemComponentState.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeSystemComponentState.checksum
        assert self.failedChangeSystemComponentState.restore_identity({}) == False
        assert self.failedChangeSystemComponentState.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeSystemComponentState.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeSystemComponentState.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeSystemComponentState.clone()
            assert clone.uuid != self.failedChangeSystemComponentState.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeSystemComponentState.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeSystemComponentState = self.build_failedChangeSystemComponentState(readOnly=True)
        assert lockedFailedChangeSystemComponentState.unlock() == True
        assert lockedFailedChangeSystemComponentState.instanceVersion == 2
        assert lockedFailedChangeSystemComponentState.unlock() == False
        assert lockedFailedChangeSystemComponentState.instanceVersion == 2

"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateEvent import *

class Test_classStateEvent_u(unittest.TestCase):
    """
        testing class of the ClassStateEvent

            attribute:
                classStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classStateEvent = ClassStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateEvent",
            event="class state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classStateEvent, ClassStateEvent)
        assert isinstance(self.classStateEvent, ClassEvent)
        assert isinstance(self.classStateEvent, Event)
        assert isinstance(self.classStateEvent, MainClass)
        assert isinstance(self.classStateEvent, Exception)

        assert self.classStateEvent.id == 1
        assert self.classStateEvent.stateName == "isActive"
        assert self.classStateEvent.oldState == "False"
        assert self.classStateEvent.newState == "True"
        assert self.classStateEvent.targetId == 42
        assert self.classStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classStateEvent.eventType == "classStateEvent"
        assert self.classStateEvent.classType == "ClassStateEvent"
        assert self.classStateEvent.className == "ClassStateEvent"
        assert self.classStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "classStateEvent"
        assert defaultEvent.event == "class state event"
        assert defaultEvent.classType == "ClassStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            ClassStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            ClassStateEvent(newState=123)
        with self.assertRaises(TypeError):
            ClassStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classStateEvent.to_dict()
        createdEvent = ClassStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classStateEvent.to_json()
        createdEvent = ClassStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.stateName == self.classStateEvent.stateName
        assert createdEvent.oldState == self.classStateEvent.oldState
        assert createdEvent.newState == self.classStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classStateEvent.to_bytes()
        createdEvent = ClassStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.stateName == self.classStateEvent.stateName
        assert createdEvent.oldState == self.classStateEvent.oldState
        assert createdEvent.newState == self.classStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.classStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.classStateEvent.stateName = "readOnly"
        assert self.classStateEvent.stateName == "readOnly"

        self.classStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStateEvent.stateName = "blocked"
        self.classStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classStateEvent.stateName = 123

    def test_oldState(self):
        assert self.classStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.classStateEvent.oldState = "1"
        assert self.classStateEvent.oldState == "1"

        self.classStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStateEvent.oldState = "blocked"
        self.classStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classStateEvent.oldState = 123

    def test_newState(self):
        assert self.classStateEvent.newState == "True"

    def test_newState_setter(self):
        self.classStateEvent.newState = "3"
        assert self.classStateEvent.newState == "3"

        self.classStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStateEvent.newState = "blocked"
        self.classStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.classStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.classStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.classStateEvent, "_stateName", new=123):
            assert self.classStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.classStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.classStateEvent, "_oldState", new=123):
            assert self.classStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.classStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.classStateEvent, "_newState", new=123):
            assert self.classStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classStateEvent.check_attributes_conformity() == False

        with patch.object(self.classStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.classStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classStateEvent.update(updateData) == True
        assert self.classStateEvent.id == 99
        assert self.classStateEvent.stateName == "classLevel"
        assert self.classStateEvent.oldState == "1"
        assert self.classStateEvent.newState == "3"
        assert self.classStateEvent.targetId == 88

        assert self.classStateEvent.update(False) == False
        assert self.classStateEvent.update({"unknownOnly": 123}) == False

        self.classStateEvent._readOnly = True
        assert self.classStateEvent.update(updateData) == False
        self.classStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classStateEvent, 'check_conformity', return_value=False):
            assert self.classStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.classStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.classStateEvent.from_dict(data) == True
        assert self.classStateEvent.stateName == "priority"
        assert self.classStateEvent.oldState == "0"
        assert self.classStateEvent.newState == "2"

        assert self.classStateEvent.from_dict(False) == False
        assert self.classStateEvent.from_dict({"bad": "dict"}) == False

        self.classStateEvent._readOnly = True
        assert self.classStateEvent.from_dict(data) == False
        self.classStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.classStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classStateEvent, 'check_conformity', return_value=False):
            assert str(self.classStateEvent) == "class not conform"


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateEvent_identity",
            event="class state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassStateEvent_identity",
            description="instance of class state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class state event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                ClassStateEvent.__init_from_dict__(instance.to_dict()),
                ClassStateEvent.__init_from_json__(instance.to_json()),
                ClassStateEvent.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags

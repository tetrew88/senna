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
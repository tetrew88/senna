"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classStateChanged import *

class Test_classStateChanged_u(unittest.TestCase):
    """
        testing class of the ClassStateChanged

            attribute:
                classStateChanged: class to test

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
        self.classStateChanged = ClassStateChanged(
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
            eventType="classStateChanged",
            event="class state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )


    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classStateChanged, ClassStateChanged)
        assert isinstance(self.classStateChanged, ClassEvent)
        assert isinstance(self.classStateChanged, Event)
        assert isinstance(self.classStateChanged, MainClass)
        assert isinstance(self.classStateChanged, Exception)

        assert self.classStateChanged.id == 1
        assert self.classStateChanged.stateName == "isActive"
        assert self.classStateChanged.oldState == "False"
        assert self.classStateChanged.newState == "True"
        assert self.classStateChanged.targetId == 42
        assert self.classStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.classStateChanged.targetClassName == "TestTargetClass"
        assert self.classStateChanged.targetClassId == 10
        assert self.classStateChanged.targetClassCode == 0x100
        assert self.classStateChanged.eventType == "classStateChanged"
        assert self.classStateChanged.event == "class state changed"
        assert self.classStateChanged.classType == "ClassStateChanged"
        assert self.classStateChanged.className == "ClassStateChanged"
        assert self.classStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassStateChanged = ClassStateChanged(readOnly=False)
        assert defaultClassStateChanged.id == 0
        assert defaultClassStateChanged.stateName == ""
        assert defaultClassStateChanged.oldState == ""
        assert defaultClassStateChanged.newState == ""
        assert defaultClassStateChanged.targetId == 0
        assert defaultClassStateChanged.targetClassUuid == ""
        assert defaultClassStateChanged.eventType == "classStateChanged"
        assert defaultClassStateChanged.event == "class state changed"
        assert defaultClassStateChanged.classType == "ClassStateChanged"
        assert defaultClassStateChanged.className == "ClassStateChanged"
        assert defaultClassStateChanged.isConform == True

        with self.assertRaises(ClassStateChanged):
            raise defaultClassStateChanged

        with self.assertRaises(ClassEvent):
            raise defaultClassStateChanged

        with self.assertRaises(Event):
            raise defaultClassStateChanged

        with self.assertRaises(TypeError):
            ClassStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            ClassStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            ClassStateChanged(newState=123)
        with self.assertRaises(TypeError):
            ClassStateChanged(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classStateChanged.to_dict()
        createdEvent = ClassStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassStateChanged)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classStateChanged.to_json()
        createdEvent = ClassStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassStateChanged)
        assert createdEvent.id == self.classStateChanged.id
        assert createdEvent.stateName == self.classStateChanged.stateName
        assert createdEvent.oldState == self.classStateChanged.oldState
        assert createdEvent.newState == self.classStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classStateChanged.to_bytes()
        createdEvent = ClassStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassStateChanged)
        assert createdEvent.id == self.classStateChanged.id
        assert createdEvent.stateName == self.classStateChanged.stateName
        assert createdEvent.oldState == self.classStateChanged.oldState
        assert createdEvent.newState == self.classStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


    ###properties###
    def test_stateName(self):
        assert self.classStateChanged.stateName == "isActive"

    def test_stateName_setter(self):
        self.classStateChanged.stateName = "readOnly"
        assert self.classStateChanged.stateName == "readOnly"

        self.classStateChanged._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStateChanged.stateName = "blocked"
        self.classStateChanged._readOnly = False

        with self.assertRaises(TypeError):
            self.classStateChanged.stateName = 123

    def test_oldState(self):
        assert self.classStateChanged.oldState == "False"

    def test_oldState_setter(self):
        self.classStateChanged.oldState = "1"
        assert self.classStateChanged.oldState == "1"

        self.classStateChanged._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStateChanged.oldState = "blocked"
        self.classStateChanged._readOnly = False

        with self.assertRaises(TypeError):
            self.classStateChanged.oldState = 123

    def test_newState(self):
        assert self.classStateChanged.newState == "True"

    def test_newState_setter(self):
        self.classStateChanged.newState = "3"
        assert self.classStateChanged.newState == "3"

        self.classStateChanged._readOnly = True
        with self.assertRaises(PermissionError):
            self.classStateChanged.newState = "blocked"
        self.classStateChanged._readOnly = False

        with self.assertRaises(TypeError):
            self.classStateChanged.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.classStateChanged.check_stateName_conformity() == True
        with mock.patch.object(self.classStateChanged, "_stateName", new=123):
            assert self.classStateChanged.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.classStateChanged.check_oldState_conformity() == True
        with mock.patch.object(self.classStateChanged, "_oldState", new=123):
            assert self.classStateChanged.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.classStateChanged.check_newState_conformity() == True
        with mock.patch.object(self.classStateChanged, "_newState", new=123):
            assert self.classStateChanged.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classStateChanged.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.classStateChanged.check_attributes_conformity() == False

        with patch.object(self.classStateChanged, 'check_stateName_conformity', return_value=False):
            assert self.classStateChanged.check_attributes_conformity() == False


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

        assert self.classStateChanged.update(updateData) == True
        assert self.classStateChanged.id == 99
        assert self.classStateChanged.stateName == "classLevel"
        assert self.classStateChanged.oldState == "1"
        assert self.classStateChanged.newState == "3"
        assert self.classStateChanged.targetId == 88

        assert self.classStateChanged.update(False) == False
        assert self.classStateChanged.update({"unknownOnly": 123}) == False

        self.classStateChanged._readOnly = True
        assert self.classStateChanged.update(updateData) == False
        self.classStateChanged._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classStateChanged.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classStateChanged.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classStateChanged, 'check_conformity', return_value=False):
            assert self.classStateChanged.to_dict() == {}

    def test_from_dict(self):
        data = self.classStateChanged.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.classStateChanged.from_dict(data) == True
        assert self.classStateChanged.stateName == "priority"
        assert self.classStateChanged.oldState == "0"
        assert self.classStateChanged.newState == "2"

        assert self.classStateChanged.from_dict(False) == False
        assert self.classStateChanged.from_dict({"bad": "dict"}) == False

        self.classStateChanged._readOnly = True
        assert self.classStateChanged.from_dict(data) == False
        self.classStateChanged._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classStateChanged)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classStateChanged, 'check_conformity', return_value=False):
            assert str(self.classStateChanged) == "class not conform"
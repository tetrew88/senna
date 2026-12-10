"""extra import"""
import json
import unittest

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

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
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
        assert isinstance(self.classStateChanged, ClassStateEvent)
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
        with self.assertRaises(ClassStateEvent):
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
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "classStateChanged"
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
        assert isinstance(createdEvent, ClassStateEvent)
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
        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.id == self.classStateChanged.id
        assert createdEvent.stateName == self.classStateChanged.stateName
        assert createdEvent.oldState == self.classStateChanged.oldState
        assert createdEvent.newState == self.classStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))
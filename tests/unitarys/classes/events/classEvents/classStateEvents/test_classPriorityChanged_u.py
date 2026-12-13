"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classPriorityChanged import *

class Test_classPriorityChanged_u(unittest.TestCase):
    """
        testing class of the ClassPriorityChanged

            attribute:
                classPriorityChanged: class to test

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
        self.classPriorityChanged = ClassPriorityChanged(
            id=1,
            stateName="priority",
            oldState="0",
            newState="3",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateEvent",
            event="class priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassPriorityChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassPriorityChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classPriorityChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classPriorityChanged, ClassPriorityChanged)
        assert isinstance(self.classPriorityChanged, ClassStateChanged)
        assert isinstance(self.classPriorityChanged, ClassStateEvent)
        assert isinstance(self.classPriorityChanged, ClassEvent)
        assert isinstance(self.classPriorityChanged, Event)
        assert isinstance(self.classPriorityChanged, MainClass)
        assert isinstance(self.classPriorityChanged, Exception)

        assert self.classPriorityChanged.id == 1
        assert self.classPriorityChanged.stateName == "priority"
        assert self.classPriorityChanged.oldState == "0"
        assert self.classPriorityChanged.newState == "3"
        assert self.classPriorityChanged.targetId == 42
        assert self.classPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.classPriorityChanged.eventType == "classStateEvent"
        assert self.classPriorityChanged.event == "class priority changed"
        assert self.classPriorityChanged.classType == "ClassPriorityChanged"
        assert self.classPriorityChanged.className == "ClassPriorityChanged"
        assert self.classPriorityChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassPriorityChanged(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "priority"
        assert defaultEvt.oldState == "0"
        assert defaultEvt.newState == "1"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStateEvent"
        assert defaultEvt.event == "class priority changed"
        assert defaultEvt.classType == "ClassPriorityChanged"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassPriorityChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassPriorityChanged(stateName=123)
        with self.assertRaises(TypeError):
            ClassPriorityChanged(oldState=123)
        with self.assertRaises(TypeError):
            ClassPriorityChanged(newState=123)
        with self.assertRaises(TypeError):
            ClassPriorityChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classPriorityChanged.to_dict()
        createdEvent = ClassPriorityChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassPriorityChanged)
        assert isinstance(createdEvent, ClassStateChanged)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "priority"
        assert createdEvent.oldState == "0"
        assert createdEvent.newState == "3"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassPriorityChanged.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classPriorityChanged.to_json()
        createdEvent = ClassPriorityChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassPriorityChanged)
        assert isinstance(createdEvent, ClassStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassPriorityChanged.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classPriorityChanged.to_bytes()
        createdEvent = ClassPriorityChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassPriorityChanged)
        assert isinstance(createdEvent, ClassStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassPriorityChanged.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))
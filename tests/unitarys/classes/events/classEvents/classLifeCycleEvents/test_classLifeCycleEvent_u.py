"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classLifeCycleEvent import *

class Test_classLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the ClassLifeCycleEvent

            attribute:
                classLifeCycleEvent: class to test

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
        self.classLifeCycleEvent = ClassLifeCycleEvent(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.classLifeCycleEvent, ClassEvent)
        assert isinstance(self.classLifeCycleEvent, Event)
        assert isinstance(self.classLifeCycleEvent, MainClass)
        assert isinstance(self.classLifeCycleEvent, Exception)

        assert self.classLifeCycleEvent.id == 1
        assert self.classLifeCycleEvent.targetId == 42
        assert self.classLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.classLifeCycleEvent.targetClassName == "TestTargetClass"
        assert self.classLifeCycleEvent.targetClassId == 10
        assert self.classLifeCycleEvent.targetClassCode == 0x100
        assert self.classLifeCycleEvent.eventType == "classLifeCycleEvent"
        assert self.classLifeCycleEvent.event == "class life cycle event"
        assert self.classLifeCycleEvent.classType == "ClassLifeCycleEvent"
        assert self.classLifeCycleEvent.className == "ClassLifeCycleEvent"
        assert self.classLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ClassLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "classLifeCycleEvent"
        assert defaultEvent.event == "class life cycle event"
        assert defaultEvent.classType == "ClassLifeCycleEvent"
        assert defaultEvent.className == "ClassLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ClassLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            ClassLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classLifeCycleEvent.to_dict()
        createdEvent = ClassLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classLifeCycleEvent.to_json()
        createdEvent = ClassLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classLifeCycleEvent.id
        assert createdEvent.targetId == self.classLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classLifeCycleEvent.to_bytes()
        createdEvent = ClassLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classLifeCycleEvent.id
        assert createdEvent.targetId == self.classLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
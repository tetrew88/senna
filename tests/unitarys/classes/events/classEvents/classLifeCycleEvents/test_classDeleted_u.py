"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classDeleted import *

class Test_classDeleted_u(unittest.TestCase):
    """
        testing class of the ClassDeleted

            attribute:
                classDeleted: class to test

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
        self.classDeleted = ClassDeleted(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDeleted, ClassDeleted)
        assert isinstance(self.classDeleted, ClassLifeCycleEvent)
        assert isinstance(self.classDeleted, ClassEvent)
        assert isinstance(self.classDeleted, Event)
        assert isinstance(self.classDeleted, MainClass)
        assert isinstance(self.classDeleted, Exception)

        assert self.classDeleted.id == 1
        assert self.classDeleted.targetId == 42
        assert self.classDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.classDeleted.targetClassName == "TestTargetClass"
        assert self.classDeleted.targetClassId == 10
        assert self.classDeleted.targetClassCode == 0x100
        assert self.classDeleted.eventType == "classLifeCycleEvent"
        assert self.classDeleted.event == "class deleted"
        assert self.classDeleted.classType == "ClassDeleted"
        assert self.classDeleted.className == "ClassDeleted"
        assert self.classDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassDeleted = ClassDeleted(readOnly=False)
        assert defaultClassDeleted.id == 0
        assert defaultClassDeleted.targetId == 0
        assert defaultClassDeleted.targetClassUuid == ""
        assert defaultClassDeleted.eventType == "classLifeCycleEvent"
        assert defaultClassDeleted.event == "class deleted"
        assert defaultClassDeleted.classType == "ClassDeleted"
        assert defaultClassDeleted.className == "ClassDeleted"
        assert defaultClassDeleted.isConform == True

        with self.assertRaises(ClassDeleted):
            raise defaultClassDeleted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultClassDeleted
        with self.assertRaises(ClassEvent):
            raise defaultClassDeleted
        with self.assertRaises(Event):
            raise defaultClassDeleted

        with self.assertRaises(TypeError):
            ClassDeleted(id="bad_int")
        with self.assertRaises(TypeError):
            ClassDeleted(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassDeleted(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDeleted.to_dict()
        createdEvent = ClassDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDeleted)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDeleted.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDeleted.to_json()
        createdEvent = ClassDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDeleted)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classDeleted.id
        assert createdEvent.targetId == self.classDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassDeleted.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDeleted.to_bytes()
        createdEvent = ClassDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDeleted)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classDeleted.id
        assert createdEvent.targetId == self.classDeleted.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassDeleted.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
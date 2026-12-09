"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *

class Test_classUnlocked_u(unittest.TestCase):
    """
        testing class of the ClassUnlocked

            attribute:
                classUnlocked: class to test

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
        self.classUnlocked = ClassUnlocked(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classUnlocked",
            event="class unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUnlocked, ClassUnlocked)
        assert isinstance(self.classUnlocked, ClassEvent)
        assert isinstance(self.classUnlocked, Event)
        assert isinstance(self.classUnlocked, MainClass)
        assert isinstance(self.classUnlocked, Exception)

        assert self.classUnlocked.id == 1
        assert self.classUnlocked.targetId == 42
        assert self.classUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.classUnlocked.targetClassName == "TestTargetClass"
        assert self.classUnlocked.targetClassId == 10
        assert self.classUnlocked.targetClassCode == 0x100
        assert self.classUnlocked.eventType == "classUnlocked"
        assert self.classUnlocked.event == "class unlocked"
        assert self.classUnlocked.classType == "ClassUnlocked"
        assert self.classUnlocked.className == "ClassUnlocked"
        assert self.classUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassUnlocked = ClassUnlocked(readOnly=False)
        assert defaultClassUnlocked.id == 0
        assert defaultClassUnlocked.targetId == 0
        assert defaultClassUnlocked.targetClassUuid == ""
        assert defaultClassUnlocked.targetClassName == ""
        assert defaultClassUnlocked.targetClassId == 0
        assert defaultClassUnlocked.targetClassCode == 0
        assert defaultClassUnlocked.eventType == "classUnlocked"
        assert defaultClassUnlocked.event == "class unlocked"
        assert defaultClassUnlocked.classType == "ClassUnlocked"
        assert defaultClassUnlocked.className == "ClassUnlocked"
        assert defaultClassUnlocked.isConform == True

        with self.assertRaises(ClassUnlocked):
            raise defaultClassUnlocked

        with self.assertRaises(ClassEvent):
            raise defaultClassUnlocked

        with self.assertRaises(Event):
            raise defaultClassUnlocked

        with self.assertRaises(TypeError):
            ClassUnlocked(id="bad_int")
        with self.assertRaises(TypeError):
            ClassUnlocked(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassUnlocked(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassUnlocked(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassUnlocked(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassUnlocked(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUnlocked.to_dict()
        createdEvent = ClassUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassUnlocked)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlocked.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassUnlocked.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUnlocked.to_json()
        createdEvent = ClassUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassUnlocked)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classUnlocked.id
        assert createdEvent.targetId == self.classUnlocked.targetId
        assert createdEvent.targetClassUuid == self.classUnlocked.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlocked.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassUnlocked.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUnlocked.to_bytes()
        createdEvent = ClassUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassUnlocked)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classUnlocked.id
        assert createdEvent.targetId == self.classUnlocked.targetId
        assert createdEvent.targetClassUuid == self.classUnlocked.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlocked.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassUnlocked.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
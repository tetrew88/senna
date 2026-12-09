"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *

class Test_classLocked_u(unittest.TestCase):
    """
        testing class of the ClassLocked

            attribute:
                classLocked: class to test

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
        self.classLocked = ClassLocked(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLocked",
            event="class locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLocked, ClassLocked)
        assert isinstance(self.classLocked, ClassEvent)
        assert isinstance(self.classLocked, Event)
        assert isinstance(self.classLocked, MainClass)
        assert isinstance(self.classLocked, Exception)

        assert self.classLocked.id == 1
        assert self.classLocked.targetId == 42
        assert self.classLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.classLocked.targetClassName == "TestTargetClass"
        assert self.classLocked.targetClassId == 10
        assert self.classLocked.targetClassCode == 0x100
        assert self.classLocked.eventType == "classLocked"
        assert self.classLocked.event == "class locked"
        assert self.classLocked.classType == "ClassLocked"
        assert self.classLocked.className == "ClassLocked"
        assert self.classLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassLocked = ClassLocked(readOnly=False)
        assert defaultClassLocked.id == 0
        assert defaultClassLocked.targetId == 0
        assert defaultClassLocked.targetClassUuid == ""
        assert defaultClassLocked.targetClassName == ""
        assert defaultClassLocked.targetClassId == 0
        assert defaultClassLocked.targetClassCode == 0
        assert defaultClassLocked.eventType == "classLocked"
        assert defaultClassLocked.event == "class locked"
        assert defaultClassLocked.classType == "ClassLocked"
        assert defaultClassLocked.className == "ClassLocked"
        assert defaultClassLocked.isConform == True

        with self.assertRaises(ClassLocked):
            raise defaultClassLocked

        with self.assertRaises(ClassEvent):
            raise defaultClassLocked

        with self.assertRaises(Event):
            raise defaultClassLocked

        with self.assertRaises(TypeError):
            ClassLocked(id="bad_int")
        with self.assertRaises(TypeError):
            ClassLocked(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassLocked(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassLocked(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassLocked(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassLocked(targetClassCode="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classLocked.to_dict()
        createdEvent = ClassLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassLocked)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLocked.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassLocked.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classLocked.to_json()
        createdEvent = ClassLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassLocked)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classLocked.id
        assert createdEvent.targetId == self.classLocked.targetId
        assert createdEvent.targetClassUuid == self.classLocked.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLocked.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassLocked.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classLocked.to_bytes()
        createdEvent = ClassLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassLocked)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classLocked.id
        assert createdEvent.targetId == self.classLocked.targetId
        assert createdEvent.targetClassUuid == self.classLocked.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLocked.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassLocked.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))

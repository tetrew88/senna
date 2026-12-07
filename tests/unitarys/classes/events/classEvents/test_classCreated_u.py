"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classCreated import *

class Test_classCreated_u(unittest.TestCase):
    """
        testing class of the ClassCreated

            attribute:
                classCreated: class to test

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
        self.classCreated = ClassCreated(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classCreated",
            event="class created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=201,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classCreated, ClassCreated)
        assert isinstance(self.classCreated, ClassEvent)
        assert isinstance(self.classCreated, Event)
        assert isinstance(self.classCreated, MainClass)
        assert isinstance(self.classCreated, Exception)

        assert self.classCreated.id == 1
        assert self.classCreated.targetId == 42
        assert self.classCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.classCreated.targetClassName == "TestTargetClass"
        assert self.classCreated.targetClassId == 10
        assert self.classCreated.targetClassCode == 0x100
        assert self.classCreated.eventType == "classCreated"
        assert self.classCreated.event == "class created"
        assert self.classCreated.classType == "ClassCreated"
        assert self.classCreated.className == "ClassCreated"
        assert self.classCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassCreated = ClassCreated(readOnly=False)
        assert defaultClassCreated.id == 0
        assert defaultClassCreated.targetId == 0
        assert defaultClassCreated.targetClassUuid == ""
        assert defaultClassCreated.targetClassName == ""
        assert defaultClassCreated.targetClassId == 0
        assert defaultClassCreated.targetClassCode == 0
        assert defaultClassCreated.eventType == "classCreated"
        assert defaultClassCreated.event == "class created"
        assert defaultClassCreated.classType == "ClassCreated"
        assert defaultClassCreated.className == "ClassCreated"
        assert defaultClassCreated.isConform == True

        with self.assertRaises(ClassCreated):
            raise defaultClassCreated

        with self.assertRaises(ClassEvent):
            raise defaultClassCreated

        with self.assertRaises(Event):
            raise defaultClassCreated

        with self.assertRaises(TypeError):
            ClassCreated(id="bad_int")
        with self.assertRaises(TypeError):
            ClassCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassCreated(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassCreated(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassCreated(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassCreated(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classCreated.to_dict()
        createdEvent = ClassCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassCreated)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassCreated.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassCreated.__init_from_dict__({"targetId": 1})


    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classCreated.to_json()
        createdEvent = ClassCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassCreated)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classCreated.id
        assert createdEvent.targetId == self.classCreated.targetId
        assert createdEvent.targetClassUuid == self.classCreated.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassCreated.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classCreated.to_bytes()
        createdEvent = ClassCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassCreated)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classCreated.id
        assert createdEvent.targetId == self.classCreated.targetId
        assert createdEvent.targetClassUuid == self.classCreated.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassCreated.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))

"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *

class Test_classActivated_u(unittest.TestCase):
    """
        testing class of the ClassActivated

            attribute:
                classActivated: class to test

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
        self.classActivated = ClassActivated(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classActivated",
            event="class activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classActivated, ClassActivated)
        assert isinstance(self.classActivated, ClassEvent)
        assert isinstance(self.classActivated, Event)
        assert isinstance(self.classActivated, MainClass)
        assert isinstance(self.classActivated, Exception)

        assert self.classActivated.id == 1
        assert self.classActivated.targetId == 42
        assert self.classActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.classActivated.targetClassName == "TestTargetClass"
        assert self.classActivated.targetClassId == 10
        assert self.classActivated.targetClassCode == 0x100
        assert self.classActivated.eventType == "classActivated"
        assert self.classActivated.event == "class activated"
        assert self.classActivated.classType == "ClassActivated"
        assert self.classActivated.className == "ClassActivated"
        assert self.classActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassActivated = ClassActivated(readOnly=False)
        assert defaultClassActivated.id == 0
        assert defaultClassActivated.targetId == 0
        assert defaultClassActivated.targetClassUuid == ""
        assert defaultClassActivated.targetClassName == ""
        assert defaultClassActivated.targetClassId == 0
        assert defaultClassActivated.targetClassCode == 0
        assert defaultClassActivated.eventType == "classActivated"
        assert defaultClassActivated.event == "class activated"
        assert defaultClassActivated.classType == "ClassActivated"
        assert defaultClassActivated.className == "ClassActivated"
        assert defaultClassActivated.isConform == True

        with self.assertRaises(ClassActivated):
            raise defaultClassActivated

        with self.assertRaises(ClassEvent):
            raise defaultClassActivated

        with self.assertRaises(Event):
            raise defaultClassActivated

        with self.assertRaises(TypeError):
            ClassActivated(id="bad_int")
        with self.assertRaises(TypeError):
            ClassActivated(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassActivated(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassActivated(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassActivated(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassActivated(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classActivated.to_dict()
        createdEvent = ClassActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassActivated)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassActivated.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassActivated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classActivated.to_json()
        createdEvent = ClassActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassActivated)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classActivated.id
        assert createdEvent.targetId == self.classActivated.targetId
        assert createdEvent.targetClassUuid == self.classActivated.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassActivated.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassActivated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classActivated.to_bytes()
        createdEvent = ClassActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassActivated)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classActivated.id
        assert createdEvent.targetId == self.classActivated.targetId
        assert createdEvent.targetClassUuid == self.classActivated.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassActivated.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassActivated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
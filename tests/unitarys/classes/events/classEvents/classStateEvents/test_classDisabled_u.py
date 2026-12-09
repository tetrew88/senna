"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *

class Test_classDisabled_u(unittest.TestCase):
    """
        testing class of the ClassDisabled

            attribute:
                classDisabled: class to test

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
        self.classDisabled = ClassDisabled(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classDisabled",
            event="class disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDisabled, ClassDisabled)
        assert isinstance(self.classDisabled, ClassEvent)
        assert isinstance(self.classDisabled, Event)
        assert isinstance(self.classDisabled, MainClass)
        assert isinstance(self.classDisabled, Exception)

        assert self.classDisabled.id == 1
        assert self.classDisabled.targetId == 42
        assert self.classDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.classDisabled.targetClassName == "TestTargetClass"
        assert self.classDisabled.targetClassId == 10
        assert self.classDisabled.targetClassCode == 0x100
        assert self.classDisabled.eventType == "classDisabled"
        assert self.classDisabled.event == "class disabled"
        assert self.classDisabled.classType == "ClassDisabled"
        assert self.classDisabled.className == "ClassDisabled"
        assert self.classDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassDisabled = ClassDisabled(readOnly=False)
        assert defaultClassDisabled.id == 0
        assert defaultClassDisabled.targetId == 0
        assert defaultClassDisabled.targetClassUuid == ""
        assert defaultClassDisabled.targetClassName == ""
        assert defaultClassDisabled.targetClassId == 0
        assert defaultClassDisabled.targetClassCode == 0
        assert defaultClassDisabled.eventType == "classDisabled"
        assert defaultClassDisabled.event == "class disabled"
        assert defaultClassDisabled.classType == "ClassDisabled"
        assert defaultClassDisabled.className == "ClassDisabled"
        assert defaultClassDisabled.isConform == True

        with self.assertRaises(ClassDisabled):
            raise defaultClassDisabled

        with self.assertRaises(ClassEvent):
            raise defaultClassDisabled

        with self.assertRaises(Event):
            raise defaultClassDisabled

        with self.assertRaises(TypeError):
            ClassDisabled(id="bad_int")
        with self.assertRaises(TypeError):
            ClassDisabled(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassDisabled(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassDisabled(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassDisabled(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassDisabled(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDisabled.to_dict()
        createdEvent = ClassDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDisabled)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDisabled.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassDisabled.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDisabled.to_json()
        createdEvent = ClassDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDisabled)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classDisabled.id
        assert createdEvent.targetId == self.classDisabled.targetId
        assert createdEvent.targetClassUuid == self.classDisabled.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDisabled.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassDisabled.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDisabled.to_bytes()
        createdEvent = ClassDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDisabled)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classDisabled.id
        assert createdEvent.targetId == self.classDisabled.targetId
        assert createdEvent.targetClassUuid == self.classDisabled.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDisabled.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassDisabled.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))

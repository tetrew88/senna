"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classInitialized import *

class Test_classInitialized_u(unittest.TestCase):
    """
        testing class of the ClassInitialized

            attribute:
                classInitialized: class to test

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
        self.classInitialized = ClassInitialized(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classInitialized",
            event="class initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classInitialized, ClassInitialized)
        assert isinstance(self.classInitialized, ClassEvent)
        assert isinstance(self.classInitialized, Event)
        assert isinstance(self.classInitialized, MainClass)
        assert isinstance(self.classInitialized, Exception)

        assert self.classInitialized.id == 1
        assert self.classInitialized.targetId == 42
        assert self.classInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classInitialized.targetClassName == "TestTargetClass"
        assert self.classInitialized.targetClassId == 10
        assert self.classInitialized.targetClassCode == 0x100
        assert self.classInitialized.eventType == "classInitialized"
        assert self.classInitialized.event == "class initialized"
        assert self.classInitialized.classType == "ClassInitialized"
        assert self.classInitialized.className == "ClassInitialized"
        assert self.classInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassInitialized = ClassInitialized(readOnly=False)
        assert defaultClassInitialized.id == 0
        assert defaultClassInitialized.targetId == 0
        assert defaultClassInitialized.targetClassUuid == ""
        assert defaultClassInitialized.targetClassName == ""
        assert defaultClassInitialized.targetClassId == 0
        assert defaultClassInitialized.targetClassCode == 0
        assert defaultClassInitialized.eventType == "classInitialized"
        assert defaultClassInitialized.event == "class initialized"
        assert defaultClassInitialized.classType == "ClassInitialized"
        assert defaultClassInitialized.className == "ClassInitialized"
        assert defaultClassInitialized.isConform == True

        with self.assertRaises(ClassInitialized):
            raise defaultClassInitialized

        with self.assertRaises(ClassEvent):
            raise defaultClassInitialized

        with self.assertRaises(Event):
            raise defaultClassInitialized

        with self.assertRaises(TypeError):
            ClassInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            ClassInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassInitialized(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassInitialized(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassInitialized(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassInitialized(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classInitialized.to_dict()
        createdEvent = ClassInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassInitialized)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classInitialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInitialized.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classInitialized.to_json()
        createdEvent = ClassInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassInitialized)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classInitialized.id
        assert createdEvent.targetId == self.classInitialized.targetId
        assert createdEvent.targetClassUuid == self.classInitialized.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInitialized.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classInitialized.to_bytes()
        createdEvent = ClassInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassInitialized)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classInitialized.id
        assert createdEvent.targetId == self.classInitialized.targetId
        assert createdEvent.targetClassUuid == self.classInitialized.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInitialized.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
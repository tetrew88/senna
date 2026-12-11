"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *

class Test_classDeserialized_u(unittest.TestCase):
    """
        testing class of the ClassDeserialized

            attribute:
                classDeserialized: class to test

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
        self.classDeserialized = ClassDeserialized(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classDeserialized",
            event="class deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDeserialized, ClassDeserialized)
        assert isinstance(self.classDeserialized, ClassSerializationEvent)
        assert isinstance(self.classDeserialized, ClassEvent)
        assert isinstance(self.classDeserialized, Event)
        assert isinstance(self.classDeserialized, MainClass)
        assert isinstance(self.classDeserialized, Exception)

        assert self.classDeserialized.id == 1
        assert self.classDeserialized.serializationFormat == "json"
        assert self.classDeserialized.targetId == 42
        assert self.classDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classDeserialized.targetClassName == "TestTargetClass"
        assert self.classDeserialized.targetClassId == 10
        assert self.classDeserialized.targetClassCode == 0x100
        assert self.classDeserialized.eventType == "classDeserialized"
        assert self.classDeserialized.event == "class deserialized"
        assert self.classDeserialized.classType == "ClassDeserialized"
        assert self.classDeserialized.className == "ClassDeserialized"
        assert self.classDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassDeserialized = ClassDeserialized(readOnly=False)
        assert defaultClassDeserialized.id == 0
        assert defaultClassDeserialized.serializationFormat == "json"
        assert defaultClassDeserialized.targetId == 0
        assert defaultClassDeserialized.targetClassUuid == ""
        assert defaultClassDeserialized.eventType == "classSerializationEvent"
        assert defaultClassDeserialized.event == "class deserialized"
        assert defaultClassDeserialized.classType == "ClassDeserialized"
        assert defaultClassDeserialized.className == "ClassDeserialized"
        assert defaultClassDeserialized.isConform == True

        with self.assertRaises(ClassDeserialized):
            raise defaultClassDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultClassDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultClassDeserialized
        with self.assertRaises(Event):
            raise defaultClassDeserialized

        with self.assertRaises(TypeError):
            ClassDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDeserialized.to_dict()
        createdEvent = ClassDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDeserialized.to_json()
        createdEvent = ClassDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classDeserialized.id
        assert createdEvent.serializationFormat == self.classDeserialized.serializationFormat
        assert createdEvent.targetId == self.classDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDeserialized.to_bytes()
        createdEvent = ClassDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDeserialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classDeserialized.id
        assert createdEvent.serializationFormat == self.classDeserialized.serializationFormat
        assert createdEvent.targetId == self.classDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))
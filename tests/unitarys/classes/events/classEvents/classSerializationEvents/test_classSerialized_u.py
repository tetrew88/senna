"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *

class Test_classSerialized_u(unittest.TestCase):
    """
        testing class of the ClassSerialized

            attribute:
                classSerialized: class to test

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
        self.classSerialized = ClassSerialized(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerialized",
            event="class serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSerialized, ClassSerialized)
        assert isinstance(self.classSerialized, ClassSerializationEvent)
        assert isinstance(self.classSerialized, ClassEvent)
        assert isinstance(self.classSerialized, Event)
        assert isinstance(self.classSerialized, MainClass)
        assert isinstance(self.classSerialized, Exception)

        assert self.classSerialized.id == 1
        assert self.classSerialized.serializationFormat == "json"
        assert self.classSerialized.targetId == 42
        assert self.classSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.classSerialized.targetClassName == "TestTargetClass"
        assert self.classSerialized.targetClassId == 10
        assert self.classSerialized.targetClassCode == 0x100
        assert self.classSerialized.eventType == "classSerialized"
        assert self.classSerialized.event == "class serialized"
        assert self.classSerialized.classType == "ClassSerialized"
        assert self.classSerialized.className == "ClassSerialized"
        assert self.classSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassSerialized = ClassSerialized(readOnly=False)
        assert defaultClassSerialized.id == 0
        assert defaultClassSerialized.serializationFormat == "json"
        assert defaultClassSerialized.targetId == 0
        assert defaultClassSerialized.targetClassUuid == ""
        assert defaultClassSerialized.eventType == "classSerializationEvent"
        assert defaultClassSerialized.event == "class serialized"
        assert defaultClassSerialized.classType == "ClassSerialized"
        assert defaultClassSerialized.className == "ClassSerialized"
        assert defaultClassSerialized.isConform == True

        with self.assertRaises(ClassSerialized):
            raise defaultClassSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultClassSerialized
        with self.assertRaises(ClassEvent):
            raise defaultClassSerialized
        with self.assertRaises(Event):
            raise defaultClassSerialized

        with self.assertRaises(TypeError):
            ClassSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSerialized.to_dict()
        createdEvent = ClassSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSerialized.to_json()
        createdEvent = ClassSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classSerialized.id
        assert createdEvent.serializationFormat == self.classSerialized.serializationFormat
        assert createdEvent.targetId == self.classSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSerialized.to_bytes()
        createdEvent = ClassSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSerialized)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert createdEvent.id == self.classSerialized.id
        assert createdEvent.serializationFormat == self.classSerialized.serializationFormat
        assert createdEvent.targetId == self.classSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))
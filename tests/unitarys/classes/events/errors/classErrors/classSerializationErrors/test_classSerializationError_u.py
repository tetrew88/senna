"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.classSerializationError import *

class Test_classSerializationError_u(unittest.TestCase):
    """
        testing class of the ClassSerializationError

            attribute:
                classSerializationError: class to test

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
        self.classSerializationError = ClassSerializationError(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerializationError",
            event="class serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassSerializationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSerializationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSerializationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSerializationError, ClassSerializationError)
        assert isinstance(self.classSerializationError, ClassSerializationEvent)
        assert isinstance(self.classSerializationError, ClassError)
        assert isinstance(self.classSerializationError, ClassEvent)
        assert isinstance(self.classSerializationError, Error)
        assert isinstance(self.classSerializationError, Event)
        assert isinstance(self.classSerializationError, MainClass)
        assert isinstance(self.classSerializationError, Exception)

        assert self.classSerializationError.id == 1
        assert self.classSerializationError.serializationFormat == "json"
        assert self.classSerializationError.targetId == 42
        assert self.classSerializationError.eventType == "classSerializationError"
        assert self.classSerializationError.event == "class serialization error"
        assert self.classSerializationError.eventCode == 500
        assert self.classSerializationError.classType == "ClassSerializationError"
        assert self.classSerializationError.className == "ClassSerializationError"
        assert self.classSerializationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassSerializationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classSerializationError"
        assert defaultErr.event == "class serialization error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassSerializationError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            ClassSerializationError(serializationFormat=123)
        with self.assertRaises(TypeError):
            ClassSerializationError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassSerializationError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSerializationError.to_dict()
        createdError = ClassSerializationError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassSerializationEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSerializationError.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSerializationError.to_json()
        createdError = ClassSerializationError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSerializationError.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSerializationError.to_bytes()
        createdError = ClassSerializationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSerializationError.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))
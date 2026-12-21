"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedSerializeClass import *

class Test_failedSerializeClass_u(unittest.TestCase):
    """
        testing class of the FailedSerializeClass

            attribute:
                failedSerializeClass: class to test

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
        self.failedSerializeClass = FailedSerializeClass(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerializationError",
            event="failed serialize class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSerializeClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSerializeClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSerializeClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSerializeClass, FailedSerializeClass)
        assert isinstance(self.failedSerializeClass, ClassSerializationError)
        assert isinstance(self.failedSerializeClass, ClassSerializationEvent)
        assert isinstance(self.failedSerializeClass, ClassError)
        assert isinstance(self.failedSerializeClass, ClassEvent)
        assert isinstance(self.failedSerializeClass, Error)
        assert isinstance(self.failedSerializeClass, Event)
        assert isinstance(self.failedSerializeClass, MainClass)
        assert isinstance(self.failedSerializeClass, Exception)

        assert self.failedSerializeClass.id == 1
        assert self.failedSerializeClass.serializationFormat == "json"
        assert self.failedSerializeClass.targetId == 42
        assert self.failedSerializeClass.eventType == "classSerializationError"
        assert self.failedSerializeClass.event == "failed serialize class"
        assert self.failedSerializeClass.eventCode == 500
        assert self.failedSerializeClass.classType == "FailedSerializeClass"
        assert self.failedSerializeClass.className == "FailedSerializeClass"
        assert self.failedSerializeClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSerializeClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classSerializationError"
        assert defaultErr.event == "failed serialize class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSerializeClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSerializeClass):
            raise defaultErr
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
            FailedSerializeClass(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedSerializeClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedSerializeClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSerializeClass.to_dict()
        createdError = FailedSerializeClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSerializeClass)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeClass.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSerializeClass.to_json()
        createdError = FailedSerializeClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSerializeClass)
        assert isinstance(createdError, ClassSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeClass.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSerializeClass.to_bytes()
        createdError = FailedSerializeClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSerializeClass)
        assert isinstance(createdError, ClassSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeClass.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))

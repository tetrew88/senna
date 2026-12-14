"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classError import *

class Test_classError_u(unittest.TestCase):
    """
        testing class of the ClassError

            attribute:
                classError: class to test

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
        self.classError = ClassError(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classError",
            event="class error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ClassError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classError, ClassError)
        assert isinstance(self.classError, ClassEvent)
        assert isinstance(self.classError, Error)
        assert isinstance(self.classError, Event)
        assert isinstance(self.classError, MainClass)
        assert isinstance(self.classError, Exception)

        assert self.classError.id == 1
        assert self.classError.targetId == 42
        assert self.classError.targetClassUuid == "test-target-uuid-1234"
        assert self.classError.targetClassName == "TestTargetClass"
        assert self.classError.targetClassId == 10
        assert self.classError.targetClassCode == 0x100
        assert self.classError.eventId == 20
        assert self.classError.eventType == "classError"
        assert self.classError.event == "class error"
        assert self.classError.eventCode == 500
        assert self.classError.eventLevel == 3
        assert self.classError.classType == "ClassError"
        assert self.classError.className == "ClassError"
        assert self.classError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classError"
        assert defaultErr.event == "class error"
        assert defaultErr.classType == "ClassError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr
        with self.assertRaises(Exception):
            raise defaultErr

        with self.assertRaises(TypeError):
            ClassError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassError(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassError(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classError.to_dict()
        createdError = ClassError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.targetClassUuid == validDict["targetClassUuid"]
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassError.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classError.to_json()
        createdError = ClassError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.classError.targetId
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassError.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classError.to_bytes()
        createdError = ClassError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.targetId == self.classError.targetId
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassError.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
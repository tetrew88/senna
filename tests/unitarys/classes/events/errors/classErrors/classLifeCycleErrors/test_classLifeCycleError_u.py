"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classLifeCycleError import *

class Test_classLifeCycleError_u(unittest.TestCase):
    """
        testing class of the ClassLifeCycleError

            attribute:
                classLifeCycleError: class to test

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
        self.classLifeCycleError = ClassLifeCycleError(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="class life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassLifeCycleError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLifeCycleError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLifeCycleErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.classLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.classLifeCycleError, ClassError)
        assert isinstance(self.classLifeCycleError, ClassEvent)
        assert isinstance(self.classLifeCycleError, Error)
        assert isinstance(self.classLifeCycleError, Event)
        assert isinstance(self.classLifeCycleError, MainClass)
        assert isinstance(self.classLifeCycleError, Exception)

        assert self.classLifeCycleError.id == 1
        assert self.classLifeCycleError.targetId == 42
        assert self.classLifeCycleError.eventType == "classLifeCycleError"
        assert self.classLifeCycleError.event == "class life cycle error"
        assert self.classLifeCycleError.eventCode == 500
        assert self.classLifeCycleError.classType == "ClassLifeCycleError"
        assert self.classLifeCycleError.className == "ClassLifeCycleError"
        assert self.classLifeCycleError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassLifeCycleError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "class life cycle error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassLifeCycleError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            ClassLifeCycleError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassLifeCycleError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classLifeCycleError.to_dict()
        createdError = ClassLifeCycleError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassLifeCycleEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassLifeCycleError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classLifeCycleError.to_json()
        createdError = ClassLifeCycleError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassLifeCycleError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classLifeCycleError.to_bytes()
        createdError = ClassLifeCycleError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassLifeCycleError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

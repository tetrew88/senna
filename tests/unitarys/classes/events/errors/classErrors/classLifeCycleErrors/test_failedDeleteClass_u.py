"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedDeleteClass import *

class Test_failedDeleteClass_u(unittest.TestCase):
    """
        testing class of the FailedDeleteClass

            attribute:
                failedDeleteClass: class to test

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
        self.failedDeleteClass = FailedDeleteClass(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed delete class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeleteClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeleteClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeleteClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeleteClass, FailedDeleteClass)
        assert isinstance(self.failedDeleteClass, ClassLifeCycleError)
        assert isinstance(self.failedDeleteClass, ClassLifeCycleEvent)
        assert isinstance(self.failedDeleteClass, ClassError)
        assert isinstance(self.failedDeleteClass, ClassEvent)
        assert isinstance(self.failedDeleteClass, Error)
        assert isinstance(self.failedDeleteClass, Event)
        assert isinstance(self.failedDeleteClass, MainClass)
        assert isinstance(self.failedDeleteClass, Exception)

        assert self.failedDeleteClass.id == 1
        assert self.failedDeleteClass.targetId == 42
        assert self.failedDeleteClass.eventType == "classLifeCycleError"
        assert self.failedDeleteClass.event == "failed delete class"
        assert self.failedDeleteClass.eventCode == 500
        assert self.failedDeleteClass.classType == "FailedDeleteClass"
        assert self.failedDeleteClass.className == "FailedDeleteClass"
        assert self.failedDeleteClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeleteClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed delete class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeleteClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeleteClass):
            raise defaultErr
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
            FailedDeleteClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeleteClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeleteClass.to_dict()
        createdError = FailedDeleteClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeleteClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeleteClass.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeleteClass.to_json()
        createdError = FailedDeleteClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeleteClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeleteClass.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeleteClass.to_bytes()
        createdError = FailedDeleteClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeleteClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeleteClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeleteClass.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

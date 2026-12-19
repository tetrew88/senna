"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedInitializeClass import *

class Test_failedInitializeClass_u(unittest.TestCase):
    """
        testing class of the FailedInitializeClass

            attribute:
                failedInitializeClass: class to test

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
        self.failedInitializeClass = FailedInitializeClass(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed initialize class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedInitializeClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedInitializeClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInitializeClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedInitializeClass, FailedInitializeClass)
        assert isinstance(self.failedInitializeClass, ClassLifeCycleError)
        assert isinstance(self.failedInitializeClass, ClassLifeCycleEvent)
        assert isinstance(self.failedInitializeClass, ClassError)
        assert isinstance(self.failedInitializeClass, ClassEvent)
        assert isinstance(self.failedInitializeClass, Error)
        assert isinstance(self.failedInitializeClass, Event)
        assert isinstance(self.failedInitializeClass, MainClass)
        assert isinstance(self.failedInitializeClass, Exception)

        assert self.failedInitializeClass.id == 1
        assert self.failedInitializeClass.targetId == 42
        assert self.failedInitializeClass.eventType == "classLifeCycleError"
        assert self.failedInitializeClass.event == "failed initialize class"
        assert self.failedInitializeClass.eventCode == 500
        assert self.failedInitializeClass.classType == "FailedInitializeClass"
        assert self.failedInitializeClass.className == "FailedInitializeClass"
        assert self.failedInitializeClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedInitializeClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed initialize class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedInitializeClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedInitializeClass):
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
            FailedInitializeClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedInitializeClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedInitializeClass.to_dict()
        createdError = FailedInitializeClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedInitializeClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInitializeClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInitializeClass.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedInitializeClass.to_json()
        createdError = FailedInitializeClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedInitializeClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInitializeClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInitializeClass.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedInitializeClass.to_bytes()
        createdError = FailedInitializeClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedInitializeClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedInitializeClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInitializeClass.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

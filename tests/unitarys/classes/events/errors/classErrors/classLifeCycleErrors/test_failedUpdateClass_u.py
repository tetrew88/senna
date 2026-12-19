"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClass import *

class Test_failedUpdateClass_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClass

            attribute:
                failedUpdateClass: class to test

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
        self.failedUpdateClass = FailedUpdateClass(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed update class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClass, FailedUpdateClass)
        assert isinstance(self.failedUpdateClass, ClassLifeCycleError)
        assert isinstance(self.failedUpdateClass, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateClass, ClassError)
        assert isinstance(self.failedUpdateClass, ClassEvent)
        assert isinstance(self.failedUpdateClass, Error)
        assert isinstance(self.failedUpdateClass, Event)
        assert isinstance(self.failedUpdateClass, MainClass)
        assert isinstance(self.failedUpdateClass, Exception)

        assert self.failedUpdateClass.id == 1
        assert self.failedUpdateClass.targetId == 42
        assert self.failedUpdateClass.eventType == "classLifeCycleError"
        assert self.failedUpdateClass.event == "failed update class"
        assert self.failedUpdateClass.eventCode == 500
        assert self.failedUpdateClass.classType == "FailedUpdateClass"
        assert self.failedUpdateClass.className == "FailedUpdateClass"
        assert self.failedUpdateClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed update class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClass):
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
            FailedUpdateClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClass.to_dict()
        createdError = FailedUpdateClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClass.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClass.to_json()
        createdError = FailedUpdateClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClass.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClass.to_bytes()
        createdError = FailedUpdateClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClass.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

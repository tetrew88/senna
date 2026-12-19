"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCreateClass import *

class Test_failedCreateClass_u(unittest.TestCase):
    """
        testing class of the FailedCreateClass

            attribute:
                failedCreateClass: class to test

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
        self.failedCreateClass = FailedCreateClass(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed create class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCreateClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCreateClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCreateClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCreateClass, FailedCreateClass)
        assert isinstance(self.failedCreateClass, ClassLifeCycleError)
        assert isinstance(self.failedCreateClass, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateClass, ClassError)
        assert isinstance(self.failedCreateClass, ClassEvent)
        assert isinstance(self.failedCreateClass, Error)
        assert isinstance(self.failedCreateClass, Event)
        assert isinstance(self.failedCreateClass, MainClass)
        assert isinstance(self.failedCreateClass, Exception)

        assert self.failedCreateClass.id == 1
        assert self.failedCreateClass.targetId == 42
        assert self.failedCreateClass.eventType == "classLifeCycleError"
        assert self.failedCreateClass.event == "failed create class"
        assert self.failedCreateClass.eventCode == 500
        assert self.failedCreateClass.classType == "FailedCreateClass"
        assert self.failedCreateClass.className == "FailedCreateClass"
        assert self.failedCreateClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCreateClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed create class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCreateClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCreateClass):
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
            FailedCreateClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCreateClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCreateClass.to_dict()
        createdError = FailedCreateClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCreateClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateClass.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCreateClass.to_json()
        createdError = FailedCreateClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCreateClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateClass.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCreateClass.to_bytes()
        createdError = FailedCreateClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCreateClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateClass.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

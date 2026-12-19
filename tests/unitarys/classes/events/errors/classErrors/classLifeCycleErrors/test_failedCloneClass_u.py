"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCloneClass import *

class Test_failedCloneClass_u(unittest.TestCase):
    """
        testing class of the FailedCloneClass

            attribute:
                failedCloneClass: class to test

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
        self.failedCloneClass = FailedCloneClass(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed clone class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCloneClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCloneClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCloneClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCloneClass, FailedCloneClass)
        assert isinstance(self.failedCloneClass, ClassLifeCycleError)
        assert isinstance(self.failedCloneClass, ClassLifeCycleEvent)
        assert isinstance(self.failedCloneClass, ClassError)
        assert isinstance(self.failedCloneClass, ClassEvent)
        assert isinstance(self.failedCloneClass, Error)
        assert isinstance(self.failedCloneClass, Event)
        assert isinstance(self.failedCloneClass, MainClass)
        assert isinstance(self.failedCloneClass, Exception)

        assert self.failedCloneClass.id == 1
        assert self.failedCloneClass.targetId == 42
        assert self.failedCloneClass.eventType == "classLifeCycleError"
        assert self.failedCloneClass.event == "failed clone class"
        assert self.failedCloneClass.eventCode == 500
        assert self.failedCloneClass.classType == "FailedCloneClass"
        assert self.failedCloneClass.className == "FailedCloneClass"
        assert self.failedCloneClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCloneClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed clone class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCloneClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCloneClass):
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
            FailedCloneClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCloneClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCloneClass.to_dict()
        createdError = FailedCloneClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCloneClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCloneClass.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCloneClass.to_json()
        createdError = FailedCloneClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCloneClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCloneClass.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCloneClass.to_bytes()
        createdError = FailedCloneClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCloneClass)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCloneClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCloneClass.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

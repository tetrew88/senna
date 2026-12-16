"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.failedLockClass import *

class Test_failedLockClass_u(unittest.TestCase):
    """
        testing class of the FailedLockClass

            attribute:
                failedLockClass: class to test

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
        self.failedLockClass = FailedLockClass(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed lock class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLockClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLockClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLockClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLockClass, FailedLockClass)
        assert isinstance(self.failedLockClass, ClassStateError)
        assert isinstance(self.failedLockClass, ClassStateEvent)
        assert isinstance(self.failedLockClass, ClassError)
        assert isinstance(self.failedLockClass, ClassEvent)
        assert isinstance(self.failedLockClass, Error)
        assert isinstance(self.failedLockClass, Event)
        assert isinstance(self.failedLockClass, MainClass)
        assert isinstance(self.failedLockClass, Exception)

        assert self.failedLockClass.id == 1
        assert self.failedLockClass.stateName == "readOnly"
        assert self.failedLockClass.oldState == "False"
        assert self.failedLockClass.newState == "True"
        assert self.failedLockClass.targetId == 42
        assert self.failedLockClass.eventType == "classStateError"
        assert self.failedLockClass.event == "failed lock class"
        assert self.failedLockClass.eventCode == 500
        assert self.failedLockClass.classType == "FailedLockClass"
        assert self.failedLockClass.className == "FailedLockClass"
        assert self.failedLockClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLockClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed lock class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLockClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLockClass):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedLockClass(stateName=123)
        with self.assertRaises(TypeError):
            FailedLockClass(oldState=123)
        with self.assertRaises(TypeError):
            FailedLockClass(newState=123)
        with self.assertRaises(TypeError):
            FailedLockClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLockClass.to_dict()
        createdError = FailedLockClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLockClass)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockClass.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLockClass.to_json()
        createdError = FailedLockClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLockClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockClass.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLockClass.to_bytes()
        createdError = FailedLockClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLockClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockClass.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))
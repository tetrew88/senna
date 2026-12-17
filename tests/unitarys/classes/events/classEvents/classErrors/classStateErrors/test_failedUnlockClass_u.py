"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.failedUnlockClass import *

class Test_failedUnlockClass_u(unittest.TestCase):
    """
        testing class of the FailedUnlockClass

            attribute:
                failedUnlockClass: class to test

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
        self.failedUnlockClass = FailedUnlockClass(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed unlock class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnlockClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnlockClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnlockClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnlockClass, FailedUnlockClass)
        assert isinstance(self.failedUnlockClass, ClassStateError)
        assert isinstance(self.failedUnlockClass, ClassStateEvent)
        assert isinstance(self.failedUnlockClass, ClassError)
        assert isinstance(self.failedUnlockClass, ClassEvent)
        assert isinstance(self.failedUnlockClass, Error)
        assert isinstance(self.failedUnlockClass, Event)
        assert isinstance(self.failedUnlockClass, MainClass)
        assert isinstance(self.failedUnlockClass, Exception)

        assert self.failedUnlockClass.id == 1
        assert self.failedUnlockClass.stateName == "readOnly"
        assert self.failedUnlockClass.oldState == "True"
        assert self.failedUnlockClass.newState == "False"
        assert self.failedUnlockClass.targetId == 42
        assert self.failedUnlockClass.eventType == "classStateError"
        assert self.failedUnlockClass.event == "failed unlock class"
        assert self.failedUnlockClass.eventCode == 500
        assert self.failedUnlockClass.classType == "FailedUnlockClass"
        assert self.failedUnlockClass.className == "FailedUnlockClass"
        assert self.failedUnlockClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnlockClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed unlock class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnlockClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnlockClass):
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
            FailedUnlockClass(stateName=123)
        with self.assertRaises(TypeError):
            FailedUnlockClass(oldState=123)
        with self.assertRaises(TypeError):
            FailedUnlockClass(newState=123)
        with self.assertRaises(TypeError):
            FailedUnlockClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnlockClass.to_dict()
        createdError = FailedUnlockClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnlockClass)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnlockClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockClass.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnlockClass.to_json()
        createdError = FailedUnlockClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnlockClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnlockClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockClass.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnlockClass.to_bytes()
        createdError = FailedUnlockClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnlockClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnlockClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockClass.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))
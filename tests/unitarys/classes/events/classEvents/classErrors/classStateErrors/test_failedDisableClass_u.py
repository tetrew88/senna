"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.failedDisableClass import *

class Test_failedDisableClass_u(unittest.TestCase):
    """
        testing class of the FailedDisableClass

            attribute:
                failedDisableClass: class to test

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
        self.failedDisableClass = FailedDisableClass(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed disable class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDisableClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDisableClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDisableClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDisableClass, FailedDisableClass)
        assert isinstance(self.failedDisableClass, ClassStateError)
        assert isinstance(self.failedDisableClass, ClassStateEvent)
        assert isinstance(self.failedDisableClass, ClassError)
        assert isinstance(self.failedDisableClass, ClassEvent)
        assert isinstance(self.failedDisableClass, Error)
        assert isinstance(self.failedDisableClass, Event)
        assert isinstance(self.failedDisableClass, MainClass)
        assert isinstance(self.failedDisableClass, Exception)

        assert self.failedDisableClass.id == 1
        assert self.failedDisableClass.stateName == "isActive"
        assert self.failedDisableClass.oldState == "True"
        assert self.failedDisableClass.newState == "False"
        assert self.failedDisableClass.targetId == 42
        assert self.failedDisableClass.eventType == "classStateError"
        assert self.failedDisableClass.event == "failed disable class"
        assert self.failedDisableClass.eventCode == 500
        assert self.failedDisableClass.classType == "FailedDisableClass"
        assert self.failedDisableClass.className == "FailedDisableClass"
        assert self.failedDisableClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDisableClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed disable class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDisableClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDisableClass):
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
            FailedDisableClass(stateName=123)
        with self.assertRaises(TypeError):
            FailedDisableClass(oldState=123)
        with self.assertRaises(TypeError):
            FailedDisableClass(newState=123)
        with self.assertRaises(TypeError):
            FailedDisableClass(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDisableClass.to_dict()
        createdError = FailedDisableClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDisableClass)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableClass.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDisableClass.to_json()
        createdError = FailedDisableClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDisableClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableClass.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDisableClass.to_bytes()
        createdError = FailedDisableClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDisableClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableClass.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))
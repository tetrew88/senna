"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.failedActivateClass import *

class Test_failedActivateClass_u(unittest.TestCase):
    """
        testing class of the FailedActivateClass

            attribute:
                failedActivateClass: class to test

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
        self.failedActivateClass = FailedActivateClass(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed activate class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedActivateClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedActivateClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedActivateClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedActivateClass, FailedActivateClass)
        assert isinstance(self.failedActivateClass, ClassStateError)
        assert isinstance(self.failedActivateClass, ClassStateEvent)
        assert isinstance(self.failedActivateClass, ClassError)
        assert isinstance(self.failedActivateClass, ClassEvent)
        assert isinstance(self.failedActivateClass, Error)
        assert isinstance(self.failedActivateClass, Event)
        assert isinstance(self.failedActivateClass, MainClass)
        assert isinstance(self.failedActivateClass, Exception)

        assert self.failedActivateClass.id == 1
        assert self.failedActivateClass.stateName == "isActive"
        assert self.failedActivateClass.oldState == "False"
        assert self.failedActivateClass.newState == "True"
        assert self.failedActivateClass.targetId == 42
        assert self.failedActivateClass.eventType == "classStateError"
        assert self.failedActivateClass.event == "failed activate class"
        assert self.failedActivateClass.eventCode == 500
        assert self.failedActivateClass.classType == "FailedActivateClass"
        assert self.failedActivateClass.className == "FailedActivateClass"
        assert self.failedActivateClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedActivateClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed activate class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedActivateClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedActivateClass):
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
            FailedActivateClass(stateName=123)
        with self.assertRaises(TypeError):
            FailedActivateClass(oldState=123)
        with self.assertRaises(TypeError):
            FailedActivateClass(newState=123)
        with self.assertRaises(TypeError):
            FailedActivateClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedActivateClass.to_dict()
        createdError = FailedActivateClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedActivateClass)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateClass.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedActivateClass.to_json()
        createdError = FailedActivateClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedActivateClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateClass.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedActivateClass.to_bytes()
        createdError = FailedActivateClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedActivateClass)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedActivateClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateClass.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))
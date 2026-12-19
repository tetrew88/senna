"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassState import *

class Test_failedChangeClassState_u(unittest.TestCase):
    """
        testing class of the FailedChangeClassState

            attribute:
                failedChangeClassState: class to test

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
        self.failedChangeClassState = FailedChangeClassState(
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
            event="failed change class state",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeClassState",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeClassState",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeClassStateTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeClassState, FailedChangeClassState)
        assert isinstance(self.failedChangeClassState, ClassStateError)
        assert isinstance(self.failedChangeClassState, ClassStateEvent)
        assert isinstance(self.failedChangeClassState, ClassError)
        assert isinstance(self.failedChangeClassState, ClassEvent)
        assert isinstance(self.failedChangeClassState, Error)
        assert isinstance(self.failedChangeClassState, Event)
        assert isinstance(self.failedChangeClassState, MainClass)
        assert isinstance(self.failedChangeClassState, Exception)

        assert self.failedChangeClassState.id == 1
        assert self.failedChangeClassState.stateName == "isActive"
        assert self.failedChangeClassState.oldState == "True"
        assert self.failedChangeClassState.newState == "False"
        assert self.failedChangeClassState.targetId == 42
        assert self.failedChangeClassState.eventType == "classStateError"
        assert self.failedChangeClassState.event == "failed change class state"
        assert self.failedChangeClassState.eventCode == 500
        assert self.failedChangeClassState.classType == "FailedChangeClassState"
        assert self.failedChangeClassState.className == "FailedChangeClassState"
        assert self.failedChangeClassState.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeClassState(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed change class state"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeClassState"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeClassState):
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
            FailedChangeClassState(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeClassState(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeClassState(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeClassState(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeClassState.to_dict()
        createdError = FailedChangeClassState.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeClassState)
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
            FailedChangeClassState.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassState.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeClassState.to_json()
        createdError = FailedChangeClassState.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeClassState)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassState.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassState.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeClassState.to_bytes()
        createdError = FailedChangeClassState.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeClassState)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassState.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassState.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

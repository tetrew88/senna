"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassPriority import *

class Test_failedChangeClassPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeClassPriority

            attribute:
                failedChangeClassPriority: class to test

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
        self.failedChangeClassPriority = FailedChangeClassPriority(
            id=1,
            stateName="priority",
            oldState="1",
            newState="3",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed change class priority",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedChangeClassPriority",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedChangeClassPriority",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedChangeClassPriorityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedChangeClassPriority, FailedChangeClassPriority)
        assert isinstance(self.failedChangeClassPriority, ClassStateError)
        assert isinstance(self.failedChangeClassPriority, ClassStateEvent)
        assert isinstance(self.failedChangeClassPriority, ClassError)
        assert isinstance(self.failedChangeClassPriority, ClassEvent)
        assert isinstance(self.failedChangeClassPriority, Error)
        assert isinstance(self.failedChangeClassPriority, Event)
        assert isinstance(self.failedChangeClassPriority, MainClass)
        assert isinstance(self.failedChangeClassPriority, Exception)

        assert self.failedChangeClassPriority.id == 1
        assert self.failedChangeClassPriority.stateName == "priority"
        assert self.failedChangeClassPriority.oldState == "1"
        assert self.failedChangeClassPriority.newState == "3"
        assert self.failedChangeClassPriority.targetId == 42
        assert self.failedChangeClassPriority.eventType == "classStateError"
        assert self.failedChangeClassPriority.event == "failed change class priority"
        assert self.failedChangeClassPriority.eventCode == 500
        assert self.failedChangeClassPriority.classType == "FailedChangeClassPriority"
        assert self.failedChangeClassPriority.className == "FailedChangeClassPriority"
        assert self.failedChangeClassPriority.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedChangeClassPriority(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "1"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed change class priority"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedChangeClassPriority"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedChangeClassPriority):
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
            FailedChangeClassPriority(stateName=123)
        with self.assertRaises(TypeError):
            FailedChangeClassPriority(oldState=123)
        with self.assertRaises(TypeError):
            FailedChangeClassPriority(newState=123)
        with self.assertRaises(TypeError):
            FailedChangeClassPriority(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedChangeClassPriority.to_dict()
        createdError = FailedChangeClassPriority.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedChangeClassPriority)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "priority"
        assert createdError.oldState == "1"
        assert createdError.newState == "3"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassPriority.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedChangeClassPriority.to_json()
        createdError = FailedChangeClassPriority.__init_from_json__(validJson)

        assert isinstance(createdError, FailedChangeClassPriority)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassPriority.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedChangeClassPriority.to_bytes()
        createdError = FailedChangeClassPriority.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedChangeClassPriority)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedChangeClassPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeClassPriority.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))

"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classPriorityError import *

class Test_classPriorityError_u(unittest.TestCase):
    """
        testing class of the ClassPriorityError

            attribute:
                classPriorityError: class to test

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
        self.classPriorityError = ClassPriorityError(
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
            event="class priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassPriorityError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassPriorityError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classPriorityErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classPriorityError, ClassPriorityError)
        assert isinstance(self.classPriorityError, ClassStateError)
        assert isinstance(self.classPriorityError, ClassStateEvent)
        assert isinstance(self.classPriorityError, ClassError)
        assert isinstance(self.classPriorityError, ClassEvent)
        assert isinstance(self.classPriorityError, Error)
        assert isinstance(self.classPriorityError, Event)
        assert isinstance(self.classPriorityError, MainClass)
        assert isinstance(self.classPriorityError, Exception)

        assert self.classPriorityError.id == 1
        assert self.classPriorityError.stateName == "priority"
        assert self.classPriorityError.oldState == "1"
        assert self.classPriorityError.newState == "3"
        assert self.classPriorityError.targetId == 42
        assert self.classPriorityError.eventType == "classStateError"
        assert self.classPriorityError.event == "class priority error"
        assert self.classPriorityError.eventCode == 403
        assert self.classPriorityError.classType == "ClassPriorityError"
        assert self.classPriorityError.className == "ClassPriorityError"
        assert self.classPriorityError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassPriorityError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "priority"
        assert defaultErr.oldState == "0"
        assert defaultErr.newState == "3"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class priority error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassPriorityError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassPriorityError):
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
            ClassPriorityError(stateName=123)
        with self.assertRaises(TypeError):
            ClassPriorityError(oldState=123)
        with self.assertRaises(TypeError):
            ClassPriorityError(newState=123)
        with self.assertRaises(TypeError):
            ClassPriorityError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classPriorityError.to_dict()
        createdError = ClassPriorityError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassPriorityError)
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
            ClassPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassPriorityError.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classPriorityError.to_json()
        createdError = ClassPriorityError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassPriorityError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassPriorityError.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classPriorityError.to_bytes()
        createdError = ClassPriorityError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassPriorityError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "priority"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassPriorityError.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))
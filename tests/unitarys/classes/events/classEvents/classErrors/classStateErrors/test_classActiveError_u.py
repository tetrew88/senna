"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classActiveError import *

class Test_classActiveError_u(unittest.TestCase):
    """
        testing class of the ClassActiveError

            attribute:
                classActiveError: class to test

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
        self.classActiveError = ClassActiveError(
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
            event="class active error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassActiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassActiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classActiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classActiveError, ClassActiveError)
        assert isinstance(self.classActiveError, ClassStateError)
        assert isinstance(self.classActiveError, ClassStateEvent)
        assert isinstance(self.classActiveError, ClassError)
        assert isinstance(self.classActiveError, ClassEvent)
        assert isinstance(self.classActiveError, Error)
        assert isinstance(self.classActiveError, Event)
        assert isinstance(self.classActiveError, MainClass)
        assert isinstance(self.classActiveError, Exception)

        assert self.classActiveError.id == 1
        assert self.classActiveError.stateName == "isActive"
        assert self.classActiveError.oldState == "True"
        assert self.classActiveError.newState == "False"
        assert self.classActiveError.targetId == 42
        assert self.classActiveError.eventType == "classStateError"
        assert self.classActiveError.event == "class active error"
        assert self.classActiveError.eventCode == 409
        assert self.classActiveError.classType == "ClassActiveError"
        assert self.classActiveError.className == "ClassActiveError"
        assert self.classActiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassActiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class active error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassActiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassActiveError):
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
            ClassActiveError(stateName=123)
        with self.assertRaises(TypeError):
            ClassActiveError(oldState=123)
        with self.assertRaises(TypeError):
            ClassActiveError(newState=123)
        with self.assertRaises(TypeError):
            ClassActiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classActiveError.to_dict()
        createdError = ClassActiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassActiveError)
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
            ClassActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassActiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classActiveError.to_json()
        createdError = ClassActiveError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassActiveError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassActiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classActiveError.to_bytes()
        createdError = ClassActiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassActiveError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassActiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

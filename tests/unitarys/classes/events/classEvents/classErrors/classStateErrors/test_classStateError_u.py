"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classStateError import *

class Test_classStateError_u(unittest.TestCase):
    """
        testing class of the ClassStateError

            attribute:
                classStateError: class to test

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
        self.classStateError = ClassStateError(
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
            event="class state error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ClassStateError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassStateError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classStateErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classStateError, ClassStateError)
        assert isinstance(self.classStateError, ClassStateEvent)
        assert isinstance(self.classStateError, ClassError)
        assert isinstance(self.classStateError, ClassEvent)
        assert isinstance(self.classStateError, Error)
        assert isinstance(self.classStateError, Event)
        assert isinstance(self.classStateError, MainClass)
        assert isinstance(self.classStateError, Exception)

        assert self.classStateError.id == 1
        assert self.classStateError.stateName == "readOnly"
        assert self.classStateError.oldState == "True"
        assert self.classStateError.newState == "False"
        assert self.classStateError.targetId == 42
        assert self.classStateError.eventType == "classStateError"
        assert self.classStateError.event == "class state error"
        assert self.classStateError.classType == "ClassStateError"
        assert self.classStateError.className == "ClassStateError"
        assert self.classStateError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassStateError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == ""
        assert defaultErr.oldState == ""
        assert defaultErr.newState == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class state error"
        assert defaultErr.classType == "ClassStateError"
        assert defaultErr.isConform == True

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
            ClassStateError(stateName=123)
        with self.assertRaises(TypeError):
            ClassStateError(oldState=123)
        with self.assertRaises(TypeError):
            ClassStateError(newState=123)
        with self.assertRaises(TypeError):
            ClassStateError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classStateError.to_dict()
        createdError = ClassStateError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassStateEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassStateError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classStateError.to_json()
        createdError = ClassStateError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassStateError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classStateError.to_bytes()
        createdError = ClassStateError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassStateError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))
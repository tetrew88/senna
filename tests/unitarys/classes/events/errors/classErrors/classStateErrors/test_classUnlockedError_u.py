"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classUnlockedError import *

class Test_classUnlockedError_u(unittest.TestCase):
    """
        testing class of the ClassUnlockedError

            attribute:
                classUnlockedError: class to test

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
        self.classUnlockedError = ClassUnlockedError(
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
            event="class unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUnlockedError, ClassUnlockedError)
        assert isinstance(self.classUnlockedError, ClassStateError)
        assert isinstance(self.classUnlockedError, ClassStateEvent)
        assert isinstance(self.classUnlockedError, ClassError)
        assert isinstance(self.classUnlockedError, ClassEvent)
        assert isinstance(self.classUnlockedError, Error)
        assert isinstance(self.classUnlockedError, Event)
        assert isinstance(self.classUnlockedError, MainClass)
        assert isinstance(self.classUnlockedError, Exception)

        assert self.classUnlockedError.id == 1
        assert self.classUnlockedError.stateName == "readOnly"
        assert self.classUnlockedError.oldState == "False"
        assert self.classUnlockedError.newState == "True"
        assert self.classUnlockedError.targetId == 42
        assert self.classUnlockedError.eventType == "classStateError"
        assert self.classUnlockedError.event == "class unlocked error"
        assert self.classUnlockedError.eventCode == 409
        assert self.classUnlockedError.classType == "ClassUnlockedError"
        assert self.classUnlockedError.className == "ClassUnlockedError"
        assert self.classUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassUnlockedError):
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
            ClassUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            ClassUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            ClassUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            ClassUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUnlockedError.to_dict()
        createdError = ClassUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassUnlockedError)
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
            ClassUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUnlockedError.to_json()
        createdError = ClassUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassUnlockedError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUnlockedError.to_bytes()
        createdError = ClassUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassUnlockedError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))

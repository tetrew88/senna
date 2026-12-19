"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classLockedError import *

class Test_classLockedError_u(unittest.TestCase):
    """
        testing class of the ClassLockedError

            attribute:
                classLockedError: class to test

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
        self.classLockedError = ClassLockedError(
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
            event="class locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=423,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassLockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLockedError, ClassLockedError)
        assert isinstance(self.classLockedError, ClassStateError)
        assert isinstance(self.classLockedError, ClassStateEvent)
        assert isinstance(self.classLockedError, ClassError)
        assert isinstance(self.classLockedError, ClassEvent)
        assert isinstance(self.classLockedError, Error)
        assert isinstance(self.classLockedError, Event)
        assert isinstance(self.classLockedError, MainClass)
        assert isinstance(self.classLockedError, Exception)

        assert self.classLockedError.id == 1
        assert self.classLockedError.stateName == "readOnly"
        assert self.classLockedError.oldState == "True"
        assert self.classLockedError.newState == "False"
        assert self.classLockedError.targetId == 42
        assert self.classLockedError.eventType == "classStateError"
        assert self.classLockedError.event == "class locked error"
        assert self.classLockedError.eventCode == 423
        assert self.classLockedError.classType == "ClassLockedError"
        assert self.classLockedError.className == "ClassLockedError"
        assert self.classLockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassLockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class locked error"
        assert defaultErr.eventCode == 423
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassLockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassLockedError):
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
            ClassLockedError(stateName=123)
        with self.assertRaises(TypeError):
            ClassLockedError(oldState=123)
        with self.assertRaises(TypeError):
            ClassLockedError(newState=123)
        with self.assertRaises(TypeError):
            ClassLockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classLockedError.to_dict()
        createdError = ClassLockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassLockedError)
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
            ClassLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassLockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classLockedError.to_json()
        createdError = ClassLockedError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassLockedError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassLockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classLockedError.to_bytes()
        createdError = ClassLockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassLockedError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassLockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))

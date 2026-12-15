"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classInactiveError import *

class Test_classInactiveError_u(unittest.TestCase):
    """
        testing class of the ClassInactiveError

            attribute:
                classInactiveError: class to test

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
        self.classInactiveError = ClassInactiveError(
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
            event="class inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassInactiveError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassInactiveError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classInactiveErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classInactiveError, ClassInactiveError)
        assert isinstance(self.classInactiveError, ClassStateError)
        assert isinstance(self.classInactiveError, ClassStateEvent)
        assert isinstance(self.classInactiveError, ClassError)
        assert isinstance(self.classInactiveError, ClassEvent)
        assert isinstance(self.classInactiveError, Error)
        assert isinstance(self.classInactiveError, Event)
        assert isinstance(self.classInactiveError, MainClass)
        assert isinstance(self.classInactiveError, Exception)

        assert self.classInactiveError.id == 1
        assert self.classInactiveError.stateName == "isActive"
        assert self.classInactiveError.oldState == "False"
        assert self.classInactiveError.newState == "True"
        assert self.classInactiveError.targetId == 42
        assert self.classInactiveError.eventType == "classStateError"
        assert self.classInactiveError.event == "class inactive error"
        assert self.classInactiveError.eventCode == 409
        assert self.classInactiveError.classType == "ClassInactiveError"
        assert self.classInactiveError.className == "ClassInactiveError"
        assert self.classInactiveError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassInactiveError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class inactive error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassInactiveError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassInactiveError):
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
            ClassInactiveError(stateName=123)
        with self.assertRaises(TypeError):
            ClassInactiveError(oldState=123)
        with self.assertRaises(TypeError):
            ClassInactiveError(newState=123)
        with self.assertRaises(TypeError):
            ClassInactiveError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classInactiveError.to_dict()
        createdError = ClassInactiveError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassInactiveError)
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
            ClassInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassInactiveError.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classInactiveError.to_json()
        createdError = ClassInactiveError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassInactiveError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassInactiveError.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classInactiveError.to_bytes()
        createdError = ClassInactiveError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassInactiveError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassInactiveError.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))
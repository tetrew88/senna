"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.classExpiredError import *

class Test_classExpiredError_u(unittest.TestCase):
    """
        testing class of the ClassExpiredError

            attribute:
                classExpiredError: class to test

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
        self.classExpiredError = ClassExpiredError(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="class expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=410,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassExpiredError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassExpiredError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classExpiredErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classExpiredError, ClassExpiredError)
        assert isinstance(self.classExpiredError, ClassLifeCycleError)
        assert isinstance(self.classExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.classExpiredError, ClassError)
        assert isinstance(self.classExpiredError, ClassEvent)
        assert isinstance(self.classExpiredError, Error)
        assert isinstance(self.classExpiredError, Event)
        assert isinstance(self.classExpiredError, MainClass)
        assert isinstance(self.classExpiredError, Exception)

        assert self.classExpiredError.id == 1
        assert self.classExpiredError.targetId == 42
        assert self.classExpiredError.eventType == "classLifeCycleError"
        assert self.classExpiredError.event == "class expired error"
        assert self.classExpiredError.eventCode == 410
        assert self.classExpiredError.classType == "ClassExpiredError"
        assert self.classExpiredError.className == "ClassExpiredError"
        assert self.classExpiredError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassExpiredError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "class expired error"
        assert defaultErr.eventCode == 410
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassExpiredError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassExpiredError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            ClassExpiredError(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassExpiredError(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classExpiredError.to_dict()
        createdError = ClassExpiredError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassExpiredError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassExpiredError.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classExpiredError.to_json()
        createdError = ClassExpiredError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassExpiredError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassExpiredError.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classExpiredError.to_bytes()
        createdError = ClassExpiredError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassExpiredError)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassExpiredError.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

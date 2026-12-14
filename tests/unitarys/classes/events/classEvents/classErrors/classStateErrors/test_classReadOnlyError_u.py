"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classErrors.classStateErrors.classReadOnlyError import *

class Test_classReadOnlyError_u(unittest.TestCase):
    """
        testing class of the ClassReadOnlyError

            attribute:
                classReadOnlyError: class to test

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
        self.classReadOnlyError = ClassReadOnlyError(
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
            event="class read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassReadOnlyError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassReadOnlyError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classReadOnlyErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classReadOnlyError, ClassReadOnlyError)
        assert isinstance(self.classReadOnlyError, ClassStateError)
        assert isinstance(self.classReadOnlyError, ClassStateEvent)
        assert isinstance(self.classReadOnlyError, ClassError)
        assert isinstance(self.classReadOnlyError, ClassEvent)
        assert isinstance(self.classReadOnlyError, Error)
        assert isinstance(self.classReadOnlyError, Event)
        assert isinstance(self.classReadOnlyError, MainClass)
        assert isinstance(self.classReadOnlyError, Exception)

        assert self.classReadOnlyError.id == 1
        assert self.classReadOnlyError.stateName == "readOnly"
        assert self.classReadOnlyError.oldState == "True"
        assert self.classReadOnlyError.newState == "False"
        assert self.classReadOnlyError.targetId == 42
        assert self.classReadOnlyError.eventType == "classStateError"
        assert self.classReadOnlyError.event == "class read only error"
        assert self.classReadOnlyError.eventCode == 403
        assert self.classReadOnlyError.classType == "ClassReadOnlyError"
        assert self.classReadOnlyError.className == "ClassReadOnlyError"
        assert self.classReadOnlyError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassReadOnlyError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class read only error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassReadOnlyError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassReadOnlyError):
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
            ClassReadOnlyError(stateName=123)
        with self.assertRaises(TypeError):
            ClassReadOnlyError(oldState=123)
        with self.assertRaises(TypeError):
            ClassReadOnlyError(newState=123)
        with self.assertRaises(TypeError):
            ClassReadOnlyError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classReadOnlyError.to_dict()
        createdError = ClassReadOnlyError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassReadOnlyError)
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
            ClassReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassReadOnlyError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classReadOnlyError.to_json()
        createdError = ClassReadOnlyError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassReadOnlyError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassReadOnlyError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classReadOnlyError.to_bytes()
        createdError = ClassReadOnlyError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassReadOnlyError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassReadOnlyError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))
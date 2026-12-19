"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedCheckClassConformity import *

class Test_failedCheckClassConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckClassConformity

            attribute:
                failedCheckClassConformity: class to test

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
        self.failedCheckClassConformity = FailedCheckClassConformity(
            id=1,
            stateName="isConform",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="failed check class conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckClassConformity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckClassConformity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckClassConformityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckClassConformity, FailedCheckClassConformity)
        assert isinstance(self.failedCheckClassConformity, ClassStateError)
        assert isinstance(self.failedCheckClassConformity, ClassStateEvent)
        assert isinstance(self.failedCheckClassConformity, ClassError)
        assert isinstance(self.failedCheckClassConformity, ClassEvent)
        assert isinstance(self.failedCheckClassConformity, Error)
        assert isinstance(self.failedCheckClassConformity, Event)
        assert isinstance(self.failedCheckClassConformity, MainClass)
        assert isinstance(self.failedCheckClassConformity, Exception)

        assert self.failedCheckClassConformity.id == 1
        assert self.failedCheckClassConformity.stateName == "isConform"
        assert self.failedCheckClassConformity.oldState == "False"
        assert self.failedCheckClassConformity.newState == "True"
        assert self.failedCheckClassConformity.targetId == 42
        assert self.failedCheckClassConformity.eventType == "classStateError"
        assert self.failedCheckClassConformity.event == "failed check class conformity"
        assert self.failedCheckClassConformity.eventCode == 500
        assert self.failedCheckClassConformity.classType == "FailedCheckClassConformity"
        assert self.failedCheckClassConformity.className == "FailedCheckClassConformity"
        assert self.failedCheckClassConformity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckClassConformity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isConform"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "failed check class conformity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckClassConformity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckClassConformity):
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
            FailedCheckClassConformity(stateName=123)
        with self.assertRaises(TypeError):
            FailedCheckClassConformity(oldState=123)
        with self.assertRaises(TypeError):
            FailedCheckClassConformity(newState=123)
        with self.assertRaises(TypeError):
            FailedCheckClassConformity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckClassConformity.to_dict()
        createdError = FailedCheckClassConformity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckClassConformity)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isConform"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassConformity.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckClassConformity.to_json()
        createdError = FailedCheckClassConformity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckClassConformity)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassConformity.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckClassConformity.to_bytes()
        createdError = FailedCheckClassConformity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckClassConformity)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "isConform"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassConformity.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))

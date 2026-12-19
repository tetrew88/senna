"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedResetClassTimeToLive import *

class Test_failedResetClassTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetClassTimeToLive

            attribute:
                failedResetClassTimeToLive: class to test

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
        self.failedResetClassTimeToLive = FailedResetClassTimeToLive(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed reset class time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedResetClassTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedResetClassTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedResetClassTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedResetClassTimeToLive, FailedResetClassTimeToLive)
        assert isinstance(self.failedResetClassTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetClassTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetClassTimeToLive, ClassError)
        assert isinstance(self.failedResetClassTimeToLive, ClassEvent)
        assert isinstance(self.failedResetClassTimeToLive, Error)
        assert isinstance(self.failedResetClassTimeToLive, Event)
        assert isinstance(self.failedResetClassTimeToLive, MainClass)
        assert isinstance(self.failedResetClassTimeToLive, Exception)

        assert self.failedResetClassTimeToLive.id == 1
        assert self.failedResetClassTimeToLive.targetId == 42
        assert self.failedResetClassTimeToLive.eventType == "classLifeCycleError"
        assert self.failedResetClassTimeToLive.event == "failed reset class time to live"
        assert self.failedResetClassTimeToLive.eventCode == 500
        assert self.failedResetClassTimeToLive.classType == "FailedResetClassTimeToLive"
        assert self.failedResetClassTimeToLive.className == "FailedResetClassTimeToLive"
        assert self.failedResetClassTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedResetClassTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed reset class time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedResetClassTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedResetClassTimeToLive):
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
            FailedResetClassTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedResetClassTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedResetClassTimeToLive.to_dict()
        createdError = FailedResetClassTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedResetClassTimeToLive)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetClassTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetClassTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedResetClassTimeToLive.to_json()
        createdError = FailedResetClassTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedResetClassTimeToLive)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetClassTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetClassTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedResetClassTimeToLive.to_bytes()
        createdError = FailedResetClassTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedResetClassTimeToLive)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedResetClassTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetClassTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

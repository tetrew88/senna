"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClassTimeToLive import *

class Test_failedUpdateClassTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClassTimeToLive

            attribute:
                failedUpdateClassTimeToLive: class to test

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
        self.failedUpdateClassTimeToLive = FailedUpdateClassTimeToLive(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleError",
            event="failed update class time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClassTimeToLive",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClassTimeToLive",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassTimeToLiveTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClassTimeToLive, FailedUpdateClassTimeToLive)
        assert isinstance(self.failedUpdateClassTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateClassTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateClassTimeToLive, ClassError)
        assert isinstance(self.failedUpdateClassTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateClassTimeToLive, Error)
        assert isinstance(self.failedUpdateClassTimeToLive, Event)
        assert isinstance(self.failedUpdateClassTimeToLive, MainClass)
        assert isinstance(self.failedUpdateClassTimeToLive, Exception)

        assert self.failedUpdateClassTimeToLive.id == 1
        assert self.failedUpdateClassTimeToLive.targetId == 42
        assert self.failedUpdateClassTimeToLive.eventType == "classLifeCycleError"
        assert self.failedUpdateClassTimeToLive.event == "failed update class time to live"
        assert self.failedUpdateClassTimeToLive.eventCode == 500
        assert self.failedUpdateClassTimeToLive.classType == "FailedUpdateClassTimeToLive"
        assert self.failedUpdateClassTimeToLive.className == "FailedUpdateClassTimeToLive"
        assert self.failedUpdateClassTimeToLive.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClassTimeToLive(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classLifeCycleError"
        assert defaultErr.event == "failed update class time to live"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClassTimeToLive"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClassTimeToLive):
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
            FailedUpdateClassTimeToLive(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedUpdateClassTimeToLive(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClassTimeToLive.to_dict()
        createdError = FailedUpdateClassTimeToLive.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClassTimeToLive)
        assert isinstance(createdError, ClassLifeCycleError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassTimeToLive.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClassTimeToLive.to_json()
        createdError = FailedUpdateClassTimeToLive.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClassTimeToLive)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassTimeToLive.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClassTimeToLive.to_bytes()
        createdError = FailedUpdateClassTimeToLive.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClassTimeToLive)
        assert isinstance(createdError, ClassLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "classLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassTimeToLive.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))

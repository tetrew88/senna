"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassEquality import *

class Test_failedCheckClassEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckClassEquality

            attribute:
                failedCheckClassEquality: class to test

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
        self.failedCheckClassEquality = FailedCheckClassEquality(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetClass",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classComparisonError",
            event="failed check class equality",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckClassEquality",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckClassEquality",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckClassEqualityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckClassEquality, FailedCheckClassEquality)
        assert isinstance(self.failedCheckClassEquality, ClassComparisonError)
        assert isinstance(self.failedCheckClassEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckClassEquality, ClassError)
        assert isinstance(self.failedCheckClassEquality, ClassEvent)
        assert isinstance(self.failedCheckClassEquality, Error)
        assert isinstance(self.failedCheckClassEquality, Event)
        assert isinstance(self.failedCheckClassEquality, MainClass)
        assert isinstance(self.failedCheckClassEquality, Exception)

        assert self.failedCheckClassEquality.id == 1
        assert self.failedCheckClassEquality.comparedId == 99
        assert self.failedCheckClassEquality.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckClassEquality.targetId == 42
        assert self.failedCheckClassEquality.eventType == "classComparisonError"
        assert self.failedCheckClassEquality.event == "failed check class equality"
        assert self.failedCheckClassEquality.eventCode == 500
        assert self.failedCheckClassEquality.classType == "FailedCheckClassEquality"
        assert self.failedCheckClassEquality.className == "FailedCheckClassEquality"
        assert self.failedCheckClassEquality.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckClassEquality(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classComparisonError"
        assert defaultErr.event == "failed check class equality"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckClassEquality"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckClassEquality):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            FailedCheckClassEquality(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckClassEquality(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckClassEquality(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckClassEquality.to_dict()
        createdError = FailedCheckClassEquality.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckClassEquality)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassEquality.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckClassEquality.to_json()
        createdError = FailedCheckClassEquality.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckClassEquality)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassEquality.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckClassEquality.to_bytes()
        createdError = FailedCheckClassEquality.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckClassEquality)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassEquality.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))
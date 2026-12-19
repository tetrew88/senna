"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.failedCheckClassDiff import *

class Test_failedCheckClassDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckClassDiff

            attribute:
                failedCheckClassDiff: class to test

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
        self.failedCheckClassDiff = FailedCheckClassDiff(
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
            event="failed check class diff",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckClassDiff",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckClassDiff",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckClassDiffTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckClassDiff, FailedCheckClassDiff)
        assert isinstance(self.failedCheckClassDiff, ClassComparisonError)
        assert isinstance(self.failedCheckClassDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckClassDiff, ClassError)
        assert isinstance(self.failedCheckClassDiff, ClassEvent)
        assert isinstance(self.failedCheckClassDiff, Error)
        assert isinstance(self.failedCheckClassDiff, Event)
        assert isinstance(self.failedCheckClassDiff, MainClass)
        assert isinstance(self.failedCheckClassDiff, Exception)

        assert self.failedCheckClassDiff.id == 1
        assert self.failedCheckClassDiff.comparedId == 99
        assert self.failedCheckClassDiff.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckClassDiff.targetId == 42
        assert self.failedCheckClassDiff.eventType == "classComparisonError"
        assert self.failedCheckClassDiff.event == "failed check class diff"
        assert self.failedCheckClassDiff.eventCode == 500
        assert self.failedCheckClassDiff.classType == "FailedCheckClassDiff"
        assert self.failedCheckClassDiff.className == "FailedCheckClassDiff"
        assert self.failedCheckClassDiff.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckClassDiff(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classComparisonError"
        assert defaultErr.event == "failed check class diff"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckClassDiff"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckClassDiff):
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
            FailedCheckClassDiff(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckClassDiff(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckClassDiff(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckClassDiff.to_dict()
        createdError = FailedCheckClassDiff.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckClassDiff)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassDiff.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckClassDiff.to_json()
        createdError = FailedCheckClassDiff.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckClassDiff)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassDiff.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckClassDiff.to_bytes()
        createdError = FailedCheckClassDiff.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckClassDiff)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckClassDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckClassDiff.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))

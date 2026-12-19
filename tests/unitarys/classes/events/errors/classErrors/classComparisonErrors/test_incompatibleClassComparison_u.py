"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.incompatibleClassComparison import *

class Test_incompatibleClassComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleClassComparison

            attribute:
                incompatibleClassComparison: class to test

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
        self.incompatibleClassComparison = IncompatibleClassComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetClass",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classComparisonError",
            event="incompatible class comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleClassComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleClassComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["incompatibleClassComparisonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.incompatibleClassComparison, IncompatibleClassComparison)
        assert isinstance(self.incompatibleClassComparison, ClassComparisonError)
        assert isinstance(self.incompatibleClassComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleClassComparison, ClassError)
        assert isinstance(self.incompatibleClassComparison, ClassEvent)
        assert isinstance(self.incompatibleClassComparison, Error)
        assert isinstance(self.incompatibleClassComparison, Event)
        assert isinstance(self.incompatibleClassComparison, MainClass)
        assert isinstance(self.incompatibleClassComparison, Exception)

        assert self.incompatibleClassComparison.id == 1
        assert self.incompatibleClassComparison.comparedId == 99
        assert self.incompatibleClassComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleClassComparison.targetId == 42
        assert self.incompatibleClassComparison.eventType == "classComparisonError"
        assert self.incompatibleClassComparison.event == "incompatible class comparison"
        assert self.incompatibleClassComparison.eventCode == 422
        assert self.incompatibleClassComparison.classType == "IncompatibleClassComparison"
        assert self.incompatibleClassComparison.className == "IncompatibleClassComparison"
        assert self.incompatibleClassComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleClassComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classComparisonError"
        assert defaultErr.event == "incompatible class comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleClassComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleClassComparison):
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
            IncompatibleClassComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleClassComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleClassComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleClassComparison.to_dict()
        createdError = IncompatibleClassComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleClassComparison)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleClassComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleClassComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleClassComparison.to_json()
        createdError = IncompatibleClassComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleClassComparison)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleClassComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleClassComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleClassComparison.to_bytes()
        createdError = IncompatibleClassComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleClassComparison)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleClassComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleClassComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))
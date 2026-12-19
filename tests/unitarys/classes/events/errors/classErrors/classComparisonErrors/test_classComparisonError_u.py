"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.classComparisonError import *

class Test_classComparisonError_u(unittest.TestCase):
    """
        testing class of the ClassComparisonError

            attribute:
                classComparisonError: class to test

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
        self.classComparisonError = ClassComparisonError(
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
            event="class comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassComparisonError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassComparisonError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classComparisonErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classComparisonError, ClassComparisonError)
        assert isinstance(self.classComparisonError, ClassComparisonEvent)
        assert isinstance(self.classComparisonError, ClassError)
        assert isinstance(self.classComparisonError, ClassEvent)
        assert isinstance(self.classComparisonError, Error)
        assert isinstance(self.classComparisonError, Event)
        assert isinstance(self.classComparisonError, MainClass)
        assert isinstance(self.classComparisonError, Exception)

        assert self.classComparisonError.id == 1
        assert self.classComparisonError.comparedId == 99
        assert self.classComparisonError.comparedClassUuid == "compared-target-uuid-5678"
        assert self.classComparisonError.targetId == 42
        assert self.classComparisonError.eventType == "classComparisonError"
        assert self.classComparisonError.event == "class comparison error"
        assert self.classComparisonError.eventCode == 500
        assert self.classComparisonError.classType == "ClassComparisonError"
        assert self.classComparisonError.className == "ClassComparisonError"
        assert self.classComparisonError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassComparisonError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classComparisonError"
        assert defaultErr.event == "class comparison error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassComparisonError"
        assert defaultErr.isConform == True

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
            ClassComparisonError(comparedId="bad_int")
        with self.assertRaises(TypeError):
            ClassComparisonError(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            ClassComparisonError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classComparisonError.to_dict()
        createdError = ClassComparisonError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassComparisonEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassComparisonError.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classComparisonError.to_json()
        createdError = ClassComparisonError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassComparisonError.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classComparisonError.to_bytes()
        createdError = ClassComparisonError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassComparisonError.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))

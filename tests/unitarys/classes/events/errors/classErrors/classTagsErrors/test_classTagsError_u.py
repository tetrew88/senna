"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.classTagsError import *

class Test_classTagsError_u(unittest.TestCase):
    """
        testing class of the ClassTagsError

            attribute:
                classTagsError: class to test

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
        self.classTagsError = ClassTagsError(
            id=1,
            tagAction="add",
            targetTag="critical",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagsError",
            event="class tags error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassTagsError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTagsError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTagsErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTagsError, ClassTagsError)
        assert isinstance(self.classTagsError, ClassTagsEvent)
        assert isinstance(self.classTagsError, ClassError)
        assert isinstance(self.classTagsError, ClassEvent)
        assert isinstance(self.classTagsError, Error)
        assert isinstance(self.classTagsError, Event)
        assert isinstance(self.classTagsError, MainClass)
        assert isinstance(self.classTagsError, Exception)

        assert self.classTagsError.id == 1
        assert self.classTagsError.tagAction == "add"
        assert self.classTagsError.targetTag == "critical"
        assert self.classTagsError.targetId == 42
        assert self.classTagsError.eventType == "classTagsError"
        assert self.classTagsError.event == "class tags error"
        assert self.classTagsError.eventCode == 500
        assert self.classTagsError.classType == "ClassTagsError"
        assert self.classTagsError.className == "ClassTagsError"
        assert self.classTagsError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassTagsError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == ""
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classTagsError"
        assert defaultErr.event == "class tags error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassTagsError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            ClassTagsError(tagAction=123)
        with self.assertRaises(TypeError):
            ClassTagsError(targetTag=123)
        with self.assertRaises(TypeError):
            ClassTagsError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTagsError.to_dict()
        createdError = ClassTagsError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassTagsEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassTagsError.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTagsError.to_json()
        createdError = ClassTagsError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassTagsError.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTagsError.to_bytes()
        createdError = ClassTagsError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassTagsError.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))

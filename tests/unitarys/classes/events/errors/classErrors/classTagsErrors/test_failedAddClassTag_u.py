"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedAddClassTag import *

class Test_failedAddClassTag_u(unittest.TestCase):
    """
        testing class of the FailedAddClassTag

            attribute:
                failedAddClassTag: class to test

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
        self.failedAddClassTag = FailedAddClassTag(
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
            event="failed add class tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddClassTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddClassTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddClassTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddClassTag, FailedAddClassTag)
        assert isinstance(self.failedAddClassTag, ClassTagsError)
        assert isinstance(self.failedAddClassTag, ClassTagsEvent)
        assert isinstance(self.failedAddClassTag, ClassError)
        assert isinstance(self.failedAddClassTag, ClassEvent)
        assert isinstance(self.failedAddClassTag, Error)
        assert isinstance(self.failedAddClassTag, Event)
        assert isinstance(self.failedAddClassTag, MainClass)
        assert isinstance(self.failedAddClassTag, Exception)

        assert self.failedAddClassTag.id == 1
        assert self.failedAddClassTag.tagAction == "add"
        assert self.failedAddClassTag.targetTag == "critical"
        assert self.failedAddClassTag.targetId == 42
        assert self.failedAddClassTag.eventType == "classTagsError"
        assert self.failedAddClassTag.event == "failed add class tag"
        assert self.failedAddClassTag.eventCode == 500
        assert self.failedAddClassTag.classType == "FailedAddClassTag"
        assert self.failedAddClassTag.className == "FailedAddClassTag"
        assert self.failedAddClassTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddClassTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classTagsError"
        assert defaultErr.event == "failed add class tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddClassTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddClassTag):
            raise defaultErr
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
            FailedAddClassTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddClassTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddClassTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddClassTag.to_dict()
        createdError = FailedAddClassTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddClassTag)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddClassTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddClassTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddClassTag.to_json()
        createdError = FailedAddClassTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddClassTag)
        assert isinstance(createdError, ClassTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddClassTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddClassTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddClassTag.to_bytes()
        createdError = FailedAddClassTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddClassTag)
        assert isinstance(createdError, ClassTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddClassTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddClassTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))

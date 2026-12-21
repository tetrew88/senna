"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedRemoveClassTag import *

class Test_failedRemoveClassTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveClassTag

            attribute:
                failedRemoveClassTag: class to test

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
        self.failedRemoveClassTag = FailedRemoveClassTag(
            id=1,
            tagAction="remove",
            targetTag="critical",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagsError",
            event="failed remove class tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRemoveClassTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRemoveClassTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRemoveClassTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRemoveClassTag, FailedRemoveClassTag)
        assert isinstance(self.failedRemoveClassTag, ClassTagsError)
        assert isinstance(self.failedRemoveClassTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveClassTag, ClassError)
        assert isinstance(self.failedRemoveClassTag, ClassEvent)
        assert isinstance(self.failedRemoveClassTag, Error)
        assert isinstance(self.failedRemoveClassTag, Event)
        assert isinstance(self.failedRemoveClassTag, MainClass)
        assert isinstance(self.failedRemoveClassTag, Exception)

        assert self.failedRemoveClassTag.id == 1
        assert self.failedRemoveClassTag.tagAction == "remove"
        assert self.failedRemoveClassTag.targetTag == "critical"
        assert self.failedRemoveClassTag.targetId == 42
        assert self.failedRemoveClassTag.eventType == "classTagsError"
        assert self.failedRemoveClassTag.event == "failed remove class tag"
        assert self.failedRemoveClassTag.eventCode == 500
        assert self.failedRemoveClassTag.classType == "FailedRemoveClassTag"
        assert self.failedRemoveClassTag.className == "FailedRemoveClassTag"
        assert self.failedRemoveClassTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRemoveClassTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "remove"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classTagsError"
        assert defaultErr.event == "failed remove class tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRemoveClassTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRemoveClassTag):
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
            FailedRemoveClassTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedRemoveClassTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedRemoveClassTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRemoveClassTag.to_dict()
        createdError = FailedRemoveClassTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRemoveClassTag)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveClassTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveClassTag.__init_from_dict__({"tagAction": "remove"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRemoveClassTag.to_json()
        createdError = FailedRemoveClassTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRemoveClassTag)
        assert isinstance(createdError, ClassTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveClassTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveClassTag.__init_from_json__(json.dumps({"tagAction": "remove"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRemoveClassTag.to_bytes()
        createdError = FailedRemoveClassTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRemoveClassTag)
        assert isinstance(createdError, ClassTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveClassTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveClassTag.__init_from_bytes__(json.dumps({"tagAction": "remove"}).encode(BYTES_ENCODING))

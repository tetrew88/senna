"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classTagsErrors.failedUpdateClassTags import *

class Test_failedUpdateClassTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClassTags

            attribute:
                failedUpdateClassTags: class to test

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
        self.failedUpdateClassTags = FailedUpdateClassTags(
            id=1,
            tagAction="update",
            targetTag="critical",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagsError",
            event="failed update class tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClassTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClassTags",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassTagsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClassTags, FailedUpdateClassTags)
        assert isinstance(self.failedUpdateClassTags, ClassTagsError)
        assert isinstance(self.failedUpdateClassTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateClassTags, ClassError)
        assert isinstance(self.failedUpdateClassTags, ClassEvent)
        assert isinstance(self.failedUpdateClassTags, Error)
        assert isinstance(self.failedUpdateClassTags, Event)
        assert isinstance(self.failedUpdateClassTags, MainClass)
        assert isinstance(self.failedUpdateClassTags, Exception)

        assert self.failedUpdateClassTags.id == 1
        assert self.failedUpdateClassTags.tagAction == "update"
        assert self.failedUpdateClassTags.targetTag == "critical"
        assert self.failedUpdateClassTags.targetId == 42
        assert self.failedUpdateClassTags.eventType == "classTagsError"
        assert self.failedUpdateClassTags.event == "failed update class tags"
        assert self.failedUpdateClassTags.eventCode == 500
        assert self.failedUpdateClassTags.classType == "FailedUpdateClassTags"
        assert self.failedUpdateClassTags.className == "FailedUpdateClassTags"
        assert self.failedUpdateClassTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClassTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classTagsError"
        assert defaultErr.event == "failed update class tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClassTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClassTags):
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
            FailedUpdateClassTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateClassTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateClassTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClassTags.to_dict()
        createdError = FailedUpdateClassTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClassTags)
        assert isinstance(createdError, ClassTagsError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClassTags.to_json()
        createdError = FailedUpdateClassTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClassTags)
        assert isinstance(createdError, ClassTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClassTags.to_bytes()
        createdError = FailedUpdateClassTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClassTags)
        assert isinstance(createdError, ClassTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "classTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))

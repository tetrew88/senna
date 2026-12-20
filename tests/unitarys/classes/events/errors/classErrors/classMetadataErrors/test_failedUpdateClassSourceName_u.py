"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassSourceName import *

class Test_failedUpdateClassSourceName_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClassSourceName

            attribute:
                failedUpdateClassSourceName: class to test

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
        self.failedUpdateClassSourceName = FailedUpdateClassSourceName(
            id=1,
            metadataField="sourceName",
            modifiedKeys=["sourceName"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataError",
            event="failed update class source name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClassSourceName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClassSourceName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassSourceNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClassSourceName, FailedUpdateClassSourceName)
        assert isinstance(self.failedUpdateClassSourceName, ClassMetadataError)
        assert isinstance(self.failedUpdateClassSourceName, ClassMetadataEvent)
        assert isinstance(self.failedUpdateClassSourceName, ClassError)
        assert isinstance(self.failedUpdateClassSourceName, ClassEvent)
        assert isinstance(self.failedUpdateClassSourceName, Error)
        assert isinstance(self.failedUpdateClassSourceName, Event)
        assert isinstance(self.failedUpdateClassSourceName, MainClass)
        assert isinstance(self.failedUpdateClassSourceName, Exception)

        assert self.failedUpdateClassSourceName.id == 1
        assert self.failedUpdateClassSourceName.metadataField == "sourceName"
        assert self.failedUpdateClassSourceName.modifiedKeys == ["sourceName"]
        assert self.failedUpdateClassSourceName.targetId == 42
        assert self.failedUpdateClassSourceName.eventType == "classMetadataError"
        assert self.failedUpdateClassSourceName.event == "failed update class source name"
        assert self.failedUpdateClassSourceName.eventCode == 500
        assert self.failedUpdateClassSourceName.classType == "FailedUpdateClassSourceName"
        assert self.failedUpdateClassSourceName.className == "FailedUpdateClassSourceName"
        assert self.failedUpdateClassSourceName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClassSourceName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "sourceName"
        assert defaultErr.modifiedKeys == ["sourceName"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classMetadataError"
        assert defaultErr.event == "failed update class source name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClassSourceName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClassSourceName):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            FailedUpdateClassSourceName(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateClassSourceName(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateClassSourceName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClassSourceName.to_dict()
        createdError = FailedUpdateClassSourceName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClassSourceName)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "sourceName"
        assert createdError.modifiedKeys == ["sourceName"]
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassSourceName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassSourceName.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClassSourceName.to_json()
        createdError = FailedUpdateClassSourceName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClassSourceName)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassSourceName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassSourceName.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClassSourceName.to_bytes()
        createdError = FailedUpdateClassSourceName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClassSourceName)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "sourceName"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassSourceName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassSourceName.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))

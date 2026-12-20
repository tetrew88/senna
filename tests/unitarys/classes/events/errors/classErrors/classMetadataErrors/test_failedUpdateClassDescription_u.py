"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassDescription import *

class Test_failedUpdateClassDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClassDescription

            attribute:
                failedUpdateClassDescription: class to test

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
        self.failedUpdateClassDescription = FailedUpdateClassDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataError",
            event="failed update class description",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClassDescription",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClassDescription",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassDescriptionTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClassDescription, FailedUpdateClassDescription)
        assert isinstance(self.failedUpdateClassDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateClassDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateClassDescription, ClassError)
        assert isinstance(self.failedUpdateClassDescription, ClassEvent)
        assert isinstance(self.failedUpdateClassDescription, Error)
        assert isinstance(self.failedUpdateClassDescription, Event)
        assert isinstance(self.failedUpdateClassDescription, MainClass)
        assert isinstance(self.failedUpdateClassDescription, Exception)

        assert self.failedUpdateClassDescription.id == 1
        assert self.failedUpdateClassDescription.metadataField == "description"
        assert self.failedUpdateClassDescription.modifiedKeys == ["description"]
        assert self.failedUpdateClassDescription.targetId == 42
        assert self.failedUpdateClassDescription.eventType == "classMetadataError"
        assert self.failedUpdateClassDescription.event == "failed update class description"
        assert self.failedUpdateClassDescription.eventCode == 500
        assert self.failedUpdateClassDescription.classType == "FailedUpdateClassDescription"
        assert self.failedUpdateClassDescription.className == "FailedUpdateClassDescription"
        assert self.failedUpdateClassDescription.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClassDescription(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "description"
        assert defaultErr.modifiedKeys == ["description"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classMetadataError"
        assert defaultErr.event == "failed update class description"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClassDescription"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClassDescription):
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
            FailedUpdateClassDescription(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateClassDescription(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateClassDescription(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClassDescription.to_dict()
        createdError = FailedUpdateClassDescription.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClassDescription)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassDescription.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClassDescription.to_json()
        createdError = FailedUpdateClassDescription.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClassDescription)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassDescription.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClassDescription.to_bytes()
        createdError = FailedUpdateClassDescription.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClassDescription)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassDescription.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))

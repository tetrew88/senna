"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.classMetadataError import *

class Test_classMetadataError_u(unittest.TestCase):
    """
        testing class of the ClassMetadataError

            attribute:
                classMetadataError: class to test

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
        self.classMetadataError = ClassMetadataError(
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
            event="class metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classMetadataError, ClassMetadataError)
        assert isinstance(self.classMetadataError, ClassMetadataEvent)
        assert isinstance(self.classMetadataError, ClassError)
        assert isinstance(self.classMetadataError, ClassEvent)
        assert isinstance(self.classMetadataError, Error)
        assert isinstance(self.classMetadataError, Event)
        assert isinstance(self.classMetadataError, MainClass)
        assert isinstance(self.classMetadataError, Exception)

        assert self.classMetadataError.id == 1
        assert self.classMetadataError.metadataField == "description"
        assert self.classMetadataError.modifiedKeys == ["description"]
        assert self.classMetadataError.targetId == 42
        assert self.classMetadataError.eventType == "classMetadataError"
        assert self.classMetadataError.event == "class metadata error"
        assert self.classMetadataError.eventCode == 500
        assert self.classMetadataError.classType == "ClassMetadataError"
        assert self.classMetadataError.className == "ClassMetadataError"
        assert self.classMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classMetadataError"
        assert defaultErr.event == "class metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassMetadataError"
        assert defaultErr.isConform == True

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
            ClassMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            ClassMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classMetadataError.to_dict()
        createdError = ClassMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classMetadataError.to_json()
        createdError = ClassMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classMetadataError.to_bytes()
        createdError = ClassMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))

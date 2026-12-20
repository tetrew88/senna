"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassExtraData import *

class Test_failedUpdateClassExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClassExtraData

            attribute:
                failedUpdateClassExtraData: class to test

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
        self.failedUpdateClassExtraData = FailedUpdateClassExtraData(
            id=1,
            metadataField="extraData",
            modifiedKeys=["zone", "sensorMode"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataError",
            event="failed update class extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClassExtraData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClassExtraData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassExtraDataTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClassExtraData, FailedUpdateClassExtraData)
        assert isinstance(self.failedUpdateClassExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateClassExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateClassExtraData, ClassError)
        assert isinstance(self.failedUpdateClassExtraData, ClassEvent)
        assert isinstance(self.failedUpdateClassExtraData, Error)
        assert isinstance(self.failedUpdateClassExtraData, Event)
        assert isinstance(self.failedUpdateClassExtraData, MainClass)
        assert isinstance(self.failedUpdateClassExtraData, Exception)

        assert self.failedUpdateClassExtraData.id == 1
        assert self.failedUpdateClassExtraData.metadataField == "extraData"
        assert self.failedUpdateClassExtraData.modifiedKeys == ["zone", "sensorMode"]
        assert self.failedUpdateClassExtraData.targetId == 42
        assert self.failedUpdateClassExtraData.eventType == "classMetadataError"
        assert self.failedUpdateClassExtraData.event == "failed update class extra data"
        assert self.failedUpdateClassExtraData.eventCode == 500
        assert self.failedUpdateClassExtraData.classType == "FailedUpdateClassExtraData"
        assert self.failedUpdateClassExtraData.className == "FailedUpdateClassExtraData"
        assert self.failedUpdateClassExtraData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClassExtraData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "extraData"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classMetadataError"
        assert defaultErr.event == "failed update class extra data"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClassExtraData"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClassExtraData):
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
            FailedUpdateClassExtraData(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClassExtraData.to_dict()
        createdError = FailedUpdateClassExtraData.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClassExtraData)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "extraData"
        assert createdError.modifiedKeys == ["zone", "sensorMode"]
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassExtraData.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClassExtraData.to_json()
        createdError = FailedUpdateClassExtraData.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClassExtraData)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassExtraData.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClassExtraData.to_bytes()
        createdError = FailedUpdateClassExtraData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClassExtraData)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassExtraData.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))

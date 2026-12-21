"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedSaveClass import *

class Test_failedSaveClass_u(unittest.TestCase):
    """
        testing class of the FailedSaveClass

            attribute:
                failedSaveClass: class to test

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
        self.failedSaveClass = FailedSaveClass(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageError",
            event="failed save class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSaveClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSaveClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSaveClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSaveClass, FailedSaveClass)
        assert isinstance(self.failedSaveClass, ClassStorageError)
        assert isinstance(self.failedSaveClass, ClassStorageEvent)
        assert isinstance(self.failedSaveClass, ClassError)
        assert isinstance(self.failedSaveClass, ClassEvent)
        assert isinstance(self.failedSaveClass, Error)
        assert isinstance(self.failedSaveClass, Event)
        assert isinstance(self.failedSaveClass, MainClass)
        assert isinstance(self.failedSaveClass, Exception)

        assert self.failedSaveClass.id == 1
        assert self.failedSaveClass.storageName == "local_sqlite"
        assert self.failedSaveClass.storageAction == "save"
        assert self.failedSaveClass.targetId == 42
        assert self.failedSaveClass.eventType == "classStorageError"
        assert self.failedSaveClass.event == "failed save class"
        assert self.failedSaveClass.eventCode == 500
        assert self.failedSaveClass.classType == "FailedSaveClass"
        assert self.failedSaveClass.className == "FailedSaveClass"
        assert self.failedSaveClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSaveClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "save"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStorageError"
        assert defaultErr.event == "failed save class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSaveClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSaveClass):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FailedSaveClass(storageName=123)
        with self.assertRaises(TypeError):
            FailedSaveClass(storageAction=123)
        with self.assertRaises(TypeError):
            FailedSaveClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSaveClass.to_dict()
        createdError = FailedSaveClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSaveClass)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveClass.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSaveClass.to_json()
        createdError = FailedSaveClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSaveClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveClass.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSaveClass.to_bytes()
        createdError = FailedSaveClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSaveClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveClass.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))

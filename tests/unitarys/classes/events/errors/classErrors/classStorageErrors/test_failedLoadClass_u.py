"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedLoadClass import *

class Test_failedLoadClass_u(unittest.TestCase):
    """
        testing class of the FailedLoadClass

            attribute:
                failedLoadClass: class to test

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
        self.failedLoadClass = FailedLoadClass(
            id=1,
            storageName="local_sqlite",
            storageAction="load",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageError",
            event="failed load class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLoadClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLoadClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLoadClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLoadClass, FailedLoadClass)
        assert isinstance(self.failedLoadClass, ClassStorageError)
        assert isinstance(self.failedLoadClass, ClassStorageEvent)
        assert isinstance(self.failedLoadClass, ClassError)
        assert isinstance(self.failedLoadClass, ClassEvent)
        assert isinstance(self.failedLoadClass, Error)
        assert isinstance(self.failedLoadClass, Event)
        assert isinstance(self.failedLoadClass, MainClass)
        assert isinstance(self.failedLoadClass, Exception)

        assert self.failedLoadClass.id == 1
        assert self.failedLoadClass.storageName == "local_sqlite"
        assert self.failedLoadClass.storageAction == "load"
        assert self.failedLoadClass.targetId == 42
        assert self.failedLoadClass.eventType == "classStorageError"
        assert self.failedLoadClass.event == "failed load class"
        assert self.failedLoadClass.eventCode == 500
        assert self.failedLoadClass.classType == "FailedLoadClass"
        assert self.failedLoadClass.className == "FailedLoadClass"
        assert self.failedLoadClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLoadClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "load"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStorageError"
        assert defaultErr.event == "failed load class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLoadClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLoadClass):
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
            FailedLoadClass(storageName=123)
        with self.assertRaises(TypeError):
            FailedLoadClass(storageAction=123)
        with self.assertRaises(TypeError):
            FailedLoadClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLoadClass.to_dict()
        createdError = FailedLoadClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLoadClass)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "load"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadClass.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLoadClass.to_json()
        createdError = FailedLoadClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLoadClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadClass.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLoadClass.to_bytes()
        createdError = FailedLoadClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLoadClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadClass.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))

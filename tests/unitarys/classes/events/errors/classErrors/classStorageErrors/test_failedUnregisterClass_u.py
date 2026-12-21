"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedUnregisterClass import *

class Test_failedUnregisterClass_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterClass

            attribute:
                failedUnregisterClass: class to test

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
        self.failedUnregisterClass = FailedUnregisterClass(
            id=1,
            storageName="core_registry",
            storageAction="unregister",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageError",
            event="failed unregister class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnregisterClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnregisterClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnregisterClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterClass, FailedUnregisterClass)
        assert isinstance(self.failedUnregisterClass, ClassStorageError)
        assert isinstance(self.failedUnregisterClass, ClassStorageEvent)
        assert isinstance(self.failedUnregisterClass, ClassError)
        assert isinstance(self.failedUnregisterClass, ClassEvent)
        assert isinstance(self.failedUnregisterClass, Error)
        assert isinstance(self.failedUnregisterClass, Event)
        assert isinstance(self.failedUnregisterClass, MainClass)
        assert isinstance(self.failedUnregisterClass, Exception)

        assert self.failedUnregisterClass.id == 1
        assert self.failedUnregisterClass.storageName == "core_registry"
        assert self.failedUnregisterClass.storageAction == "unregister"
        assert self.failedUnregisterClass.targetId == 42
        assert self.failedUnregisterClass.eventType == "classStorageError"
        assert self.failedUnregisterClass.event == "failed unregister class"
        assert self.failedUnregisterClass.eventCode == 500
        assert self.failedUnregisterClass.classType == "FailedUnregisterClass"
        assert self.failedUnregisterClass.className == "FailedUnregisterClass"
        assert self.failedUnregisterClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnregisterClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "unregister"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStorageError"
        assert defaultErr.event == "failed unregister class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnregisterClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnregisterClass):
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
            FailedUnregisterClass(storageName=123)
        with self.assertRaises(TypeError):
            FailedUnregisterClass(storageAction=123)
        with self.assertRaises(TypeError):
            FailedUnregisterClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterClass.to_dict()
        createdError = FailedUnregisterClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnregisterClass)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "unregister"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterClass.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnregisterClass.to_json()
        createdError = FailedUnregisterClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnregisterClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterClass.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnregisterClass.to_bytes()
        createdError = FailedUnregisterClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnregisterClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterClass.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))

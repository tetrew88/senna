"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedRegisterClass import *

class Test_failedRegisterClass_u(unittest.TestCase):
    """
        testing class of the FailedRegisterClass

            attribute:
                failedRegisterClass: class to test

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
        self.failedRegisterClass = FailedRegisterClass(
            id=1,
            storageName="core_registry",
            storageAction="register",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageError",
            event="failed register class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRegisterClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRegisterClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRegisterClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRegisterClass, FailedRegisterClass)
        assert isinstance(self.failedRegisterClass, ClassStorageError)
        assert isinstance(self.failedRegisterClass, ClassStorageEvent)
        assert isinstance(self.failedRegisterClass, ClassError)
        assert isinstance(self.failedRegisterClass, ClassEvent)
        assert isinstance(self.failedRegisterClass, Error)
        assert isinstance(self.failedRegisterClass, Event)
        assert isinstance(self.failedRegisterClass, MainClass)
        assert isinstance(self.failedRegisterClass, Exception)

        assert self.failedRegisterClass.id == 1
        assert self.failedRegisterClass.storageName == "core_registry"
        assert self.failedRegisterClass.storageAction == "register"
        assert self.failedRegisterClass.targetId == 42
        assert self.failedRegisterClass.eventType == "classStorageError"
        assert self.failedRegisterClass.event == "failed register class"
        assert self.failedRegisterClass.eventCode == 500
        assert self.failedRegisterClass.classType == "FailedRegisterClass"
        assert self.failedRegisterClass.className == "FailedRegisterClass"
        assert self.failedRegisterClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRegisterClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "register"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStorageError"
        assert defaultErr.event == "failed register class"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRegisterClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRegisterClass):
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
            FailedRegisterClass(storageName=123)
        with self.assertRaises(TypeError):
            FailedRegisterClass(storageAction=123)
        with self.assertRaises(TypeError):
            FailedRegisterClass(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRegisterClass.to_dict()
        createdError = FailedRegisterClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRegisterClass)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "register"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRegisterClass.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRegisterClass.to_json()
        createdError = FailedRegisterClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRegisterClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRegisterClass.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRegisterClass.to_bytes()
        createdError = FailedRegisterClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRegisterClass)
        assert isinstance(createdError, ClassStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRegisterClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRegisterClass.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))
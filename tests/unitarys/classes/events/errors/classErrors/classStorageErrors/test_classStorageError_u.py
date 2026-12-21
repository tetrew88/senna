"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.classStorageError import *

class Test_classStorageError_u(unittest.TestCase):
    """
        testing class of the ClassStorageError

            attribute:
                classStorageError: class to test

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
        self.classStorageError = ClassStorageError(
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
            event="class storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classStorageError, ClassStorageError)
        assert isinstance(self.classStorageError, ClassStorageEvent)
        assert isinstance(self.classStorageError, ClassError)
        assert isinstance(self.classStorageError, ClassEvent)
        assert isinstance(self.classStorageError, Error)
        assert isinstance(self.classStorageError, Event)
        assert isinstance(self.classStorageError, MainClass)
        assert isinstance(self.classStorageError, Exception)

        assert self.classStorageError.id == 1
        assert self.classStorageError.storageName == "local_sqlite"
        assert self.classStorageError.storageAction == "save"
        assert self.classStorageError.targetId == 42
        assert self.classStorageError.eventType == "classStorageError"
        assert self.classStorageError.event == "class storage error"
        assert self.classStorageError.eventCode == 500
        assert self.classStorageError.classType == "ClassStorageError"
        assert self.classStorageError.className == "ClassStorageError"
        assert self.classStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStorageError"
        assert defaultErr.event == "class storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassStorageError"
        assert defaultErr.isConform == True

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
            ClassStorageError(storageName=123)
        with self.assertRaises(TypeError):
            ClassStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            ClassStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classStorageError.to_dict()
        createdError = ClassStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classStorageError.to_json()
        createdError = ClassStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classStorageError.to_bytes()
        createdError = ClassStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "classStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))
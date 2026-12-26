"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedDeserializeClass import *

class Test_failedDeserializeClass_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeClass

            attribute:
                failedDeserializeClass: class to test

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
        self.failedDeserializeClass = FailedDeserializeClass(
            id=1,
            serializationFormat="json",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classSerializationError",
            event="failed deserialize class",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeClass",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeClass",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeserializeClassTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeClass, FailedDeserializeClass)
        assert isinstance(self.failedDeserializeClass, ClassSerializationError)
        assert isinstance(self.failedDeserializeClass, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeClass, ClassError)
        assert isinstance(self.failedDeserializeClass, ClassEvent)
        assert isinstance(self.failedDeserializeClass, Error)
        assert isinstance(self.failedDeserializeClass, Event)
        assert isinstance(self.failedDeserializeClass, MainClass)
        assert isinstance(self.failedDeserializeClass, Exception)

        assert self.failedDeserializeClass.id == 1
        assert self.failedDeserializeClass.serializationFormat == "json"
        assert self.failedDeserializeClass.targetId == 42
        assert self.failedDeserializeClass.eventType == "classSerializationError"
        assert self.failedDeserializeClass.event == "failed deserialize class"
        assert self.failedDeserializeClass.eventCode == 422
        assert self.failedDeserializeClass.classType == "FailedDeserializeClass"
        assert self.failedDeserializeClass.className == "FailedDeserializeClass"
        assert self.failedDeserializeClass.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeClass(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classSerializationError"
        assert defaultErr.event == "failed deserialize class"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeClass"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeClass):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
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
            FailedDeserializeClass(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeClass(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeClass(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeClass.to_dict()
        createdError = FailedDeserializeClass.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeClass)
        assert isinstance(createdError, ClassSerializationError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeClass.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeClass.to_json()
        createdError = FailedDeserializeClass.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeClass)
        assert isinstance(createdError, ClassSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeClass.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeClass.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeClass.to_bytes()
        createdError = FailedDeserializeClass.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeClass)
        assert isinstance(createdError, ClassSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "classSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeClass.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeClass.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeClass(
            serializationFormat="json_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classSerializationError_identity",
            event="failed deserialize class_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeserializeClass_identity",
            description="instance of failed deserialize class error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeClass_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize class error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                FailedDeserializeClass.__init_from_dict__(instance.to_dict()),
                FailedDeserializeClass.__init_from_json__(instance.to_json()),
                FailedDeserializeClass.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags

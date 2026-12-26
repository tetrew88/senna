"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessError import *

class Test_classAccessError_u(unittest.TestCase):
    """
        testing class of the ClassAccessError

            attribute:
                classAccessError: class to test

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
        self.classAccessError = ClassAccessError(
            id=1,
            accessorName="testAccessor",
            accessType="inspect",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessError",
            event="class access error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassAccessError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassAccessError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classAccessErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classAccessError, ClassAccessError)
        assert isinstance(self.classAccessError, ClassAccessEvent)
        assert isinstance(self.classAccessError, ClassError)
        assert isinstance(self.classAccessError, ClassEvent)
        assert isinstance(self.classAccessError, Error)
        assert isinstance(self.classAccessError, Event)
        assert isinstance(self.classAccessError, MainClass)
        assert isinstance(self.classAccessError, Exception)

        assert self.classAccessError.id == 1
        assert self.classAccessError.accessorName == "testAccessor"
        assert self.classAccessError.accessType == "inspect"
        assert self.classAccessError.targetId == 42
        assert self.classAccessError.eventType == "classAccessError"
        assert self.classAccessError.event == "class access error"
        assert self.classAccessError.eventCode == 403
        assert self.classAccessError.classType == "ClassAccessError"
        assert self.classAccessError.className == "ClassAccessError"
        assert self.classAccessError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassAccessError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classAccessError"
        assert defaultErr.event == "class access error"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassAccessError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            ClassAccessError(accessorName=123)
        with self.assertRaises(TypeError):
            ClassAccessError(accessType=123)
        with self.assertRaises(TypeError):
            ClassAccessError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classAccessError.to_dict()
        createdError = ClassAccessError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassAccessEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "inspect"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassAccessError.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classAccessError.to_json()
        createdError = ClassAccessError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassAccessError.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classAccessError.to_bytes()
        createdError = ClassAccessError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassAccessError)
        assert isinstance(createdError, ClassError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "classAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassAccessError.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassAccessError(
            accessorName="_identity",
            accessType="read_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classAccessError_identity",
            event="class access error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ClassAccessError_identity",
            description="instance of class access error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassAccessError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class access error of the core_identity",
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
                ClassAccessError.__init_from_dict__(instance.to_dict()),
                ClassAccessError.__init_from_json__(instance.to_json()),
                ClassAccessError.__init_from_bytes__(instance.to_bytes())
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

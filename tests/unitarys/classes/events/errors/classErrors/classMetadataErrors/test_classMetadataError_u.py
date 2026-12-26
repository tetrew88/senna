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


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classMetadataError_identity",
            event="class metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ClassMetadataError_identity",
            description="instance of class metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class metadata error of the core_identity",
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
                ClassMetadataError.__init_from_dict__(instance.to_dict()),
                ClassMetadataError.__init_from_json__(instance.to_json()),
                ClassMetadataError.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags

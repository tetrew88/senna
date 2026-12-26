"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classUnlockedError import *

class Test_classUnlockedError_u(unittest.TestCase):
    """
        testing class of the ClassUnlockedError

            attribute:
                classUnlockedError: class to test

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
        self.classUnlockedError = ClassUnlockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateError",
            event="class unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=409,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassUnlockedError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUnlockedError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUnlockedErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUnlockedError, ClassUnlockedError)
        assert isinstance(self.classUnlockedError, ClassStateError)
        assert isinstance(self.classUnlockedError, ClassStateEvent)
        assert isinstance(self.classUnlockedError, ClassError)
        assert isinstance(self.classUnlockedError, ClassEvent)
        assert isinstance(self.classUnlockedError, Error)
        assert isinstance(self.classUnlockedError, Event)
        assert isinstance(self.classUnlockedError, MainClass)
        assert isinstance(self.classUnlockedError, Exception)

        assert self.classUnlockedError.id == 1
        assert self.classUnlockedError.stateName == "readOnly"
        assert self.classUnlockedError.oldState == "False"
        assert self.classUnlockedError.newState == "True"
        assert self.classUnlockedError.targetId == 42
        assert self.classUnlockedError.eventType == "classStateError"
        assert self.classUnlockedError.event == "class unlocked error"
        assert self.classUnlockedError.eventCode == 409
        assert self.classUnlockedError.classType == "ClassUnlockedError"
        assert self.classUnlockedError.className == "ClassUnlockedError"
        assert self.classUnlockedError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassUnlockedError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classStateError"
        assert defaultErr.event == "class unlocked error"
        assert defaultErr.eventCode == 409
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "ClassUnlockedError"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassUnlockedError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            ClassUnlockedError(stateName=123)
        with self.assertRaises(TypeError):
            ClassUnlockedError(oldState=123)
        with self.assertRaises(TypeError):
            ClassUnlockedError(newState=123)
        with self.assertRaises(TypeError):
            ClassUnlockedError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUnlockedError.to_dict()
        createdError = ClassUnlockedError.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassUnlockedError)
        assert isinstance(createdError, ClassStateError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassUnlockedError.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUnlockedError.to_json()
        createdError = ClassUnlockedError.__init_from_json__(validJson)

        assert isinstance(createdError, ClassUnlockedError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassUnlockedError.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUnlockedError.to_bytes()
        createdError = ClassUnlockedError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassUnlockedError)
        assert isinstance(createdError, ClassStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "classStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassUnlockedError.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassUnlockedError(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateError_identity",
            event="class unlocked error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=410,
            eventLevel=3,
            processed=True,
            id=1,
            classType="ClassUnlockedError_identity",
            description="instance of class unlocked error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassUnlockedError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class unlocked error_identity",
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
                ClassUnlockedError.__init_from_dict__(instance.to_dict()),
                ClassUnlockedError.__init_from_json__(instance.to_json()),
                ClassUnlockedError.__init_from_bytes__(instance.to_bytes())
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

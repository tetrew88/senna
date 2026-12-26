"""extra import"""
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classNotConform import *

class Test_classNotConform_u(unittest.TestCase):
    """
        testing class of the ClassNotConform

            attribute:
                classNotConform: class to test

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
        self.classNotConform = ClassNotConform(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classError",
            event="class not conform",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ClassNotConform",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassNotConform",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classNotConformTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classNotConform, ClassNotConform)
        assert isinstance(self.classNotConform, ClassError)
        assert isinstance(self.classNotConform, ClassEvent)
        assert isinstance(self.classNotConform, Error)
        assert isinstance(self.classNotConform, Event)
        assert isinstance(self.classNotConform, MainClass)
        assert isinstance(self.classNotConform, Exception)

        assert self.classNotConform.id == 1
        assert self.classNotConform.targetId == 42
        assert self.classNotConform.targetClassUuid == "test-target-uuid-1234"
        assert self.classNotConform.eventType == "classError"
        assert self.classNotConform.event == "class not conform"
        assert self.classNotConform.eventCode == 422
        assert self.classNotConform.classType == "ClassNotConform"
        assert self.classNotConform.className == "ClassNotConform"
        assert self.classNotConform.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ClassNotConform(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classError"
        assert defaultErr.event == "class not conform"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "ClassNotConform"
        assert defaultErr.isConform == True

        with self.assertRaises(ClassNotConform):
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
            ClassNotConform(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassNotConform(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassNotConform(eventType=123)

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classNotConform.to_dict()
        createdError = ClassNotConform.__init_from_dict__(validDict)

        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == validDict["targetId"]
        assert createdError.eventType == "classError"
        assert createdError.event == "class not conform"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassNotConform.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassNotConform.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classNotConform.to_json()
        createdError = ClassNotConform.__init_from_json__(validJson)

        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ClassError)
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassNotConform.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassNotConform.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classNotConform.to_bytes()
        createdError = ClassNotConform.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ClassNotConform)
        assert isinstance(createdError, ClassError)
        assert createdError.eventType == "classError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ClassNotConform.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassNotConform.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassNotConform(
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classError_identity",
            event="class not conform_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=2,
            processed=True,
            id=1,
            classType="ClassNotConform_identity",
            description="instance of class not conform error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassNotConform_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class not conform error_identity",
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
                ClassNotConform.__init_from_dict__(instance.to_dict()),
                ClassNotConform.__init_from_json__(instance.to_json()),
                ClassNotConform.__init_from_bytes__(instance.to_bytes())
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

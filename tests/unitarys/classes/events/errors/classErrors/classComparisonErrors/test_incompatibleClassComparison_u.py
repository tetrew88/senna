"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classComparisonErrors.incompatibleClassComparison import *

class Test_incompatibleClassComparison_u(unittest.TestCase):
    """
        testing class of the IncompatibleClassComparison

            attribute:
                incompatibleClassComparison: class to test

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
        self.incompatibleClassComparison = IncompatibleClassComparison(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="IncompatibleTargetClass",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classComparisonError",
            event="incompatible class comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="IncompatibleClassComparison",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="IncompatibleClassComparison",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["incompatibleClassComparisonTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.incompatibleClassComparison, IncompatibleClassComparison)
        assert isinstance(self.incompatibleClassComparison, ClassComparisonError)
        assert isinstance(self.incompatibleClassComparison, ClassComparisonEvent)
        assert isinstance(self.incompatibleClassComparison, ClassError)
        assert isinstance(self.incompatibleClassComparison, ClassEvent)
        assert isinstance(self.incompatibleClassComparison, Error)
        assert isinstance(self.incompatibleClassComparison, Event)
        assert isinstance(self.incompatibleClassComparison, MainClass)
        assert isinstance(self.incompatibleClassComparison, Exception)

        assert self.incompatibleClassComparison.id == 1
        assert self.incompatibleClassComparison.comparedId == 99
        assert self.incompatibleClassComparison.comparedClassUuid == "compared-target-uuid-5678"
        assert self.incompatibleClassComparison.targetId == 42
        assert self.incompatibleClassComparison.eventType == "classComparisonError"
        assert self.incompatibleClassComparison.event == "incompatible class comparison"
        assert self.incompatibleClassComparison.eventCode == 422
        assert self.incompatibleClassComparison.classType == "IncompatibleClassComparison"
        assert self.incompatibleClassComparison.className == "IncompatibleClassComparison"
        assert self.incompatibleClassComparison.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = IncompatibleClassComparison(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classComparisonError"
        assert defaultErr.event == "incompatible class comparison"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "IncompatibleClassComparison"
        assert defaultErr.isConform == True

        with self.assertRaises(IncompatibleClassComparison):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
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
            IncompatibleClassComparison(comparedId="bad_int")
        with self.assertRaises(TypeError):
            IncompatibleClassComparison(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            IncompatibleClassComparison(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.incompatibleClassComparison.to_dict()
        createdError = IncompatibleClassComparison.__init_from_dict__(validDict)

        assert isinstance(createdError, IncompatibleClassComparison)
        assert isinstance(createdError, ClassComparisonError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleClassComparison.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            IncompatibleClassComparison.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.incompatibleClassComparison.to_json()
        createdError = IncompatibleClassComparison.__init_from_json__(validJson)

        assert isinstance(createdError, IncompatibleClassComparison)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleClassComparison.__init_from_json__(False)
        with self.assertRaises(KeyError):
            IncompatibleClassComparison.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.incompatibleClassComparison.to_bytes()
        createdError = IncompatibleClassComparison.__init_from_bytes__(validBytes)

        assert isinstance(createdError, IncompatibleClassComparison)
        assert isinstance(createdError, ClassComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "classComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            IncompatibleClassComparison.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            IncompatibleClassComparison.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return IncompatibleClassComparison(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classComparisonError_identity",
            event="incompatible class comparison_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="IncompatibleClassComparison_identity",
            description="instance of incompatible class comparison error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="IncompatibleClassComparison_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an incompatible class comparison error_identity",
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
                IncompatibleClassComparison.__init_from_dict__(instance.to_dict()),
                IncompatibleClassComparison.__init_from_json__(instance.to_json()),
                IncompatibleClassComparison.__init_from_bytes__(instance.to_bytes())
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

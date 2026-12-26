"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.failedUpdateClassExtraData import *

class Test_failedUpdateClassExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateClassExtraData

            attribute:
                failedUpdateClassExtraData: class to test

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
        self.failedUpdateClassExtraData = FailedUpdateClassExtraData(
            id=1,
            metadataField="extraData",
            modifiedKeys=["zone", "sensorMode"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataError",
            event="failed update class extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateClassExtraData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateClassExtraData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateClassExtraDataTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateClassExtraData, FailedUpdateClassExtraData)
        assert isinstance(self.failedUpdateClassExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateClassExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateClassExtraData, ClassError)
        assert isinstance(self.failedUpdateClassExtraData, ClassEvent)
        assert isinstance(self.failedUpdateClassExtraData, Error)
        assert isinstance(self.failedUpdateClassExtraData, Event)
        assert isinstance(self.failedUpdateClassExtraData, MainClass)
        assert isinstance(self.failedUpdateClassExtraData, Exception)

        assert self.failedUpdateClassExtraData.id == 1
        assert self.failedUpdateClassExtraData.metadataField == "extraData"
        assert self.failedUpdateClassExtraData.modifiedKeys == ["zone", "sensorMode"]
        assert self.failedUpdateClassExtraData.targetId == 42
        assert self.failedUpdateClassExtraData.eventType == "classMetadataError"
        assert self.failedUpdateClassExtraData.event == "failed update class extra data"
        assert self.failedUpdateClassExtraData.eventCode == 500
        assert self.failedUpdateClassExtraData.classType == "FailedUpdateClassExtraData"
        assert self.failedUpdateClassExtraData.className == "FailedUpdateClassExtraData"
        assert self.failedUpdateClassExtraData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateClassExtraData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "extraData"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "classMetadataError"
        assert defaultErr.event == "failed update class extra data"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateClassExtraData"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateClassExtraData):
            raise defaultErr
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
            FailedUpdateClassExtraData(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateClassExtraData.to_dict()
        createdError = FailedUpdateClassExtraData.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateClassExtraData)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "extraData"
        assert createdError.modifiedKeys == ["zone", "sensorMode"]
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassExtraData.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateClassExtraData.to_json()
        createdError = FailedUpdateClassExtraData.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateClassExtraData)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassExtraData.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateClassExtraData.to_bytes()
        createdError = FailedUpdateClassExtraData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateClassExtraData)
        assert isinstance(createdError, ClassMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "classMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateClassExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateClassExtraData.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateClassExtraData(
            metadataField="extraData_identity",
            modifiedKeys=['description', 'tags'],
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classMetadataError_identity",
            event="failed update class extra data_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateClassExtraData_identity",
            description="instance of failed update class extra data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateClassExtraData_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update class extra data error_identity",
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
                FailedUpdateClassExtraData.__init_from_dict__(instance.to_dict()),
                FailedUpdateClassExtraData.__init_from_json__(instance.to_json()),
                FailedUpdateClassExtraData.__init_from_bytes__(instance.to_bytes())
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

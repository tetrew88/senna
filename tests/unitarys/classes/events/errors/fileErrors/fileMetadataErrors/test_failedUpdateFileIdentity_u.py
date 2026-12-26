"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileIdentity import *

class Test_failedUpdateFileIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateFileIdentity

            attribute:
                failedUpdateFileIdentity: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedUpdateFileIdentity = FailedUpdateFileIdentity(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileMetadataError",
            event="failed update file identity",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateFileIdentity",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateFileIdentity",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileIdentityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateFileIdentity, FailedUpdateFileIdentity)
        assert isinstance(self.failedUpdateFileIdentity, FileMetadataError)
        assert isinstance(self.failedUpdateFileIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateFileIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateFileIdentity, ClassError)
        assert isinstance(self.failedUpdateFileIdentity, FileError)
        assert isinstance(self.failedUpdateFileIdentity, FileEvent)
        assert isinstance(self.failedUpdateFileIdentity, ClassEvent)
        assert isinstance(self.failedUpdateFileIdentity, Error)
        assert isinstance(self.failedUpdateFileIdentity, Event)
        assert isinstance(self.failedUpdateFileIdentity, MainClass)
        assert isinstance(self.failedUpdateFileIdentity, Exception)

        assert self.failedUpdateFileIdentity.id == 1
        assert self.failedUpdateFileIdentity.metadataField == "identity"
        assert self.failedUpdateFileIdentity.modifiedKeys == ["className", "classCode"]
        assert self.failedUpdateFileIdentity.targetId == 42
        assert self.failedUpdateFileIdentity.eventType == "fileMetadataError"
        assert self.failedUpdateFileIdentity.event == "failed update file identity"
        assert self.failedUpdateFileIdentity.eventCode == 500
        assert self.failedUpdateFileIdentity.classType == "FailedUpdateFileIdentity"
        assert self.failedUpdateFileIdentity.className == "FailedUpdateFileIdentity"
        assert self.failedUpdateFileIdentity.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateFileIdentity(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "identity"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileMetadataError"
        assert defaultErr.event == "failed update file identity"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateFileIdentity"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateFileIdentity):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(FileError):
            raise defaultErr
        with self.assertRaises(FileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateFileIdentity(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateFileIdentity(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateFileIdentity(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateFileIdentity.to_dict()
        createdError = FailedUpdateFileIdentity.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "identity"
        assert createdError.modifiedKeys == ["className", "classCode"]
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileIdentity.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateFileIdentity.to_json()
        createdError = FailedUpdateFileIdentity.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "identity"
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileIdentity.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateFileIdentity.to_bytes()
        createdError = FailedUpdateFileIdentity.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateFileIdentity)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "identity"
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileIdentity.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedUpdateFileIdentity.set_target_from_file, self.failedUpdateFileIdentity.set_target_from_instance):
            self.failedUpdateFileIdentity.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateFileIdentity.targetId == 55
            assert self.failedUpdateFileIdentity.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateFileIdentity.targetClassName == "CustomFile"
            assert self.failedUpdateFileIdentity.targetClassId == 12
            assert self.failedUpdateFileIdentity.targetClassCode == 0x120
            assert self.failedUpdateFileIdentity.targetFilePath == sourceFile.filePath
            assert self.failedUpdateFileIdentity.targetFileName == sourceFile.fileName
            assert self.failedUpdateFileIdentity.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateFileIdentity.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateFileIdentity.targetId == 55
            assert self.failedUpdateFileIdentity.targetFileSize == sourceFile.fileSize

        self.failedUpdateFileIdentity.lock()
        assert self.failedUpdateFileIdentity.set_target_from_file(sourceFile) == False
        assert self.failedUpdateFileIdentity.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateFileIdentity.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateFileIdentity(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateFileIdentity.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateFileIdentity.targetFilePath == "data/updated.txt"
        assert self.failedUpdateFileIdentity.targetFileName == "updated.txt"
        assert self.failedUpdateFileIdentity.targetFileSize == 88
        assert self.failedUpdateFileIdentity.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateFileIdentity.targetId == 43
        assert self.failedUpdateFileIdentity.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateFileIdentity(
            metadataField="identity_identity",
            modifiedKeys=['description', 'tags'],
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileMetadataError_identity",
            event="failed update file identity_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileIdentity_identity",
            description="instance of failed update file identity error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileIdentity_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update file identity error_identity",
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
                FailedUpdateFileIdentity.__init_from_dict__(instance.to_dict()),
                FailedUpdateFileIdentity.__init_from_json__(instance.to_json()),
                FailedUpdateFileIdentity.__init_from_bytes__(instance.to_bytes())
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

"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileDescription import *

class Test_failedUpdateFileDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateFileDescription

            attribute:
                failedUpdateFileDescription: class to test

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
        self.failedUpdateFileDescription = FailedUpdateFileDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            event="failed update file description",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateFileDescription",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateFileDescription",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileDescriptionTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateFileDescription, FailedUpdateFileDescription)
        assert isinstance(self.failedUpdateFileDescription, FileMetadataError)
        assert isinstance(self.failedUpdateFileDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateFileDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateFileDescription, ClassError)
        assert isinstance(self.failedUpdateFileDescription, FileError)
        assert isinstance(self.failedUpdateFileDescription, FileEvent)
        assert isinstance(self.failedUpdateFileDescription, ClassEvent)
        assert isinstance(self.failedUpdateFileDescription, Error)
        assert isinstance(self.failedUpdateFileDescription, Event)
        assert isinstance(self.failedUpdateFileDescription, MainClass)
        assert isinstance(self.failedUpdateFileDescription, Exception)

        assert self.failedUpdateFileDescription.id == 1
        assert self.failedUpdateFileDescription.metadataField == "description"
        assert self.failedUpdateFileDescription.modifiedKeys == ["description"]
        assert self.failedUpdateFileDescription.targetId == 42
        assert self.failedUpdateFileDescription.eventType == "fileMetadataError"
        assert self.failedUpdateFileDescription.event == "failed update file description"
        assert self.failedUpdateFileDescription.eventCode == 500
        assert self.failedUpdateFileDescription.classType == "FailedUpdateFileDescription"
        assert self.failedUpdateFileDescription.className == "FailedUpdateFileDescription"
        assert self.failedUpdateFileDescription.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateFileDescription(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "description"
        assert defaultErr.modifiedKeys == ["description"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileMetadataError"
        assert defaultErr.event == "failed update file description"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateFileDescription"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateFileDescription):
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
            FailedUpdateFileDescription(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateFileDescription(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateFileDescription(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateFileDescription.to_dict()
        createdError = FailedUpdateFileDescription.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileDescription.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateFileDescription.to_json()
        createdError = FailedUpdateFileDescription.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileDescription.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateFileDescription.to_bytes()
        createdError = FailedUpdateFileDescription.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateFileDescription)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateFileDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateFileDescription.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateFileDescription.set_target_from_file, self.failedUpdateFileDescription.set_target_from_instance):
            self.failedUpdateFileDescription.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateFileDescription.targetId == 55
            assert self.failedUpdateFileDescription.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateFileDescription.targetClassName == "CustomFile"
            assert self.failedUpdateFileDescription.targetClassId == 12
            assert self.failedUpdateFileDescription.targetClassCode == 0x120
            assert self.failedUpdateFileDescription.targetFilePath == sourceFile.filePath
            assert self.failedUpdateFileDescription.targetFileName == sourceFile.fileName
            assert self.failedUpdateFileDescription.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateFileDescription.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateFileDescription.targetId == 55
            assert self.failedUpdateFileDescription.targetFileSize == sourceFile.fileSize

        self.failedUpdateFileDescription.lock()
        assert self.failedUpdateFileDescription.set_target_from_file(sourceFile) == False
        assert self.failedUpdateFileDescription.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateFileDescription.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateFileDescription(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateFileDescription.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateFileDescription.targetFilePath == "data/updated.txt"
        assert self.failedUpdateFileDescription.targetFileName == "updated.txt"
        assert self.failedUpdateFileDescription.targetFileSize == 88
        assert self.failedUpdateFileDescription.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateFileDescription.targetId == 43
        assert self.failedUpdateFileDescription.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateFileDescription(
            metadataField="description_identity",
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
            event="failed update file description_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileDescription_identity",
            description="instance of failed update file description error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileDescription_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update file description error_identity",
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
                FailedUpdateFileDescription.__init_from_dict__(instance.to_dict()),
                FailedUpdateFileDescription.__init_from_json__(instance.to_json()),
                FailedUpdateFileDescription.__init_from_bytes__(instance.to_bytes())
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

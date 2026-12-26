"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.fileMetadataError import *

class Test_fileMetadataError_u(unittest.TestCase):
    """
        testing class of the FileMetadataError

            attribute:
                fileMetadataError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.fileMetadataError = FileMetadataError(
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
            event="file metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileMetadataError, FileMetadataError)
        assert isinstance(self.fileMetadataError, ClassMetadataError)
        assert isinstance(self.fileMetadataError, ClassMetadataEvent)
        assert isinstance(self.fileMetadataError, ClassError)
        assert isinstance(self.fileMetadataError, FileError)
        assert isinstance(self.fileMetadataError, FileEvent)
        assert isinstance(self.fileMetadataError, ClassEvent)
        assert isinstance(self.fileMetadataError, Error)
        assert isinstance(self.fileMetadataError, Event)
        assert isinstance(self.fileMetadataError, MainClass)
        assert isinstance(self.fileMetadataError, Exception)

        assert self.fileMetadataError.id == 1
        assert self.fileMetadataError.metadataField == "description"
        assert self.fileMetadataError.modifiedKeys == ["description"]
        assert self.fileMetadataError.targetId == 42
        assert self.fileMetadataError.eventType == "fileMetadataError"
        assert self.fileMetadataError.event == "file metadata error"
        assert self.fileMetadataError.eventCode == 500
        assert self.fileMetadataError.classType == "FileMetadataError"
        assert self.fileMetadataError.className == "FileMetadataError"
        assert self.fileMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileMetadataError"
        assert defaultErr.event == "file metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileMetadataError"
        assert defaultErr.isConform == True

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
            FileMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            FileMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FileMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileMetadataError.to_dict()
        createdError = FileMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileMetadataError.to_json()
        createdError = FileMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, FileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileMetadataError.to_bytes()
        createdError = FileMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, FileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "fileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileMetadataError.set_target_from_file, self.fileMetadataError.set_target_from_instance):
            self.fileMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileMetadataError.targetId == 55
            assert self.fileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.fileMetadataError.targetClassName == "CustomFile"
            assert self.fileMetadataError.targetClassId == 12
            assert self.fileMetadataError.targetClassCode == 0x120
            assert self.fileMetadataError.targetFilePath == sourceFile.filePath
            assert self.fileMetadataError.targetFileName == sourceFile.fileName
            assert self.fileMetadataError.targetFileSize == sourceFile.fileSize
            assert self.fileMetadataError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileMetadataError.targetId == 55
            assert self.fileMetadataError.targetFileSize == sourceFile.fileSize

        self.fileMetadataError.lock()
        assert self.fileMetadataError.set_target_from_file(sourceFile) == False
        assert self.fileMetadataError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileMetadataError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileMetadataError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileMetadataError.targetFilePath == "data/updated.txt"
        assert self.fileMetadataError.targetFileName == "updated.txt"
        assert self.fileMetadataError.targetFileSize == 88
        assert self.fileMetadataError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileMetadataError.targetId == 43
        assert self.fileMetadataError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileMetadataError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileMetadataError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileMetadataError(targetFileName=123)
        with self.assertRaises(TypeError):
            FileMetadataError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileMetadataError, attrName, new=badValue):
                assert self.fileMetadataError.check_attributes_conformity() == False
                assert self.fileMetadataError.to_dict() == {}
                assert str(self.fileMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.fileMetadataError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileMetadataError)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileMetadataError.to_dict()
        checksum = self.fileMetadataError.checksum

        assert self.fileMetadataError.update(False) == False
        assert self.fileMetadataError.update({"unknownOnly": 123}) == False
        assert self.fileMetadataError.from_dict(False) == False
        assert self.fileMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassMetadataError, 'from_dict', return_value=False):
            assert self.fileMetadataError.from_dict(data) == False

        with patch.object(ClassMetadataError, 'to_dict', return_value=False):
            assert self.fileMetadataError.to_dict() == {}

        assert self.fileMetadataError.checksum == checksum

        self.fileMetadataError.lock()
        checksum = self.fileMetadataError.checksum
        assert self.fileMetadataError.update({"targetFileSize": 999}) == False
        assert self.fileMetadataError.from_dict(data) == False
        assert self.fileMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileMetadataError(
            metadataField="_identity",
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
            event="file metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileMetadataError_identity",
            description="instance of file metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all file metadata error of the core_identity",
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
                FileMetadataError.__init_from_dict__(instance.to_dict()),
                FileMetadataError.__init_from_json__(instance.to_json()),
                FileMetadataError.__init_from_bytes__(instance.to_bytes())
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

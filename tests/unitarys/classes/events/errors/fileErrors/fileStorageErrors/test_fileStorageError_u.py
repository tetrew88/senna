"""extra import"""
import json
import unittest
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.fileStorageError import *

class Test_fileStorageError_u(unittest.TestCase):
    """
        testing class of the FileStorageError

            attribute:
                fileStorageError: class to test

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
        self.fileStorageError = FileStorageError(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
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
            eventType="fileStorageError",
            event="file storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FileStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileStorageError, FileStorageError)
        assert isinstance(self.fileStorageError, ClassStorageError)
        assert isinstance(self.fileStorageError, ClassStorageEvent)
        assert isinstance(self.fileStorageError, ClassError)
        assert isinstance(self.fileStorageError, FileError)
        assert isinstance(self.fileStorageError, FileEvent)
        assert isinstance(self.fileStorageError, ClassEvent)
        assert isinstance(self.fileStorageError, Error)
        assert isinstance(self.fileStorageError, Event)
        assert isinstance(self.fileStorageError, MainClass)
        assert isinstance(self.fileStorageError, Exception)

        assert self.fileStorageError.id == 1
        assert self.fileStorageError.storageName == "local_sqlite"
        assert self.fileStorageError.storageAction == "save"
        assert self.fileStorageError.targetId == 42
        assert self.fileStorageError.eventType == "fileStorageError"
        assert self.fileStorageError.event == "file storage error"
        assert self.fileStorageError.eventCode == 500
        assert self.fileStorageError.classType == "FileStorageError"
        assert self.fileStorageError.className == "FileStorageError"
        assert self.fileStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FileStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "fileStorageError"
        assert defaultErr.event == "file storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FileStorageError"
        assert defaultErr.isConform == True

        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FileStorageError(storageName=123)
        with self.assertRaises(TypeError):
            FileStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            FileStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileStorageError.to_dict()
        createdError = FileStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, FileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "fileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileStorageError.to_json()
        createdError = FileStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, FileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "fileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileStorageError.to_bytes()
        createdError = FileStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, FileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "fileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FileStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.fileStorageError.set_target_from_file, self.fileStorageError.set_target_from_instance):
            self.fileStorageError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileStorageError.targetId == 55
            assert self.fileStorageError.targetClassUuid == sourceFile.uuid
            assert self.fileStorageError.targetClassName == "CustomFile"
            assert self.fileStorageError.targetClassId == 12
            assert self.fileStorageError.targetClassCode == 0x120
            assert self.fileStorageError.targetFilePath == sourceFile.filePath
            assert self.fileStorageError.targetFileName == sourceFile.fileName
            assert self.fileStorageError.targetFileSize == sourceFile.fileSize
            assert self.fileStorageError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileStorageError.targetId == 55
            assert self.fileStorageError.targetFileSize == sourceFile.fileSize

        self.fileStorageError.lock()
        assert self.fileStorageError.set_target_from_file(sourceFile) == False
        assert self.fileStorageError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileStorageError.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileStorageError.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileStorageError.targetFilePath == "data/updated.txt"
        assert self.fileStorageError.targetFileName == "updated.txt"
        assert self.fileStorageError.targetFileSize == 88
        assert self.fileStorageError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileStorageError.targetId == 43
        assert self.fileStorageError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileStorageError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileStorageError(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileStorageError(targetFileName=123)
        with self.assertRaises(TypeError):
            FileStorageError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileStorageError, attrName, new=badValue):
                assert self.fileStorageError.check_attributes_conformity() == False
                assert self.fileStorageError.to_dict() == {}
                assert str(self.fileStorageError) == "class not conform"

        with patch.object(ClassStorageError, 'check_attributes_conformity', return_value=False):
            assert self.fileStorageError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileStorageError)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.fileStorageError.to_dict()
        checksum = self.fileStorageError.checksum

        assert self.fileStorageError.update(False) == False
        assert self.fileStorageError.update({"unknownOnly": 123}) == False
        assert self.fileStorageError.from_dict(False) == False
        assert self.fileStorageError.from_dict({"bad": "dict"}) == False

        with patch.object(ClassStorageError, 'from_dict', return_value=False):
            assert self.fileStorageError.from_dict(data) == False

        with patch.object(ClassStorageError, 'to_dict', return_value=False):
            assert self.fileStorageError.to_dict() == {}

        assert self.fileStorageError.checksum == checksum

        self.fileStorageError.lock()
        checksum = self.fileStorageError.checksum
        assert self.fileStorageError.update({"targetFileSize": 999}) == False
        assert self.fileStorageError.from_dict(data) == False
        assert self.fileStorageError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            eventType="fileStorageError_identity",
            event="file storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileStorageError_identity",
            description="instance of file storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all file storage error of the core_identity",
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
                FileStorageError.__init_from_dict__(instance.to_dict()),
                FileStorageError.__init_from_json__(instance.to_json()),
                FileStorageError.__init_from_bytes__(instance.to_bytes())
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

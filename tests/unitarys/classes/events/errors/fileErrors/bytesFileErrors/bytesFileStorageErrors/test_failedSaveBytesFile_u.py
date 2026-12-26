"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedSaveBytesFile import *

class Test_failedSaveBytesFile_u(unittest.TestCase):
    """
        testing class of the FailedSaveBytesFile

            attribute:
                failedSaveBytesFile: class to test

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
        self.failedSaveBytesFile = FailedSaveBytesFile(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileStorageError",
            event="failed save bytes file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSaveBytesFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSaveBytesFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSaveFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSaveBytesFile, FailedSaveBytesFile)
        assert isinstance(self.failedSaveBytesFile, FileStorageError)
        assert isinstance(self.failedSaveBytesFile, ClassStorageError)
        assert isinstance(self.failedSaveBytesFile, ClassStorageEvent)
        assert isinstance(self.failedSaveBytesFile, ClassError)
        assert isinstance(self.failedSaveBytesFile, BytesFileError)
        assert isinstance(self.failedSaveBytesFile, BytesFileEvent)
        assert isinstance(self.failedSaveBytesFile, ClassEvent)
        assert isinstance(self.failedSaveBytesFile, Error)
        assert isinstance(self.failedSaveBytesFile, Event)
        assert isinstance(self.failedSaveBytesFile, MainClass)
        assert isinstance(self.failedSaveBytesFile, Exception)

        assert self.failedSaveBytesFile.id == 1
        assert self.failedSaveBytesFile.storageName == "local_sqlite"
        assert self.failedSaveBytesFile.storageAction == "save"
        assert self.failedSaveBytesFile.targetId == 42
        assert self.failedSaveBytesFile.eventType == "bytesFileStorageError"
        assert self.failedSaveBytesFile.event == "failed save bytes file"
        assert self.failedSaveBytesFile.eventCode == 500
        assert self.failedSaveBytesFile.classType == "FailedSaveBytesFile"
        assert self.failedSaveBytesFile.className == "FailedSaveBytesFile"
        assert self.failedSaveBytesFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSaveBytesFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "save"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesFileStorageError"
        assert defaultErr.event == "failed save bytes file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSaveBytesFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSaveBytesFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesFileError):
            raise defaultErr
        with self.assertRaises(BytesFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedSaveBytesFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSaveBytesFile.to_dict()
        createdError = FailedSaveBytesFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSaveBytesFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "bytesFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSaveBytesFile.to_json()
        createdError = FailedSaveBytesFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSaveBytesFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSaveBytesFile.to_bytes()
        createdError = FailedSaveBytesFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSaveBytesFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedSaveBytesFile.set_target_from_file, self.failedSaveBytesFile.set_target_from_instance):
            self.failedSaveBytesFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesFile.targetId == 55
            assert self.failedSaveBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesFile.targetClassName == "CustomFile"
            assert self.failedSaveBytesFile.targetClassId == 12
            assert self.failedSaveBytesFile.targetClassCode == 0x120
            assert self.failedSaveBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesFile.targetFileName == sourceFile.fileName
            assert self.failedSaveBytesFile.targetFileSize == sourceFile.fileSize
            assert self.failedSaveBytesFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedSaveBytesFile.targetId == 55
            assert self.failedSaveBytesFile.targetFileSize == sourceFile.fileSize

        self.failedSaveBytesFile.lock()
        assert self.failedSaveBytesFile.set_target_from_file(sourceFile) == False
        assert self.failedSaveBytesFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedSaveBytesFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedSaveBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedSaveBytesFile.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedSaveBytesFile.targetFilePath == "data/updated.bin"
        assert self.failedSaveBytesFile.targetFileName == "updated.bin"
        assert self.failedSaveBytesFile.targetFileSize == 88
        assert self.failedSaveBytesFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedSaveBytesFile.targetId == 43
        assert self.failedSaveBytesFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSaveBytesFile(
            storageName="_identity",
            storageAction="save_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="failed save file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedSaveFile_identity",
            description="instance of failed save bytes file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSaveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed save bytes file error_identity",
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
                FailedSaveBytesFile.__init_from_dict__(instance.to_dict()),
                FailedSaveBytesFile.__init_from_json__(instance.to_json()),
                FailedSaveBytesFile.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedSaveBytesFile, FileEvent)
        assert isinstance(self.failedSaveBytesFile, FileError)
        assert isinstance(self.failedSaveBytesFile, FileStorageError)
        assert isinstance(self.failedSaveBytesFile, FailedSaveFile)
        assert isinstance(self.failedSaveBytesFile, BytesFileEvent)
        assert isinstance(self.failedSaveBytesFile, BytesFileError)
        assert isinstance(self.failedSaveBytesFile, BytesFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedSaveBytesFile.set_target_from_file, self.failedSaveBytesFile.set_target_from_instance):
            self.failedSaveBytesFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesFile.targetBytesIsAnalyzed == True
            assert self.failedSaveBytesFile.targetBytesFormat == "png"
            assert self.failedSaveBytesFile.targetBytesIsBinary == True

            checksum = self.failedSaveBytesFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveBytesFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedSaveBytesFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedSaveBytesFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveBytesFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedSaveBytesFile, attrName, newValue)
            assert getattr(self.failedSaveBytesFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveBytesFile, attrName, badValue)

            assert getattr(self.failedSaveBytesFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedSaveBytesFile, attrName)
            assert getattr(self.failedSaveBytesFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveBytesFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveBytesFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveBytesFile.check_attributes_conformity() == False
            assert self.failedSaveBytesFile.to_dict() == {}
            assert str(self.failedSaveBytesFile) == "class not conform"

            setattr(self.failedSaveBytesFile, f"_{attrName}", goodValue)
            assert self.failedSaveBytesFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedSaveBytesFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedSaveBytesFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedSaveBytesFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveBytesFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedSaveBytesFile.to_dict()
        checksum = self.failedSaveBytesFile.checksum

        assert self.failedSaveBytesFile.update("not_a_dict") == False
        assert self.failedSaveBytesFile.update({"unknownKey": 1}) == False
        assert self.failedSaveBytesFile.from_dict("not_a_dict") == False
        assert self.failedSaveBytesFile.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedSaveBytesFile.checksum == checksum

        with mock.patch.object(FailedSaveFile, "to_dict", return_value=False):
            assert self.failedSaveBytesFile.to_dict() == {}
        with mock.patch.object(FailedSaveFile, "from_dict", return_value=False):
            assert self.failedSaveBytesFile.from_dict(data) == False
        with mock.patch.object(FailedSaveFile, "check_attributes_conformity", return_value=False):
            assert self.failedSaveBytesFile.check_attributes_conformity() == False

        self.failedSaveBytesFile.lock()
        assert self.failedSaveBytesFile.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedSaveBytesFile.from_dict(data) == False

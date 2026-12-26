"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedRenameBytesConfigFile import *

class Test_failedRenameBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedRenameBytesConfigFile

            attribute:
                failedRenameBytesConfigFile: class to test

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
        self.failedRenameBytesConfigFile = FailedRenameBytesConfigFile(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="rename",
            destinationPath="data/archive/report.bin",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileManipulationError",
            event="failed rename bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRenameBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRenameBytesConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRenameFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRenameBytesConfigFile, FailedRenameBytesConfigFile)
        assert isinstance(self.failedRenameBytesConfigFile, FileManipulationError)
        assert isinstance(self.failedRenameBytesConfigFile, FileManipulationEvent)
        assert isinstance(self.failedRenameBytesConfigFile, FileOperationError)
        assert isinstance(self.failedRenameBytesConfigFile, FileOperationEvent)
        assert isinstance(self.failedRenameBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedRenameBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedRenameBytesConfigFile, ClassError)
        assert isinstance(self.failedRenameBytesConfigFile, ClassEvent)
        assert isinstance(self.failedRenameBytesConfigFile, Error)
        assert isinstance(self.failedRenameBytesConfigFile, Event)
        assert isinstance(self.failedRenameBytesConfigFile, MainClass)
        assert isinstance(self.failedRenameBytesConfigFile, Exception)

        assert self.failedRenameBytesConfigFile.id == 1
        assert self.failedRenameBytesConfigFile.targetFilePath == "data/report.bin"
        assert self.failedRenameBytesConfigFile.fileAction == "rename"
        assert self.failedRenameBytesConfigFile.destinationPath == "data/archive/report.bin"
        assert self.failedRenameBytesConfigFile.targetId == 42
        assert self.failedRenameBytesConfigFile.eventType == "bytesConfigFileManipulationError"
        assert self.failedRenameBytesConfigFile.event == "failed rename bytes config file"
        assert self.failedRenameBytesConfigFile.eventCode == 500
        assert self.failedRenameBytesConfigFile.classType == "FailedRenameBytesConfigFile"
        assert self.failedRenameBytesConfigFile.className == "FailedRenameBytesConfigFile"
        assert self.failedRenameBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRenameBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "rename"
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileManipulationError"
        assert defaultErr.event == "failed rename bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRenameBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRenameBytesConfigFile):
            raise defaultErr
        with self.assertRaises(FileManipulationError):
            raise defaultErr
        with self.assertRaises(FileManipulationEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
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
            FailedRenameBytesConfigFile(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(fileAction=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(destinationPath=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRenameBytesConfigFile.to_dict()
        createdError = FailedRenameBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRenameBytesConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.fileAction == "rename"
        assert createdError.destinationPath == "data/archive/report.bin"
        assert createdError.eventType == "bytesConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRenameBytesConfigFile.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRenameBytesConfigFile.to_json()
        createdError = FailedRenameBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRenameBytesConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRenameBytesConfigFile.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRenameBytesConfigFile.to_bytes()
        createdError = FailedRenameBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRenameBytesConfigFile)
        assert isinstance(createdError, FileManipulationError)
        assert isinstance(createdError, FileManipulationEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRenameBytesConfigFile.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedRenameBytesConfigFile.set_target_from_file, self.failedRenameBytesConfigFile.set_target_from_instance):
            self.failedRenameBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRenameBytesConfigFile.targetId == 55
            assert self.failedRenameBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedRenameBytesConfigFile.targetClassId == 12
            assert self.failedRenameBytesConfigFile.targetClassCode == 0x120
            assert self.failedRenameBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedRenameBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedRenameBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedRenameBytesConfigFile.lock()
        assert self.failedRenameBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedRenameBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRenameBytesConfigFile.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRenameBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRenameBytesConfigFile.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedRenameBytesConfigFile.targetFileSize == 88
        assert self.failedRenameBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedRenameBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedRenameBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRenameBytesConfigFile.targetId == 43
        assert self.failedRenameBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRenameBytesConfigFile(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationError_identity",
            event="failed rename file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRenameFile_identity",
            description="instance of failed rename bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRenameFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed rename bytes config file error_identity",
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
                FailedRenameBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedRenameBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedRenameBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRenameBytesConfigFile, FileEvent)
        assert isinstance(self.failedRenameBytesConfigFile, FileError)
        assert isinstance(self.failedRenameBytesConfigFile, FileOperationEvent)
        assert isinstance(self.failedRenameBytesConfigFile, FileOperationError)
        assert isinstance(self.failedRenameBytesConfigFile, FileManipulationEvent)
        assert isinstance(self.failedRenameBytesConfigFile, FileManipulationError)
        assert isinstance(self.failedRenameBytesConfigFile, FailedRenameFile)
        assert isinstance(self.failedRenameBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedRenameBytesConfigFile, BytesFileError)
        assert isinstance(self.failedRenameBytesConfigFile, BytesFileOperationError)
        assert isinstance(self.failedRenameBytesConfigFile, BytesFileManipulationError)
        assert isinstance(self.failedRenameBytesConfigFile, FailedRenameBytesFile)
        assert isinstance(self.failedRenameBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedRenameBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedRenameBytesConfigFile, ConfigFileOperationError)
        assert isinstance(self.failedRenameBytesConfigFile, ConfigFileManipulationError)
        assert isinstance(self.failedRenameBytesConfigFile, FailedRenameConfigFile)
        assert isinstance(self.failedRenameBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedRenameBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedRenameBytesConfigFile, BytesConfigFileOperationError)
        assert isinstance(self.failedRenameBytesConfigFile, BytesConfigFileManipulationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedRenameBytesConfigFile.set_target_from_file, self.failedRenameBytesConfigFile.set_target_from_instance):
            self.failedRenameBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedRenameBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedRenameBytesConfigFile.targetBytesFormat == "png"
            assert self.failedRenameBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedRenameBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedRenameBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedRenameBytesConfigFile, attrName, newValue)
            assert getattr(self.failedRenameBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameBytesConfigFile, attrName, badValue)

            assert getattr(self.failedRenameBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRenameBytesConfigFile, attrName)
            assert getattr(self.failedRenameBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameBytesConfigFile.check_attributes_conformity() == False
            assert self.failedRenameBytesConfigFile.to_dict() == {}
            assert str(self.failedRenameBytesConfigFile) == "class not conform"

            setattr(self.failedRenameBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedRenameBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedRenameBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedRenameBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedRenameBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameBytesConfigFile
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.failedRenameBytesConfigFile.set_target_from_file, self.failedRenameBytesConfigFile.set_target_from_instance):
            self.failedRenameBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedRenameBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedRenameBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedRenameBytesConfigFile.targetConfigIsValid == True
            assert self.failedRenameBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedRenameBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedRenameBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedRenameBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedRenameBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedRenameBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedRenameBytesConfigFile, attrName, newValue)
            assert getattr(self.failedRenameBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRenameBytesConfigFile, attrName, badValue)

            assert getattr(self.failedRenameBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRenameBytesConfigFile, attrName)
            assert getattr(self.failedRenameBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedRenameBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedRenameBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedRenameBytesConfigFile.check_attributes_conformity() == False
            assert self.failedRenameBytesConfigFile.to_dict() == {}
            assert str(self.failedRenameBytesConfigFile) == "class not conform"

            setattr(self.failedRenameBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedRenameBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedRenameBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedRenameBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedRenameBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRenameBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedRenameBytesConfigFile.to_dict()
        checksum = self.failedRenameBytesConfigFile.checksum

        assert self.failedRenameBytesConfigFile.update("not_a_dict") == False
        assert self.failedRenameBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedRenameBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedRenameBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedRenameBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedRenameBytesFile, "to_dict", return_value=False):
            assert self.failedRenameBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedRenameBytesFile, "from_dict", return_value=False):
            assert self.failedRenameBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedRenameBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedRenameBytesConfigFile.check_attributes_conformity() == False

        self.failedRenameBytesConfigFile.lock()
        assert self.failedRenameBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedRenameBytesConfigFile.from_dict(data) == False
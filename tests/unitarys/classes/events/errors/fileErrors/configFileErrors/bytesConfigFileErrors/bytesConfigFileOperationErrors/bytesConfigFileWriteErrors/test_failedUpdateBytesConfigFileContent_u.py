"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedUpdateBytesConfigFileContent import *

class Test_failedUpdateBytesConfigFileContent_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileContent

            attribute:
                failedUpdateBytesConfigFileContent: class to test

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
        self.failedUpdateBytesConfigFileContent = FailedUpdateBytesConfigFileContent(
            id=1,
            modifiedKeys=["name", "level"],
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="update",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileWriteError",
            event="failed update bytes config file content",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFileContent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFileContent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesConfigFileContent, FailedUpdateBytesConfigFileContent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileWriteError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileOperationError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, Error)
        assert isinstance(self.failedUpdateBytesConfigFileContent, Event)
        assert isinstance(self.failedUpdateBytesConfigFileContent, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFileContent, Exception)

        assert self.failedUpdateBytesConfigFileContent.id == 1
        assert self.failedUpdateBytesConfigFileContent.targetFilePath == "data/report.bin"
        assert self.failedUpdateBytesConfigFileContent.fileAction == "update"
        assert self.failedUpdateBytesConfigFileContent.targetId == 42
        assert self.failedUpdateBytesConfigFileContent.eventType == "bytesConfigFileWriteError"
        assert self.failedUpdateBytesConfigFileContent.event == "failed update bytes config file content"
        assert self.failedUpdateBytesConfigFileContent.eventCode == 500
        assert self.failedUpdateBytesConfigFileContent.classType == "FailedUpdateBytesConfigFileContent"
        assert self.failedUpdateBytesConfigFileContent.className == "FailedUpdateBytesConfigFileContent"
        assert self.failedUpdateBytesConfigFileContent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFileContent(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "update"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileWriteError"
        assert defaultErr.event == "failed update bytes config file content"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFileContent"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFileContent):
            raise defaultErr
        with self.assertRaises(BytesConfigFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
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
            FailedUpdateBytesConfigFileContent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(fileAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFileContent.to_dict()
        createdError = FailedUpdateBytesConfigFileContent.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFileContent)
        assert isinstance(createdError, BytesConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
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
        assert createdError.fileAction == "update"
        assert createdError.eventType == "bytesConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileContent.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFileContent.to_json()
        createdError = FailedUpdateBytesConfigFileContent.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFileContent)
        assert isinstance(createdError, BytesConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileContent.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFileContent.to_bytes()
        createdError = FailedUpdateBytesConfigFileContent.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFileContent)
        assert isinstance(createdError, BytesConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileContent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesConfigFileContent.set_target_from_file, self.failedUpdateBytesConfigFileContent.set_target_from_instance):
            self.failedUpdateBytesConfigFileContent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileContent.targetId == 55
            assert self.failedUpdateBytesConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileContent.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFileContent.targetClassId == 12
            assert self.failedUpdateBytesConfigFileContent.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFileContent.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileContent.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFileContent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.failedUpdateBytesConfigFileContent.lock()
        assert self.failedUpdateBytesConfigFileContent.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFileContent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFileContent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFileContent.update({
            "targetFileSize": 88,
            "modifiedKeys": ["name", "level"],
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
        assert self.failedUpdateBytesConfigFileContent.targetFileSize == 88
        assert self.failedUpdateBytesConfigFileContent.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFileContent.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFileContent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFileContent.targetId == 43
        assert self.failedUpdateBytesConfigFileContent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFileContent(
            modifiedKeys=["_identity"],
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of failed update bytes config file content error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file content error_identity",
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
                FailedUpdateBytesConfigFileContent.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFileContent.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFileContent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileOperationEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileOperationError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileWriteEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FileWriteError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesFileOperationError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesFileWriteError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, ConfigFileOperationError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, ConfigFileWriteError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, FailedUpdateConfigFileContent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileOperationError)
        assert isinstance(self.failedUpdateBytesConfigFileContent, BytesConfigFileWriteError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileContent.set_target_from_file, self.failedUpdateBytesConfigFileContent.set_target_from_instance):
            self.failedUpdateBytesConfigFileContent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileContent.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFileContent.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFileContent.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFileContent.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileContent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileContent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileContent, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileContent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileContent, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileContent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileContent, attrName)
            assert getattr(self.failedUpdateBytesConfigFileContent, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileContent, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileContent, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileContent.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileContent.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileContent) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileContent, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileContent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileContent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFileContent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileContent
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

        for setTarget in (self.failedUpdateBytesConfigFileContent.set_target_from_file, self.failedUpdateBytesConfigFileContent.set_target_from_instance):
            self.failedUpdateBytesConfigFileContent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileContent.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileContent.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileContent.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFileContent.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFileContent.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFileContent.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileContent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileContent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileContent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileContent, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileContent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileContent, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileContent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileContent, attrName)
            assert getattr(self.failedUpdateBytesConfigFileContent, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileContent, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileContent, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileContent.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileContent.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileContent) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileContent, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileContent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileContent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFileContent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFileContent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileContent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateBytesConfigFileContent.to_dict()
        checksum = self.failedUpdateBytesConfigFileContent.checksum

        assert self.failedUpdateBytesConfigFileContent.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileContent.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileContent.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileContent.checksum == checksum

        with mock.patch.object(FailedUpdateConfigFileContent, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileContent.to_dict() == {}
        with mock.patch.object(FailedUpdateConfigFileContent, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileContent.from_dict(data) == False
        with mock.patch.object(FailedUpdateConfigFileContent, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFileContent.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFileContent.lock()
        assert self.failedUpdateBytesConfigFileContent.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileContent.from_dict(data) == False


    """modifiedKeys tests"""
    def test_modifiedKeys(self):
        assert FailedUpdateBytesConfigFileContent().modifiedKeys == []
        assert self.failedUpdateBytesConfigFileContent.modifiedKeys == ["name", "level"]

        self.failedUpdateBytesConfigFileContent.modifiedKeys = ["level"]
        assert self.failedUpdateBytesConfigFileContent.modifiedKeys == ["level"]
        assert self.failedUpdateBytesConfigFileContent.update({"modifiedKeys": ["name"]}) == True
        assert self.failedUpdateBytesConfigFileContent.to_dict()["modifiedKeys"] == ["name"]
        assert "modifiedKeys: ['name']" in str(self.failedUpdateBytesConfigFileContent)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                FailedUpdateBytesConfigFileContent(modifiedKeys=badValue)
            with self.assertRaises(TypeError):
                self.failedUpdateBytesConfigFileContent.modifiedKeys = badValue

        assert self.failedUpdateBytesConfigFileContent.modifiedKeys == ["name"]
        self.failedUpdateBytesConfigFileContent._modifiedKeys = [1]
        assert self.failedUpdateBytesConfigFileContent.check_modifiedKeys_conformity() == False
        assert self.failedUpdateBytesConfigFileContent.check_attributes_conformity() == False
        assert self.failedUpdateBytesConfigFileContent.to_dict() == {}
        assert str(self.failedUpdateBytesConfigFileContent) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.failedUpdateBytesConfigFileContent.to_dict()

        assert self.failedUpdateBytesConfigFileContent.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileContent.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileContent.from_dict("not_a_dict") == False

        self.failedUpdateBytesConfigFileContent.lock()
        assert self.failedUpdateBytesConfigFileContent.update({"modifiedKeys": []}) == False
        assert self.failedUpdateBytesConfigFileContent.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.failedUpdateBytesConfigFileContent.modifiedKeys = []
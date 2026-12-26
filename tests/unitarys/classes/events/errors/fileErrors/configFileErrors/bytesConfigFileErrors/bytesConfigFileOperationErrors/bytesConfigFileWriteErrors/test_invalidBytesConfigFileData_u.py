"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.invalidBytesConfigFileData import *

class Test_invalidBytesConfigFileData_u(unittest.TestCase):
    """
        testing class of the InvalidBytesConfigFileData

            attribute:
                invalidBytesConfigFileData: class to test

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
        self.invalidBytesConfigFileData = InvalidBytesConfigFileData(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="write",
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
            event="invalid bytes config file data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidBytesConfigFileData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidBytesConfigFileData",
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
        assert isinstance(self.invalidBytesConfigFileData, InvalidBytesConfigFileData)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileWriteError)
        assert isinstance(self.invalidBytesConfigFileData, FileWriteEvent)
        assert isinstance(self.invalidBytesConfigFileData, FileOperationError)
        assert isinstance(self.invalidBytesConfigFileData, FileOperationEvent)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileError)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileEvent)
        assert isinstance(self.invalidBytesConfigFileData, ClassError)
        assert isinstance(self.invalidBytesConfigFileData, ClassEvent)
        assert isinstance(self.invalidBytesConfigFileData, Error)
        assert isinstance(self.invalidBytesConfigFileData, Event)
        assert isinstance(self.invalidBytesConfigFileData, MainClass)
        assert isinstance(self.invalidBytesConfigFileData, Exception)

        assert self.invalidBytesConfigFileData.id == 1
        assert self.invalidBytesConfigFileData.targetFilePath == "data/report.bin"
        assert self.invalidBytesConfigFileData.fileAction == "write"
        assert self.invalidBytesConfigFileData.targetId == 42
        assert self.invalidBytesConfigFileData.eventType == "bytesConfigFileWriteError"
        assert self.invalidBytesConfigFileData.event == "invalid bytes config file data"
        assert self.invalidBytesConfigFileData.eventCode == 422
        assert self.invalidBytesConfigFileData.classType == "InvalidBytesConfigFileData"
        assert self.invalidBytesConfigFileData.className == "InvalidBytesConfigFileData"
        assert self.invalidBytesConfigFileData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidBytesConfigFileData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileWriteError"
        assert defaultErr.event == "invalid bytes config file data"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidBytesConfigFileData"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidBytesConfigFileData):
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
            InvalidBytesConfigFileData(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidBytesConfigFileData.to_dict()
        createdError = InvalidBytesConfigFileData.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidBytesConfigFileData)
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
        assert createdError.fileAction == "write"
        assert createdError.eventType == "bytesConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidBytesConfigFileData.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidBytesConfigFileData.to_json()
        createdError = InvalidBytesConfigFileData.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidBytesConfigFileData)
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
            InvalidBytesConfigFileData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidBytesConfigFileData.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidBytesConfigFileData.to_bytes()
        createdError = InvalidBytesConfigFileData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidBytesConfigFileData)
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
            InvalidBytesConfigFileData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidBytesConfigFileData.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.invalidBytesConfigFileData.set_target_from_file, self.invalidBytesConfigFileData.set_target_from_instance):
            self.invalidBytesConfigFileData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesConfigFileData.targetId == 55
            assert self.invalidBytesConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesConfigFileData.targetClassName == "CustomFile"
            assert self.invalidBytesConfigFileData.targetClassId == 12
            assert self.invalidBytesConfigFileData.targetClassCode == 0x120
            assert self.invalidBytesConfigFileData.targetFileSize == sourceFile.fileSize
            assert self.invalidBytesConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidBytesConfigFileData.targetFileName == sourceFile.fileName
            assert self.invalidBytesConfigFileData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidBytesConfigFileData.lock()
        assert self.invalidBytesConfigFileData.set_target_from_file(sourceFile) == False
        assert self.invalidBytesConfigFileData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidBytesConfigFileData.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidBytesConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidBytesConfigFileData.update({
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
        assert self.invalidBytesConfigFileData.targetFileSize == 88
        assert self.invalidBytesConfigFileData.targetFilePath == "data/updated.bin"
        assert self.invalidBytesConfigFileData.targetFileName == "updated.bin"
        assert self.invalidBytesConfigFileData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidBytesConfigFileData.targetId == 43
        assert self.invalidBytesConfigFileData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidBytesConfigFileData(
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
            description="instance of invalid bytes config file data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid bytes config file data error_identity",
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
                InvalidBytesConfigFileData.__init_from_dict__(instance.to_dict()),
                InvalidBytesConfigFileData.__init_from_json__(instance.to_json()),
                InvalidBytesConfigFileData.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidBytesConfigFileData, FileEvent)
        assert isinstance(self.invalidBytesConfigFileData, FileError)
        assert isinstance(self.invalidBytesConfigFileData, FileOperationEvent)
        assert isinstance(self.invalidBytesConfigFileData, FileOperationError)
        assert isinstance(self.invalidBytesConfigFileData, FileWriteEvent)
        assert isinstance(self.invalidBytesConfigFileData, FileWriteError)
        assert isinstance(self.invalidBytesConfigFileData, BytesFileEvent)
        assert isinstance(self.invalidBytesConfigFileData, BytesFileError)
        assert isinstance(self.invalidBytesConfigFileData, BytesFileOperationError)
        assert isinstance(self.invalidBytesConfigFileData, BytesFileWriteError)
        assert isinstance(self.invalidBytesConfigFileData, InvalidBytesFileData)
        assert isinstance(self.invalidBytesConfigFileData, ConfigFileEvent)
        assert isinstance(self.invalidBytesConfigFileData, ConfigFileError)
        assert isinstance(self.invalidBytesConfigFileData, ConfigFileOperationError)
        assert isinstance(self.invalidBytesConfigFileData, ConfigFileWriteError)
        assert isinstance(self.invalidBytesConfigFileData, InvalidConfigFileData)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileEvent)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileError)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileOperationError)
        assert isinstance(self.invalidBytesConfigFileData, BytesConfigFileWriteError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.invalidBytesConfigFileData.set_target_from_file, self.invalidBytesConfigFileData.set_target_from_instance):
            self.invalidBytesConfigFileData.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidBytesConfigFileData.targetBytesIsAnalyzed == True
            assert self.invalidBytesConfigFileData.targetBytesFormat == "png"
            assert self.invalidBytesConfigFileData.targetBytesIsBinary == True

            checksum = self.invalidBytesConfigFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesConfigFileData.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = InvalidBytesConfigFileData()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesConfigFileData, attrName, newValue)
            assert getattr(self.invalidBytesConfigFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesConfigFileData, attrName, badValue)

            assert getattr(self.invalidBytesConfigFileData, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesConfigFileData, attrName)
            assert getattr(self.invalidBytesConfigFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesConfigFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesConfigFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesConfigFileData.check_attributes_conformity() == False
            assert self.invalidBytesConfigFileData.to_dict() == {}
            assert str(self.invalidBytesConfigFileData) == "class not conform"

            setattr(self.invalidBytesConfigFileData, f"_{attrName}", goodValue)
            assert self.invalidBytesConfigFileData.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.invalidBytesConfigFileData.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.invalidBytesConfigFileData.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = InvalidBytesConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesConfigFileData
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

        for setTarget in (self.invalidBytesConfigFileData.set_target_from_file, self.invalidBytesConfigFileData.set_target_from_instance):
            self.invalidBytesConfigFileData.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.invalidBytesConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidBytesConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidBytesConfigFileData.targetConfigIsValid == True
            assert self.invalidBytesConfigFileData.targetConfigFormat == "bytes"
            assert self.invalidBytesConfigFileData.targetConfigIsComplete == True

            checksum = self.invalidBytesConfigFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidBytesConfigFileData.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = InvalidBytesConfigFileData()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            InvalidBytesConfigFileData(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.invalidBytesConfigFileData, attrName, newValue)
            assert getattr(self.invalidBytesConfigFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidBytesConfigFileData, attrName, badValue)

            assert getattr(self.invalidBytesConfigFileData, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidBytesConfigFileData, attrName)
            assert getattr(self.invalidBytesConfigFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidBytesConfigFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidBytesConfigFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidBytesConfigFileData.check_attributes_conformity() == False
            assert self.invalidBytesConfigFileData.to_dict() == {}
            assert str(self.invalidBytesConfigFileData) == "class not conform"

            setattr(self.invalidBytesConfigFileData, f"_{attrName}", goodValue)
            assert self.invalidBytesConfigFileData.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.invalidBytesConfigFileData.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.invalidBytesConfigFileData.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = InvalidBytesConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidBytesConfigFileData
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.invalidBytesConfigFileData.to_dict()
        checksum = self.invalidBytesConfigFileData.checksum

        assert self.invalidBytesConfigFileData.update("not_a_dict") == False
        assert self.invalidBytesConfigFileData.update({"unknownKey": 1}) == False
        assert self.invalidBytesConfigFileData.from_dict("not_a_dict") == False
        assert self.invalidBytesConfigFileData.from_dict({"targetConfigIsValid": False}) == False
        assert self.invalidBytesConfigFileData.checksum == checksum

        with mock.patch.object(InvalidBytesFileData, "to_dict", return_value=False):
            assert self.invalidBytesConfigFileData.to_dict() == {}
        with mock.patch.object(InvalidBytesFileData, "from_dict", return_value=False):
            assert self.invalidBytesConfigFileData.from_dict(data) == False
        with mock.patch.object(InvalidBytesFileData, "check_attributes_conformity", return_value=False):
            assert self.invalidBytesConfigFileData.check_attributes_conformity() == False

        self.invalidBytesConfigFileData.lock()
        assert self.invalidBytesConfigFileData.update({"targetConfigIsValid": False}) == False
        assert self.invalidBytesConfigFileData.from_dict(data) == False
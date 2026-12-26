"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.bytesConfigFileManipulationError import *

class Test_bytesConfigFileManipulationError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileManipulationError

            attribute:
                bytesConfigFileManipulationError: class to test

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
        self.bytesConfigFileManipulationError = BytesConfigFileManipulationError(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="move",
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
            event="bytes config file manipulation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileManipulationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileManipulationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileManipulationError, BytesConfigFileManipulationError)
        assert isinstance(self.bytesConfigFileManipulationError, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileManipulationError, FileOperationError)
        assert isinstance(self.bytesConfigFileManipulationError, FileOperationEvent)
        assert isinstance(self.bytesConfigFileManipulationError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileManipulationError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileManipulationError, ClassError)
        assert isinstance(self.bytesConfigFileManipulationError, ClassEvent)
        assert isinstance(self.bytesConfigFileManipulationError, Error)
        assert isinstance(self.bytesConfigFileManipulationError, Event)
        assert isinstance(self.bytesConfigFileManipulationError, MainClass)
        assert isinstance(self.bytesConfigFileManipulationError, Exception)

        assert self.bytesConfigFileManipulationError.id == 1
        assert self.bytesConfigFileManipulationError.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileManipulationError.fileAction == "move"
        assert self.bytesConfigFileManipulationError.destinationPath == "data/archive/report.bin"
        assert self.bytesConfigFileManipulationError.targetId == 42
        assert self.bytesConfigFileManipulationError.eventType == "bytesConfigFileManipulationError"
        assert self.bytesConfigFileManipulationError.event == "bytes config file manipulation error"
        assert self.bytesConfigFileManipulationError.eventCode == 500
        assert self.bytesConfigFileManipulationError.classType == "BytesConfigFileManipulationError"
        assert self.bytesConfigFileManipulationError.className == "BytesConfigFileManipulationError"
        assert self.bytesConfigFileManipulationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileManipulationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.destinationPath == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileManipulationError"
        assert defaultErr.event == "bytes config file manipulation error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileManipulationError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileManipulationError):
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
            BytesConfigFileManipulationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileManipulationError.to_dict()
        createdError = BytesConfigFileManipulationError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileManipulationError)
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
        assert createdError.fileAction == "move"
        assert createdError.destinationPath == "data/archive/report.bin"
        assert createdError.eventType == "bytesConfigFileManipulationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileManipulationError.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileManipulationError.to_json()
        createdError = BytesConfigFileManipulationError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileManipulationError)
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
            BytesConfigFileManipulationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileManipulationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileManipulationError.to_bytes()
        createdError = BytesConfigFileManipulationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileManipulationError)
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
            BytesConfigFileManipulationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileManipulationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileManipulationError.set_target_from_file, self.bytesConfigFileManipulationError.set_target_from_instance):
            self.bytesConfigFileManipulationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileManipulationError.targetId == 55
            assert self.bytesConfigFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileManipulationError.targetClassName == "CustomFile"
            assert self.bytesConfigFileManipulationError.targetClassId == 12
            assert self.bytesConfigFileManipulationError.targetClassCode == 0x120
            assert self.bytesConfigFileManipulationError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileManipulationError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileManipulationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileManipulationError.lock()
        assert self.bytesConfigFileManipulationError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileManipulationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileManipulationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileManipulationError.update({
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
        assert self.bytesConfigFileManipulationError.targetFileSize == 88
        assert self.bytesConfigFileManipulationError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileManipulationError.targetFileName == "updated.bin"
        assert self.bytesConfigFileManipulationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileManipulationError.targetId == 43
        assert self.bytesConfigFileManipulationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileManipulationError(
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
            event="bytes config file manipulation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileManipulationError_identity",
            description="instance of bytes config file manipulation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file manipulation error_identity",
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
                BytesConfigFileManipulationError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileManipulationError.__init_from_json__(instance.to_json()),
                BytesConfigFileManipulationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileManipulationError, FileEvent)
        assert isinstance(self.bytesConfigFileManipulationError, FileError)
        assert isinstance(self.bytesConfigFileManipulationError, FileOperationEvent)
        assert isinstance(self.bytesConfigFileManipulationError, FileOperationError)
        assert isinstance(self.bytesConfigFileManipulationError, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileManipulationError, FileManipulationError)
        assert isinstance(self.bytesConfigFileManipulationError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileManipulationError, BytesFileError)
        assert isinstance(self.bytesConfigFileManipulationError, BytesFileOperationError)
        assert isinstance(self.bytesConfigFileManipulationError, BytesFileManipulationError)
        assert isinstance(self.bytesConfigFileManipulationError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileManipulationError, ConfigFileError)
        assert isinstance(self.bytesConfigFileManipulationError, ConfigFileOperationError)
        assert isinstance(self.bytesConfigFileManipulationError, ConfigFileManipulationError)
        assert isinstance(self.bytesConfigFileManipulationError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileManipulationError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileManipulationError, BytesConfigFileOperationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileManipulationError.set_target_from_file, self.bytesConfigFileManipulationError.set_target_from_instance):
            self.bytesConfigFileManipulationError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileManipulationError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileManipulationError.targetBytesFormat == "png"
            assert self.bytesConfigFileManipulationError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileManipulationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileManipulationError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileManipulationError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileManipulationError, attrName, newValue)
            assert getattr(self.bytesConfigFileManipulationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileManipulationError, attrName, badValue)

            assert getattr(self.bytesConfigFileManipulationError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileManipulationError, attrName)
            assert getattr(self.bytesConfigFileManipulationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileManipulationError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileManipulationError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileManipulationError.check_attributes_conformity() == False
            assert self.bytesConfigFileManipulationError.to_dict() == {}
            assert str(self.bytesConfigFileManipulationError) == "class not conform"

            setattr(self.bytesConfigFileManipulationError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileManipulationError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileManipulationError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileManipulationError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileManipulationError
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

        for setTarget in (self.bytesConfigFileManipulationError.set_target_from_file, self.bytesConfigFileManipulationError.set_target_from_instance):
            self.bytesConfigFileManipulationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileManipulationError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileManipulationError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileManipulationError.targetConfigIsValid == True
            assert self.bytesConfigFileManipulationError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileManipulationError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileManipulationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileManipulationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileManipulationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileManipulationError, attrName, newValue)
            assert getattr(self.bytesConfigFileManipulationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileManipulationError, attrName, badValue)

            assert getattr(self.bytesConfigFileManipulationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileManipulationError, attrName)
            assert getattr(self.bytesConfigFileManipulationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileManipulationError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileManipulationError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileManipulationError.check_attributes_conformity() == False
            assert self.bytesConfigFileManipulationError.to_dict() == {}
            assert str(self.bytesConfigFileManipulationError) == "class not conform"

            setattr(self.bytesConfigFileManipulationError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileManipulationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileManipulationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileManipulationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileManipulationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileManipulationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileManipulationError.to_dict()
        checksum = self.bytesConfigFileManipulationError.checksum

        assert self.bytesConfigFileManipulationError.update("not_a_dict") == False
        assert self.bytesConfigFileManipulationError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileManipulationError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileManipulationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileManipulationError.checksum == checksum

        with mock.patch.object(BytesFileManipulationError, "to_dict", return_value=False):
            assert self.bytesConfigFileManipulationError.to_dict() == {}
        with mock.patch.object(BytesFileManipulationError, "from_dict", return_value=False):
            assert self.bytesConfigFileManipulationError.from_dict(data) == False
        with mock.patch.object(BytesFileManipulationError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileManipulationError.check_attributes_conformity() == False

        self.bytesConfigFileManipulationError.lock()
        assert self.bytesConfigFileManipulationError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileManipulationError.from_dict(data) == False
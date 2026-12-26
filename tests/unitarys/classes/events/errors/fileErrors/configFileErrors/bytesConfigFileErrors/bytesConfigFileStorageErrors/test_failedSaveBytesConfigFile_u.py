"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedSaveBytesConfigFile import *

class Test_failedSaveBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedSaveBytesConfigFile

            attribute:
                failedSaveBytesConfigFile: class to test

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
        self.failedSaveBytesConfigFile = FailedSaveBytesConfigFile(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileStorageError",
            event="failed save bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSaveBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSaveBytesConfigFile",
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
        assert isinstance(self.failedSaveBytesConfigFile, FailedSaveBytesConfigFile)
        assert isinstance(self.failedSaveBytesConfigFile, FileStorageError)
        assert isinstance(self.failedSaveBytesConfigFile, ClassStorageError)
        assert isinstance(self.failedSaveBytesConfigFile, ClassStorageEvent)
        assert isinstance(self.failedSaveBytesConfigFile, ClassError)
        assert isinstance(self.failedSaveBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedSaveBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedSaveBytesConfigFile, ClassEvent)
        assert isinstance(self.failedSaveBytesConfigFile, Error)
        assert isinstance(self.failedSaveBytesConfigFile, Event)
        assert isinstance(self.failedSaveBytesConfigFile, MainClass)
        assert isinstance(self.failedSaveBytesConfigFile, Exception)

        assert self.failedSaveBytesConfigFile.id == 1
        assert self.failedSaveBytesConfigFile.storageName == "local_sqlite"
        assert self.failedSaveBytesConfigFile.storageAction == "save"
        assert self.failedSaveBytesConfigFile.targetId == 42
        assert self.failedSaveBytesConfigFile.eventType == "bytesConfigFileStorageError"
        assert self.failedSaveBytesConfigFile.event == "failed save bytes config file"
        assert self.failedSaveBytesConfigFile.eventCode == 500
        assert self.failedSaveBytesConfigFile.classType == "FailedSaveBytesConfigFile"
        assert self.failedSaveBytesConfigFile.className == "FailedSaveBytesConfigFile"
        assert self.failedSaveBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSaveBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "save"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStorageError"
        assert defaultErr.event == "failed save bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSaveBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSaveBytesConfigFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileError):
            raise defaultErr
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSaveBytesConfigFile.to_dict()
        createdError = FailedSaveBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSaveBytesConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesConfigFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSaveBytesConfigFile.to_json()
        createdError = FailedSaveBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSaveBytesConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesConfigFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSaveBytesConfigFile.to_bytes()
        createdError = FailedSaveBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSaveBytesConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveBytesConfigFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedSaveBytesConfigFile.set_target_from_file, self.failedSaveBytesConfigFile.set_target_from_instance):
            self.failedSaveBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesConfigFile.targetId == 55
            assert self.failedSaveBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedSaveBytesConfigFile.targetClassId == 12
            assert self.failedSaveBytesConfigFile.targetClassCode == 0x120
            assert self.failedSaveBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedSaveBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedSaveBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedSaveBytesConfigFile.targetId == 55
            assert self.failedSaveBytesConfigFile.targetFileSize == sourceFile.fileSize

        self.failedSaveBytesConfigFile.lock()
        assert self.failedSaveBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedSaveBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedSaveBytesConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedSaveBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedSaveBytesConfigFile.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedSaveBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedSaveBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedSaveBytesConfigFile.targetFileSize == 88
        assert self.failedSaveBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedSaveBytesConfigFile.targetId == 43
        assert self.failedSaveBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSaveBytesConfigFile(
            storageName="_identity",
            storageAction="save_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            description="instance of failed save bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSaveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed save bytes config file error_identity",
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
                FailedSaveBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedSaveBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedSaveBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedSaveBytesConfigFile, FileEvent)
        assert isinstance(self.failedSaveBytesConfigFile, FileError)
        assert isinstance(self.failedSaveBytesConfigFile, FileStorageError)
        assert isinstance(self.failedSaveBytesConfigFile, FailedSaveFile)
        assert isinstance(self.failedSaveBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedSaveBytesConfigFile, BytesFileError)
        assert isinstance(self.failedSaveBytesConfigFile, BytesFileStorageError)
        assert isinstance(self.failedSaveBytesConfigFile, FailedSaveBytesFile)
        assert isinstance(self.failedSaveBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedSaveBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedSaveBytesConfigFile, ConfigFileStorageError)
        assert isinstance(self.failedSaveBytesConfigFile, FailedSaveConfigFile)
        assert isinstance(self.failedSaveBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedSaveBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedSaveBytesConfigFile, BytesConfigFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedSaveBytesConfigFile.set_target_from_file, self.failedSaveBytesConfigFile.set_target_from_instance):
            self.failedSaveBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedSaveBytesConfigFile.targetBytesFormat == "png"
            assert self.failedSaveBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedSaveBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedSaveBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedSaveBytesConfigFile, attrName, newValue)
            assert getattr(self.failedSaveBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveBytesConfigFile, attrName, badValue)

            assert getattr(self.failedSaveBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedSaveBytesConfigFile, attrName)
            assert getattr(self.failedSaveBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveBytesConfigFile.check_attributes_conformity() == False
            assert self.failedSaveBytesConfigFile.to_dict() == {}
            assert str(self.failedSaveBytesConfigFile) == "class not conform"

            setattr(self.failedSaveBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedSaveBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedSaveBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedSaveBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedSaveBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveBytesConfigFile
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

        for setTarget in (self.failedSaveBytesConfigFile.set_target_from_file, self.failedSaveBytesConfigFile.set_target_from_instance):
            self.failedSaveBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedSaveBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveBytesConfigFile.targetConfigIsValid == True
            assert self.failedSaveBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedSaveBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedSaveBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedSaveBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedSaveBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedSaveBytesConfigFile, attrName, newValue)
            assert getattr(self.failedSaveBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveBytesConfigFile, attrName, badValue)

            assert getattr(self.failedSaveBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedSaveBytesConfigFile, attrName)
            assert getattr(self.failedSaveBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveBytesConfigFile.check_attributes_conformity() == False
            assert self.failedSaveBytesConfigFile.to_dict() == {}
            assert str(self.failedSaveBytesConfigFile) == "class not conform"

            setattr(self.failedSaveBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedSaveBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedSaveBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedSaveBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedSaveBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedSaveBytesConfigFile.to_dict()
        checksum = self.failedSaveBytesConfigFile.checksum

        assert self.failedSaveBytesConfigFile.update("not_a_dict") == False
        assert self.failedSaveBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedSaveBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedSaveBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedSaveBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedSaveBytesFile, "to_dict", return_value=False):
            assert self.failedSaveBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedSaveBytesFile, "from_dict", return_value=False):
            assert self.failedSaveBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedSaveBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedSaveBytesConfigFile.check_attributes_conformity() == False

        self.failedSaveBytesConfigFile.lock()
        assert self.failedSaveBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedSaveBytesConfigFile.from_dict(data) == False
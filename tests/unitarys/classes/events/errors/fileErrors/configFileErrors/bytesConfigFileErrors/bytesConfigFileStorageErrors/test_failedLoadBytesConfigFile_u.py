"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.failedLoadBytesConfigFile import *

class Test_failedLoadBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedLoadBytesConfigFile

            attribute:
                failedLoadBytesConfigFile: class to test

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
        self.failedLoadBytesConfigFile = FailedLoadBytesConfigFile(
            id=1,
            storageName="local_sqlite",
            storageAction="load",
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
            event="failed load bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLoadBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLoadBytesConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLoadFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLoadBytesConfigFile, FailedLoadBytesConfigFile)
        assert isinstance(self.failedLoadBytesConfigFile, FileStorageError)
        assert isinstance(self.failedLoadBytesConfigFile, ClassStorageError)
        assert isinstance(self.failedLoadBytesConfigFile, ClassStorageEvent)
        assert isinstance(self.failedLoadBytesConfigFile, ClassError)
        assert isinstance(self.failedLoadBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedLoadBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedLoadBytesConfigFile, ClassEvent)
        assert isinstance(self.failedLoadBytesConfigFile, Error)
        assert isinstance(self.failedLoadBytesConfigFile, Event)
        assert isinstance(self.failedLoadBytesConfigFile, MainClass)
        assert isinstance(self.failedLoadBytesConfigFile, Exception)

        assert self.failedLoadBytesConfigFile.id == 1
        assert self.failedLoadBytesConfigFile.storageName == "local_sqlite"
        assert self.failedLoadBytesConfigFile.storageAction == "load"
        assert self.failedLoadBytesConfigFile.targetId == 42
        assert self.failedLoadBytesConfigFile.eventType == "bytesConfigFileStorageError"
        assert self.failedLoadBytesConfigFile.event == "failed load bytes config file"
        assert self.failedLoadBytesConfigFile.eventCode == 500
        assert self.failedLoadBytesConfigFile.classType == "FailedLoadBytesConfigFile"
        assert self.failedLoadBytesConfigFile.className == "FailedLoadBytesConfigFile"
        assert self.failedLoadBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLoadBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "load"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStorageError"
        assert defaultErr.event == "failed load bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLoadBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLoadBytesConfigFile):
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
            FailedLoadBytesConfigFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLoadBytesConfigFile.to_dict()
        createdError = FailedLoadBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLoadBytesConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "load"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLoadBytesConfigFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLoadBytesConfigFile.to_json()
        createdError = FailedLoadBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLoadBytesConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLoadBytesConfigFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLoadBytesConfigFile.to_bytes()
        createdError = FailedLoadBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLoadBytesConfigFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLoadBytesConfigFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLoadBytesConfigFile.set_target_from_file, self.failedLoadBytesConfigFile.set_target_from_instance):
            self.failedLoadBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLoadBytesConfigFile.targetId == 55
            assert self.failedLoadBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedLoadBytesConfigFile.targetClassId == 12
            assert self.failedLoadBytesConfigFile.targetClassCode == 0x120
            assert self.failedLoadBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedLoadBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedLoadBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLoadBytesConfigFile.targetId == 55
            assert self.failedLoadBytesConfigFile.targetFileSize == sourceFile.fileSize

        self.failedLoadBytesConfigFile.lock()
        assert self.failedLoadBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedLoadBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLoadBytesConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLoadBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLoadBytesConfigFile.update({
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
        assert self.failedLoadBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedLoadBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedLoadBytesConfigFile.targetFileSize == 88
        assert self.failedLoadBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLoadBytesConfigFile.targetId == 43
        assert self.failedLoadBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLoadBytesConfigFile(
            storageName="_identity",
            storageAction="load_identity",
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
            event="failed load file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLoadFile_identity",
            description="instance of failed load bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLoadFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed load bytes config file error_identity",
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
                FailedLoadBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedLoadBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedLoadBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLoadBytesConfigFile, FileEvent)
        assert isinstance(self.failedLoadBytesConfigFile, FileError)
        assert isinstance(self.failedLoadBytesConfigFile, FileStorageError)
        assert isinstance(self.failedLoadBytesConfigFile, FailedLoadFile)
        assert isinstance(self.failedLoadBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedLoadBytesConfigFile, BytesFileError)
        assert isinstance(self.failedLoadBytesConfigFile, BytesFileStorageError)
        assert isinstance(self.failedLoadBytesConfigFile, FailedLoadBytesFile)
        assert isinstance(self.failedLoadBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedLoadBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedLoadBytesConfigFile, ConfigFileStorageError)
        assert isinstance(self.failedLoadBytesConfigFile, FailedLoadConfigFile)
        assert isinstance(self.failedLoadBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedLoadBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedLoadBytesConfigFile, BytesConfigFileStorageError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedLoadBytesConfigFile.set_target_from_file, self.failedLoadBytesConfigFile.set_target_from_instance):
            self.failedLoadBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedLoadBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedLoadBytesConfigFile.targetBytesFormat == "png"
            assert self.failedLoadBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedLoadBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLoadBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedLoadBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedLoadBytesConfigFile, attrName, newValue)
            assert getattr(self.failedLoadBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadBytesConfigFile, attrName, badValue)

            assert getattr(self.failedLoadBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLoadBytesConfigFile, attrName)
            assert getattr(self.failedLoadBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLoadBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLoadBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLoadBytesConfigFile.check_attributes_conformity() == False
            assert self.failedLoadBytesConfigFile.to_dict() == {}
            assert str(self.failedLoadBytesConfigFile) == "class not conform"

            setattr(self.failedLoadBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedLoadBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedLoadBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedLoadBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedLoadBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLoadBytesConfigFile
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

        for setTarget in (self.failedLoadBytesConfigFile.set_target_from_file, self.failedLoadBytesConfigFile.set_target_from_instance):
            self.failedLoadBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedLoadBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLoadBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLoadBytesConfigFile.targetConfigIsValid == True
            assert self.failedLoadBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedLoadBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedLoadBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLoadBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedLoadBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedLoadBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedLoadBytesConfigFile, attrName, newValue)
            assert getattr(self.failedLoadBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLoadBytesConfigFile, attrName, badValue)

            assert getattr(self.failedLoadBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLoadBytesConfigFile, attrName)
            assert getattr(self.failedLoadBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLoadBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLoadBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLoadBytesConfigFile.check_attributes_conformity() == False
            assert self.failedLoadBytesConfigFile.to_dict() == {}
            assert str(self.failedLoadBytesConfigFile) == "class not conform"

            setattr(self.failedLoadBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedLoadBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedLoadBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedLoadBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedLoadBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLoadBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedLoadBytesConfigFile.to_dict()
        checksum = self.failedLoadBytesConfigFile.checksum

        assert self.failedLoadBytesConfigFile.update("not_a_dict") == False
        assert self.failedLoadBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedLoadBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedLoadBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedLoadBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedLoadBytesFile, "to_dict", return_value=False):
            assert self.failedLoadBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedLoadBytesFile, "from_dict", return_value=False):
            assert self.failedLoadBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedLoadBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedLoadBytesConfigFile.check_attributes_conformity() == False

        self.failedLoadBytesConfigFile.lock()
        assert self.failedLoadBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedLoadBytesConfigFile.from_dict(data) == False
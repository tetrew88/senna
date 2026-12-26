"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileDirectory import *

class Test_failedGetBytesConfigFileDirectory_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileDirectory

            attribute:
                failedGetBytesConfigFileDirectory: class to test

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
        self.failedGetBytesConfigFileDirectory = FailedGetBytesConfigFileDirectory(
            id=1,
            accessorName="testAccessor",
            accessType="get",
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
            eventType="bytesConfigFileInformationError",
            event="failed get bytes config file directory",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesConfigFileDirectory",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesConfigFileDirectory",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileDirectoryTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetBytesConfigFileDirectory, FailedGetBytesConfigFileDirectory)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ClassAccessError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ClassAccessEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ClassError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ClassEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, Error)
        assert isinstance(self.failedGetBytesConfigFileDirectory, Event)
        assert isinstance(self.failedGetBytesConfigFileDirectory, MainClass)
        assert isinstance(self.failedGetBytesConfigFileDirectory, Exception)

        assert self.failedGetBytesConfigFileDirectory.id == 1
        assert self.failedGetBytesConfigFileDirectory.accessorName == "testAccessor"
        assert self.failedGetBytesConfigFileDirectory.accessType == "get"
        assert self.failedGetBytesConfigFileDirectory.targetId == 42
        assert self.failedGetBytesConfigFileDirectory.eventType == "bytesConfigFileInformationError"
        assert self.failedGetBytesConfigFileDirectory.event == "failed get bytes config file directory"
        assert self.failedGetBytesConfigFileDirectory.eventCode == 500
        assert self.failedGetBytesConfigFileDirectory.classType == "FailedGetBytesConfigFileDirectory"
        assert self.failedGetBytesConfigFileDirectory.className == "FailedGetBytesConfigFileDirectory"
        assert self.failedGetBytesConfigFileDirectory.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesConfigFileDirectory(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed get bytes config file directory"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesConfigFileDirectory"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesConfigFileDirectory):
            raise defaultErr
        with self.assertRaises(FileInformationError):
            raise defaultErr
        with self.assertRaises(FileAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessError):
            raise defaultErr
        with self.assertRaises(ClassAccessEvent):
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
            FailedGetBytesConfigFileDirectory(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesConfigFileDirectory.to_dict()
        createdError = FailedGetBytesConfigFileDirectory.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesConfigFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileDirectory.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesConfigFileDirectory.to_json()
        createdError = FailedGetBytesConfigFileDirectory.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesConfigFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileDirectory.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesConfigFileDirectory.to_bytes()
        createdError = FailedGetBytesConfigFileDirectory.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesConfigFileDirectory)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileDirectory.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesConfigFileDirectory.set_target_from_file, self.failedGetBytesConfigFileDirectory.set_target_from_instance):
            self.failedGetBytesConfigFileDirectory.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileDirectory.targetId == 55
            assert self.failedGetBytesConfigFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileDirectory.targetClassName == "CustomFile"
            assert self.failedGetBytesConfigFileDirectory.targetClassId == 12
            assert self.failedGetBytesConfigFileDirectory.targetClassCode == 0x120
            assert self.failedGetBytesConfigFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileDirectory.targetFileName == sourceFile.fileName
            assert self.failedGetBytesConfigFileDirectory.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesConfigFileDirectory.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesConfigFileDirectory.targetId == 55
            assert self.failedGetBytesConfigFileDirectory.targetFileSize == sourceFile.fileSize

        self.failedGetBytesConfigFileDirectory.lock()
        assert self.failedGetBytesConfigFileDirectory.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesConfigFileDirectory.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesConfigFileDirectory.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesConfigFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesConfigFileDirectory.update({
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
        assert self.failedGetBytesConfigFileDirectory.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesConfigFileDirectory.targetFileName == "updated.bin"
        assert self.failedGetBytesConfigFileDirectory.targetFileSize == 88
        assert self.failedGetBytesConfigFileDirectory.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesConfigFileDirectory.targetId == 43
        assert self.failedGetBytesConfigFileDirectory.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesConfigFileDirectory(
            accessorName="_identity",
            accessType="get_identity",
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
            eventType="fileInformationError_identity",
            event="failed get bytes config file directory_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileDirectory_identity",
            description="instance of failed get bytes config file directory error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileDirectory_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes config file directory error_identity",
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
                FailedGetBytesConfigFileDirectory.__init_from_dict__(instance.to_dict()),
                FailedGetBytesConfigFileDirectory.__init_from_json__(instance.to_json()),
                FailedGetBytesConfigFileDirectory.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesConfigFileDirectory, FileEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FileError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FailedGetFileDirectory)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesFileEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesFileError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FailedGetBytesFileDirectory)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, ConfigFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, FailedGetConfigFileDirectory)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileDirectory, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesConfigFileDirectory.set_target_from_file, self.failedGetBytesConfigFileDirectory.set_target_from_instance):
            self.failedGetBytesConfigFileDirectory.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileDirectory.targetBytesIsAnalyzed == True
            assert self.failedGetBytesConfigFileDirectory.targetBytesFormat == "png"
            assert self.failedGetBytesConfigFileDirectory.targetBytesIsBinary == True

            checksum = self.failedGetBytesConfigFileDirectory.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileDirectory.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesConfigFileDirectory()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileDirectory, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileDirectory, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileDirectory, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileDirectory, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileDirectory, attrName)
            assert getattr(self.failedGetBytesConfigFileDirectory, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileDirectory, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileDirectory, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileDirectory.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileDirectory.to_dict() == {}
            assert str(self.failedGetBytesConfigFileDirectory) == "class not conform"

            setattr(self.failedGetBytesConfigFileDirectory, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileDirectory.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesConfigFileDirectory.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesConfigFileDirectory.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesConfigFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileDirectory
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

        for setTarget in (self.failedGetBytesConfigFileDirectory.set_target_from_file, self.failedGetBytesConfigFileDirectory.set_target_from_instance):
            self.failedGetBytesConfigFileDirectory.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileDirectory.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileDirectory.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileDirectory.targetConfigIsValid == True
            assert self.failedGetBytesConfigFileDirectory.targetConfigFormat == "bytes"
            assert self.failedGetBytesConfigFileDirectory.targetConfigIsComplete == True

            checksum = self.failedGetBytesConfigFileDirectory.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileDirectory.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetBytesConfigFileDirectory()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileDirectory(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileDirectory, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileDirectory, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileDirectory, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileDirectory, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileDirectory, attrName)
            assert getattr(self.failedGetBytesConfigFileDirectory, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileDirectory, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileDirectory, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileDirectory.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileDirectory.to_dict() == {}
            assert str(self.failedGetBytesConfigFileDirectory) == "class not conform"

            setattr(self.failedGetBytesConfigFileDirectory, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileDirectory.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetBytesConfigFileDirectory.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetBytesConfigFileDirectory.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetBytesConfigFileDirectory(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileDirectory
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetBytesConfigFileDirectory.to_dict()
        checksum = self.failedGetBytesConfigFileDirectory.checksum

        assert self.failedGetBytesConfigFileDirectory.update("not_a_dict") == False
        assert self.failedGetBytesConfigFileDirectory.update({"unknownKey": 1}) == False
        assert self.failedGetBytesConfigFileDirectory.from_dict("not_a_dict") == False
        assert self.failedGetBytesConfigFileDirectory.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileDirectory.checksum == checksum

        with mock.patch.object(FailedGetBytesFileDirectory, "to_dict", return_value=False):
            assert self.failedGetBytesConfigFileDirectory.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileDirectory, "from_dict", return_value=False):
            assert self.failedGetBytesConfigFileDirectory.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileDirectory, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesConfigFileDirectory.check_attributes_conformity() == False

        self.failedGetBytesConfigFileDirectory.lock()
        assert self.failedGetBytesConfigFileDirectory.update({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileDirectory.from_dict(data) == False
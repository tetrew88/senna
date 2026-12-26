"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedAnalyzeBytesConfigFile import *

class Test_failedAnalyzeBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedAnalyzeBytesConfigFile

            attribute:
                failedAnalyzeBytesConfigFile: class to test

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
        self.failedAnalyzeBytesConfigFile = FailedAnalyzeBytesConfigFile(
            id=1,
            accessorName="testAccessor",
            accessType="analyze",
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
            event="failed analyze bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAnalyzeBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAnalyzeBytesConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileSizeTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAnalyzeBytesConfigFile, FailedAnalyzeBytesConfigFile)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileInformationError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, FileAccessError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ClassAccessError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ClassAccessEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ClassError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ClassEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, Error)
        assert isinstance(self.failedAnalyzeBytesConfigFile, Event)
        assert isinstance(self.failedAnalyzeBytesConfigFile, MainClass)
        assert isinstance(self.failedAnalyzeBytesConfigFile, Exception)

        assert self.failedAnalyzeBytesConfigFile.id == 1
        assert self.failedAnalyzeBytesConfigFile.accessorName == "testAccessor"
        assert self.failedAnalyzeBytesConfigFile.accessType == "analyze"
        assert self.failedAnalyzeBytesConfigFile.targetId == 42
        assert self.failedAnalyzeBytesConfigFile.eventType == "bytesConfigFileInformationError"
        assert self.failedAnalyzeBytesConfigFile.event == "failed analyze bytes config file"
        assert self.failedAnalyzeBytesConfigFile.eventCode == 500
        assert self.failedAnalyzeBytesConfigFile.classType == "FailedAnalyzeBytesConfigFile"
        assert self.failedAnalyzeBytesConfigFile.className == "FailedAnalyzeBytesConfigFile"
        assert self.failedAnalyzeBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAnalyzeBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "analyze"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed analyze bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAnalyzeBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAnalyzeBytesConfigFile):
            raise defaultErr
        with self.assertRaises(BytesConfigFileInformationError):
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
            FailedAnalyzeBytesConfigFile(accessorName=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(accessType=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAnalyzeBytesConfigFile.to_dict()
        createdError = FailedAnalyzeBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAnalyzeBytesConfigFile)
        assert isinstance(createdError, BytesConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "analyze"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesConfigFile.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAnalyzeBytesConfigFile.to_json()
        createdError = FailedAnalyzeBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAnalyzeBytesConfigFile)
        assert isinstance(createdError, BytesConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesConfigFile.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAnalyzeBytesConfigFile.to_bytes()
        createdError = FailedAnalyzeBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAnalyzeBytesConfigFile)
        assert isinstance(createdError, BytesConfigFileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAnalyzeBytesConfigFile.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAnalyzeBytesConfigFile.set_target_from_file, self.failedAnalyzeBytesConfigFile.set_target_from_instance):
            self.failedAnalyzeBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesConfigFile.targetId == 55
            assert self.failedAnalyzeBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedAnalyzeBytesConfigFile.targetClassId == 12
            assert self.failedAnalyzeBytesConfigFile.targetClassCode == 0x120
            assert self.failedAnalyzeBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedAnalyzeBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedAnalyzeBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAnalyzeBytesConfigFile.targetId == 55
            assert self.failedAnalyzeBytesConfigFile.targetFileSize == sourceFile.fileSize

        self.failedAnalyzeBytesConfigFile.lock()
        assert self.failedAnalyzeBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedAnalyzeBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAnalyzeBytesConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAnalyzeBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAnalyzeBytesConfigFile.update({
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
        assert self.failedAnalyzeBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedAnalyzeBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedAnalyzeBytesConfigFile.targetFileSize == 88
        assert self.failedAnalyzeBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAnalyzeBytesConfigFile.targetId == 43
        assert self.failedAnalyzeBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAnalyzeBytesConfigFile(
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
            event="failed analyze bytes config file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileSize_identity",
            description="instance of failed analyze bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileSize_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed analyze bytes config file error_identity",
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
                FailedAnalyzeBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedAnalyzeBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedAnalyzeBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAnalyzeBytesConfigFile, FileEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, FileError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, FileAccessError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, FileInformationError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesFileError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesFileAccessError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesFileInformationError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, FailedAnalyzeBytesFile)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ConfigFileAccessError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, ConfigFileInformationError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileAccessError)
        assert isinstance(self.failedAnalyzeBytesConfigFile, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedAnalyzeBytesConfigFile.set_target_from_file, self.failedAnalyzeBytesConfigFile.set_target_from_instance):
            self.failedAnalyzeBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedAnalyzeBytesConfigFile.targetBytesFormat == "png"
            assert self.failedAnalyzeBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedAnalyzeBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedAnalyzeBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedAnalyzeBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedAnalyzeBytesConfigFile, attrName, newValue)
            assert getattr(self.failedAnalyzeBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAnalyzeBytesConfigFile, attrName, badValue)

            assert getattr(self.failedAnalyzeBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAnalyzeBytesConfigFile, attrName)
            assert getattr(self.failedAnalyzeBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedAnalyzeBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedAnalyzeBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedAnalyzeBytesConfigFile.check_attributes_conformity() == False
            assert self.failedAnalyzeBytesConfigFile.to_dict() == {}
            assert str(self.failedAnalyzeBytesConfigFile) == "class not conform"

            setattr(self.failedAnalyzeBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedAnalyzeBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedAnalyzeBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedAnalyzeBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedAnalyzeBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAnalyzeBytesConfigFile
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

        for setTarget in (self.failedAnalyzeBytesConfigFile.set_target_from_file, self.failedAnalyzeBytesConfigFile.set_target_from_instance):
            self.failedAnalyzeBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedAnalyzeBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedAnalyzeBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedAnalyzeBytesConfigFile.targetConfigIsValid == True
            assert self.failedAnalyzeBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedAnalyzeBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedAnalyzeBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedAnalyzeBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedAnalyzeBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedAnalyzeBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedAnalyzeBytesConfigFile, attrName, newValue)
            assert getattr(self.failedAnalyzeBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAnalyzeBytesConfigFile, attrName, badValue)

            assert getattr(self.failedAnalyzeBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAnalyzeBytesConfigFile, attrName)
            assert getattr(self.failedAnalyzeBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedAnalyzeBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedAnalyzeBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedAnalyzeBytesConfigFile.check_attributes_conformity() == False
            assert self.failedAnalyzeBytesConfigFile.to_dict() == {}
            assert str(self.failedAnalyzeBytesConfigFile) == "class not conform"

            setattr(self.failedAnalyzeBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedAnalyzeBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedAnalyzeBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedAnalyzeBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedAnalyzeBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAnalyzeBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedAnalyzeBytesConfigFile.to_dict()
        checksum = self.failedAnalyzeBytesConfigFile.checksum

        assert self.failedAnalyzeBytesConfigFile.update("not_a_dict") == False
        assert self.failedAnalyzeBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedAnalyzeBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedAnalyzeBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedAnalyzeBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedAnalyzeBytesFile, "to_dict", return_value=False):
            assert self.failedAnalyzeBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedAnalyzeBytesFile, "from_dict", return_value=False):
            assert self.failedAnalyzeBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedAnalyzeBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedAnalyzeBytesConfigFile.check_attributes_conformity() == False

        self.failedAnalyzeBytesConfigFile.lock()
        assert self.failedAnalyzeBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedAnalyzeBytesConfigFile.from_dict(data) == False
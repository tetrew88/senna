"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileAccessErrors.bytesConfigFileInformationErrors.failedGetBytesConfigFileSize import *

class Test_failedGetBytesConfigFileSize_u(unittest.TestCase):
    """
        testing class of the FailedGetBytesConfigFileSize

            attribute:
                failedGetBytesConfigFileSize: class to test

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
        self.failedGetBytesConfigFileSize = FailedGetBytesConfigFileSize(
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
            event="failed get bytes config file size",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetBytesConfigFileSize",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetBytesConfigFileSize",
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
        assert isinstance(self.failedGetBytesConfigFileSize, FailedGetBytesConfigFileSize)
        assert isinstance(self.failedGetBytesConfigFileSize, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileSize, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileSize, ClassAccessError)
        assert isinstance(self.failedGetBytesConfigFileSize, ClassAccessEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, ClassError)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, ClassEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, Error)
        assert isinstance(self.failedGetBytesConfigFileSize, Event)
        assert isinstance(self.failedGetBytesConfigFileSize, MainClass)
        assert isinstance(self.failedGetBytesConfigFileSize, Exception)

        assert self.failedGetBytesConfigFileSize.id == 1
        assert self.failedGetBytesConfigFileSize.accessorName == "testAccessor"
        assert self.failedGetBytesConfigFileSize.accessType == "get"
        assert self.failedGetBytesConfigFileSize.targetId == 42
        assert self.failedGetBytesConfigFileSize.eventType == "bytesConfigFileInformationError"
        assert self.failedGetBytesConfigFileSize.event == "failed get bytes config file size"
        assert self.failedGetBytesConfigFileSize.eventCode == 500
        assert self.failedGetBytesConfigFileSize.classType == "FailedGetBytesConfigFileSize"
        assert self.failedGetBytesConfigFileSize.className == "FailedGetBytesConfigFileSize"
        assert self.failedGetBytesConfigFileSize.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetBytesConfigFileSize(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileInformationError"
        assert defaultErr.event == "failed get bytes config file size"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetBytesConfigFileSize"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetBytesConfigFileSize):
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
            FailedGetBytesConfigFileSize(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetBytesConfigFileSize.to_dict()
        createdError = FailedGetBytesConfigFileSize.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetBytesConfigFileSize)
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
            FailedGetBytesConfigFileSize.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileSize.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetBytesConfigFileSize.to_json()
        createdError = FailedGetBytesConfigFileSize.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetBytesConfigFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileSize.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetBytesConfigFileSize.to_bytes()
        createdError = FailedGetBytesConfigFileSize.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetBytesConfigFileSize)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "bytesConfigFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetBytesConfigFileSize.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetBytesConfigFileSize.set_target_from_file, self.failedGetBytesConfigFileSize.set_target_from_instance):
            self.failedGetBytesConfigFileSize.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileSize.targetId == 55
            assert self.failedGetBytesConfigFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileSize.targetClassName == "CustomFile"
            assert self.failedGetBytesConfigFileSize.targetClassId == 12
            assert self.failedGetBytesConfigFileSize.targetClassCode == 0x120
            assert self.failedGetBytesConfigFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileSize.targetFileName == sourceFile.fileName
            assert self.failedGetBytesConfigFileSize.targetFileSize == sourceFile.fileSize
            assert self.failedGetBytesConfigFileSize.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetBytesConfigFileSize.targetId == 55
            assert self.failedGetBytesConfigFileSize.targetFileSize == sourceFile.fileSize

        self.failedGetBytesConfigFileSize.lock()
        assert self.failedGetBytesConfigFileSize.set_target_from_file(sourceFile) == False
        assert self.failedGetBytesConfigFileSize.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetBytesConfigFileSize.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetBytesConfigFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetBytesConfigFileSize.update({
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
        assert self.failedGetBytesConfigFileSize.targetFilePath == "data/updated.bin"
        assert self.failedGetBytesConfigFileSize.targetFileName == "updated.bin"
        assert self.failedGetBytesConfigFileSize.targetFileSize == 88
        assert self.failedGetBytesConfigFileSize.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetBytesConfigFileSize.targetId == 43
        assert self.failedGetBytesConfigFileSize.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetBytesConfigFileSize(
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
            event="failed get bytes config file size_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileSize_identity",
            description="instance of failed get bytes config file size error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileSize_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get bytes config file size error_identity",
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
                FailedGetBytesConfigFileSize.__init_from_dict__(instance.to_dict()),
                FailedGetBytesConfigFileSize.__init_from_json__(instance.to_json()),
                FailedGetBytesConfigFileSize.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetBytesConfigFileSize, FileEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, FileError)
        assert isinstance(self.failedGetBytesConfigFileSize, FileAccessError)
        assert isinstance(self.failedGetBytesConfigFileSize, FileInformationError)
        assert isinstance(self.failedGetBytesConfigFileSize, FailedGetFileSize)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesFileEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesFileError)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileSize, FailedGetBytesFileSize)
        assert isinstance(self.failedGetBytesConfigFileSize, ConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, ConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileSize, ConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileSize, ConfigFileInformationError)
        assert isinstance(self.failedGetBytesConfigFileSize, FailedGetConfigFileSize)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesConfigFileEvent)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesConfigFileError)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesConfigFileAccessError)
        assert isinstance(self.failedGetBytesConfigFileSize, BytesConfigFileInformationError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedGetBytesConfigFileSize.set_target_from_file, self.failedGetBytesConfigFileSize.set_target_from_instance):
            self.failedGetBytesConfigFileSize.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileSize.targetBytesIsAnalyzed == True
            assert self.failedGetBytesConfigFileSize.targetBytesFormat == "png"
            assert self.failedGetBytesConfigFileSize.targetBytesIsBinary == True

            checksum = self.failedGetBytesConfigFileSize.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileSize.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedGetBytesConfigFileSize()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileSize, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileSize, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileSize, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileSize, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileSize, attrName)
            assert getattr(self.failedGetBytesConfigFileSize, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileSize, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileSize, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileSize.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileSize.to_dict() == {}
            assert str(self.failedGetBytesConfigFileSize) == "class not conform"

            setattr(self.failedGetBytesConfigFileSize, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileSize.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedGetBytesConfigFileSize.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedGetBytesConfigFileSize.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedGetBytesConfigFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileSize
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

        for setTarget in (self.failedGetBytesConfigFileSize.set_target_from_file, self.failedGetBytesConfigFileSize.set_target_from_instance):
            self.failedGetBytesConfigFileSize.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetBytesConfigFileSize.targetClassUuid == sourceFile.uuid
            assert self.failedGetBytesConfigFileSize.targetFilePath == sourceFile.filePath
            assert self.failedGetBytesConfigFileSize.targetConfigIsValid == True
            assert self.failedGetBytesConfigFileSize.targetConfigFormat == "bytes"
            assert self.failedGetBytesConfigFileSize.targetConfigIsComplete == True

            checksum = self.failedGetBytesConfigFileSize.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetBytesConfigFileSize.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetBytesConfigFileSize()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetBytesConfigFileSize(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetBytesConfigFileSize, attrName, newValue)
            assert getattr(self.failedGetBytesConfigFileSize, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetBytesConfigFileSize, attrName, badValue)

            assert getattr(self.failedGetBytesConfigFileSize, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetBytesConfigFileSize, attrName)
            assert getattr(self.failedGetBytesConfigFileSize, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetBytesConfigFileSize, f"_{attrName}", badValue)
            assert getattr(self.failedGetBytesConfigFileSize, f"check_{attrName}_conformity")() == False
            assert self.failedGetBytesConfigFileSize.check_attributes_conformity() == False
            assert self.failedGetBytesConfigFileSize.to_dict() == {}
            assert str(self.failedGetBytesConfigFileSize) == "class not conform"

            setattr(self.failedGetBytesConfigFileSize, f"_{attrName}", goodValue)
            assert self.failedGetBytesConfigFileSize.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetBytesConfigFileSize.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetBytesConfigFileSize.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetBytesConfigFileSize(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetBytesConfigFileSize
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetBytesConfigFileSize.to_dict()
        checksum = self.failedGetBytesConfigFileSize.checksum

        assert self.failedGetBytesConfigFileSize.update("not_a_dict") == False
        assert self.failedGetBytesConfigFileSize.update({"unknownKey": 1}) == False
        assert self.failedGetBytesConfigFileSize.from_dict("not_a_dict") == False
        assert self.failedGetBytesConfigFileSize.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileSize.checksum == checksum

        with mock.patch.object(FailedGetBytesFileSize, "to_dict", return_value=False):
            assert self.failedGetBytesConfigFileSize.to_dict() == {}
        with mock.patch.object(FailedGetBytesFileSize, "from_dict", return_value=False):
            assert self.failedGetBytesConfigFileSize.from_dict(data) == False
        with mock.patch.object(FailedGetBytesFileSize, "check_attributes_conformity", return_value=False):
            assert self.failedGetBytesConfigFileSize.check_attributes_conformity() == False

        self.failedGetBytesConfigFileSize.lock()
        assert self.failedGetBytesConfigFileSize.update({"targetConfigIsValid": False}) == False
        assert self.failedGetBytesConfigFileSize.from_dict(data) == False
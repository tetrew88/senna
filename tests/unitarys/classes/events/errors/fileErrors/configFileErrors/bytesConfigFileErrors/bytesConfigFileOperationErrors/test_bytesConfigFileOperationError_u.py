"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileOperationError import *

class Test_bytesConfigFileOperationError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileOperationError

            attribute:
                bytesConfigFileOperationError: class to test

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
        self.bytesConfigFileOperationError = BytesConfigFileOperationError(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileOperationError",
            event="bytes config file operation error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileOperationError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileOperationError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileOperationError, BytesConfigFileOperationError)
        assert isinstance(self.bytesConfigFileOperationError, FileOperationEvent)
        assert isinstance(self.bytesConfigFileOperationError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileOperationError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileOperationError, ClassError)
        assert isinstance(self.bytesConfigFileOperationError, ClassEvent)
        assert isinstance(self.bytesConfigFileOperationError, Error)
        assert isinstance(self.bytesConfigFileOperationError, Event)
        assert isinstance(self.bytesConfigFileOperationError, MainClass)
        assert isinstance(self.bytesConfigFileOperationError, Exception)

        assert self.bytesConfigFileOperationError.id == 1
        assert self.bytesConfigFileOperationError.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileOperationError.fileAction == "read"
        assert self.bytesConfigFileOperationError.targetId == 42
        assert self.bytesConfigFileOperationError.eventType == "bytesConfigFileOperationError"
        assert self.bytesConfigFileOperationError.event == "bytes config file operation error"
        assert self.bytesConfigFileOperationError.eventCode == 500
        assert self.bytesConfigFileOperationError.classType == "BytesConfigFileOperationError"
        assert self.bytesConfigFileOperationError.className == "BytesConfigFileOperationError"
        assert self.bytesConfigFileOperationError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileOperationError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileOperationError"
        assert defaultErr.event == "bytes config file operation error"
        assert defaultErr.eventCode == 0
        assert defaultErr.eventLevel == 0
        assert defaultErr.classType == "BytesConfigFileOperationError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileOperationError):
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
            BytesConfigFileOperationError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileOperationError.to_dict()
        createdError = BytesConfigFileOperationError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.fileAction == "read"
        assert createdError.eventType == "bytesConfigFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileOperationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileOperationError.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileOperationError.to_json()
        createdError = BytesConfigFileOperationError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesConfigFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileOperationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileOperationError.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileOperationError.to_bytes()
        createdError = BytesConfigFileOperationError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, BytesConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.bin"
        assert createdError.eventType == "bytesConfigFileOperationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileOperationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileOperationError.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileOperationError.set_target_from_file, self.bytesConfigFileOperationError.set_target_from_instance):
            self.bytesConfigFileOperationError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileOperationError.targetId == 55
            assert self.bytesConfigFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileOperationError.targetClassName == "CustomFile"
            assert self.bytesConfigFileOperationError.targetClassId == 12
            assert self.bytesConfigFileOperationError.targetClassCode == 0x120
            assert self.bytesConfigFileOperationError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileOperationError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileOperationError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileOperationError.lock()
        assert self.bytesConfigFileOperationError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileOperationError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileOperationError.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileOperationError.update({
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
        assert self.bytesConfigFileOperationError.targetFileSize == 88
        assert self.bytesConfigFileOperationError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileOperationError.targetFileName == "updated.bin"
        assert self.bytesConfigFileOperationError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileOperationError.targetId == 43
        assert self.bytesConfigFileOperationError.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileOperationError(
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
            eventType="fileOperationError_identity",
            event="bytes config file operation error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileOperationError_identity",
            description="instance of bytes config file operation error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file operation error_identity",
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
                BytesConfigFileOperationError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileOperationError.__init_from_json__(instance.to_json()),
                BytesConfigFileOperationError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileOperationError, FileEvent)
        assert isinstance(self.bytesConfigFileOperationError, FileError)
        assert isinstance(self.bytesConfigFileOperationError, FileOperationEvent)
        assert isinstance(self.bytesConfigFileOperationError, FileOperationError)
        assert isinstance(self.bytesConfigFileOperationError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileOperationError, BytesFileError)
        assert isinstance(self.bytesConfigFileOperationError, BytesFileOperationError)
        assert isinstance(self.bytesConfigFileOperationError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileOperationError, ConfigFileError)
        assert isinstance(self.bytesConfigFileOperationError, ConfigFileOperationError)
        assert isinstance(self.bytesConfigFileOperationError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileOperationError, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileOperationError.set_target_from_file, self.bytesConfigFileOperationError.set_target_from_instance):
            self.bytesConfigFileOperationError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileOperationError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileOperationError.targetBytesFormat == "png"
            assert self.bytesConfigFileOperationError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileOperationError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileOperationError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileOperationError, attrName, newValue)
            assert getattr(self.bytesConfigFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileOperationError, attrName, badValue)

            assert getattr(self.bytesConfigFileOperationError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileOperationError, attrName)
            assert getattr(self.bytesConfigFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileOperationError.check_attributes_conformity() == False
            assert self.bytesConfigFileOperationError.to_dict() == {}
            assert str(self.bytesConfigFileOperationError) == "class not conform"

            setattr(self.bytesConfigFileOperationError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileOperationError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileOperationError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileOperationError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileOperationError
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

        for setTarget in (self.bytesConfigFileOperationError.set_target_from_file, self.bytesConfigFileOperationError.set_target_from_instance):
            self.bytesConfigFileOperationError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileOperationError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileOperationError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileOperationError.targetConfigIsValid == True
            assert self.bytesConfigFileOperationError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileOperationError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileOperationError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileOperationError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileOperationError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileOperationError, attrName, newValue)
            assert getattr(self.bytesConfigFileOperationError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileOperationError, attrName, badValue)

            assert getattr(self.bytesConfigFileOperationError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileOperationError, attrName)
            assert getattr(self.bytesConfigFileOperationError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileOperationError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileOperationError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileOperationError.check_attributes_conformity() == False
            assert self.bytesConfigFileOperationError.to_dict() == {}
            assert str(self.bytesConfigFileOperationError) == "class not conform"

            setattr(self.bytesConfigFileOperationError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileOperationError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileOperationError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileOperationError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileOperationError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileOperationError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileOperationError.to_dict()
        checksum = self.bytesConfigFileOperationError.checksum

        assert self.bytesConfigFileOperationError.update("not_a_dict") == False
        assert self.bytesConfigFileOperationError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileOperationError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileOperationError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileOperationError.checksum == checksum

        with mock.patch.object(BytesFileOperationError, "to_dict", return_value=False):
            assert self.bytesConfigFileOperationError.to_dict() == {}
        with mock.patch.object(BytesFileOperationError, "from_dict", return_value=False):
            assert self.bytesConfigFileOperationError.from_dict(data) == False
        with mock.patch.object(BytesFileOperationError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileOperationError.check_attributes_conformity() == False

        self.bytesConfigFileOperationError.lock()
        assert self.bytesConfigFileOperationError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileOperationError.from_dict(data) == False
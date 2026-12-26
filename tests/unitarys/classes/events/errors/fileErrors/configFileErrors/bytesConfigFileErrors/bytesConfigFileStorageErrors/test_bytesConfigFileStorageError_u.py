"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStorageErrors.bytesConfigFileStorageError import *

class Test_bytesConfigFileStorageError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileStorageError

            attribute:
                bytesConfigFileStorageError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesConfigFileStorageError = BytesConfigFileStorageError(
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
            event="bytes config file storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileStorageError, BytesConfigFileStorageError)
        assert isinstance(self.bytesConfigFileStorageError, ClassStorageError)
        assert isinstance(self.bytesConfigFileStorageError, ClassStorageEvent)
        assert isinstance(self.bytesConfigFileStorageError, ClassError)
        assert isinstance(self.bytesConfigFileStorageError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileStorageError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStorageError, ClassEvent)
        assert isinstance(self.bytesConfigFileStorageError, Error)
        assert isinstance(self.bytesConfigFileStorageError, Event)
        assert isinstance(self.bytesConfigFileStorageError, MainClass)
        assert isinstance(self.bytesConfigFileStorageError, Exception)

        assert self.bytesConfigFileStorageError.id == 1
        assert self.bytesConfigFileStorageError.storageName == "local_sqlite"
        assert self.bytesConfigFileStorageError.storageAction == "save"
        assert self.bytesConfigFileStorageError.targetId == 42
        assert self.bytesConfigFileStorageError.eventType == "bytesConfigFileStorageError"
        assert self.bytesConfigFileStorageError.event == "bytes config file storage error"
        assert self.bytesConfigFileStorageError.eventCode == 500
        assert self.bytesConfigFileStorageError.classType == "BytesConfigFileStorageError"
        assert self.bytesConfigFileStorageError.className == "BytesConfigFileStorageError"
        assert self.bytesConfigFileStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStorageError"
        assert defaultErr.event == "bytes config file storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileStorageError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileStorageError):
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
            BytesConfigFileStorageError(storageName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileStorageError.to_dict()
        createdError = BytesConfigFileStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileStorageError)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileStorageError.to_json()
        createdError = BytesConfigFileStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileStorageError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileStorageError.to_bytes()
        createdError = BytesConfigFileStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileStorageError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "bytesConfigFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileStorageError.set_target_from_file, self.bytesConfigFileStorageError.set_target_from_instance):
            self.bytesConfigFileStorageError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStorageError.targetId == 55
            assert self.bytesConfigFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStorageError.targetClassName == "CustomFile"
            assert self.bytesConfigFileStorageError.targetClassId == 12
            assert self.bytesConfigFileStorageError.targetClassCode == 0x120
            assert self.bytesConfigFileStorageError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStorageError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileStorageError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileStorageError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileStorageError.targetId == 55
            assert self.bytesConfigFileStorageError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileStorageError.lock()
        assert self.bytesConfigFileStorageError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileStorageError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileStorageError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileStorageError.update({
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
        assert self.bytesConfigFileStorageError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileStorageError.targetFileName == "updated.bin"
        assert self.bytesConfigFileStorageError.targetFileSize == 88
        assert self.bytesConfigFileStorageError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileStorageError.targetId == 43
        assert self.bytesConfigFileStorageError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileStorageError, attrName, new=badValue):
                assert self.bytesConfigFileStorageError.check_attributes_conformity() == False
                assert self.bytesConfigFileStorageError.to_dict() == {}
                assert str(self.bytesConfigFileStorageError) == "class not conform"

        with patch.object(ClassStorageError, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileStorageError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileStorageError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesConfigFileStorageError.to_dict()
        checksum = self.bytesConfigFileStorageError.checksum

        assert self.bytesConfigFileStorageError.update(False) == False
        assert self.bytesConfigFileStorageError.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileStorageError.from_dict(False) == False
        assert self.bytesConfigFileStorageError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileStorageError, 'from_dict', return_value=False):
            assert self.bytesConfigFileStorageError.from_dict(data) == False

        with patch.object(BytesFileStorageError, 'to_dict', return_value=False):
            assert self.bytesConfigFileStorageError.to_dict() == {}

        assert self.bytesConfigFileStorageError.checksum == checksum

        self.bytesConfigFileStorageError.lock()
        checksum = self.bytesConfigFileStorageError.checksum
        assert self.bytesConfigFileStorageError.update({"targetFileSize": 999}) == False
        assert self.bytesConfigFileStorageError.from_dict(data) == False
        assert self.bytesConfigFileStorageError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            event="bytes config file storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileStorageError_identity",
            description="instance of bytes config file storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes config file storage error of the core_identity",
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
                BytesConfigFileStorageError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileStorageError.__init_from_json__(instance.to_json()),
                BytesConfigFileStorageError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileStorageError, FileEvent)
        assert isinstance(self.bytesConfigFileStorageError, FileError)
        assert isinstance(self.bytesConfigFileStorageError, FileStorageError)
        assert isinstance(self.bytesConfigFileStorageError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileStorageError, BytesFileError)
        assert isinstance(self.bytesConfigFileStorageError, BytesFileStorageError)
        assert isinstance(self.bytesConfigFileStorageError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileStorageError, ConfigFileError)
        assert isinstance(self.bytesConfigFileStorageError, ConfigFileStorageError)
        assert isinstance(self.bytesConfigFileStorageError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStorageError, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileStorageError.set_target_from_file, self.bytesConfigFileStorageError.set_target_from_instance):
            self.bytesConfigFileStorageError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStorageError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStorageError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileStorageError.targetBytesFormat == "png"
            assert self.bytesConfigFileStorageError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileStorageError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStorageError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileStorageError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStorageError, attrName, newValue)
            assert getattr(self.bytesConfigFileStorageError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStorageError, attrName, badValue)

            assert getattr(self.bytesConfigFileStorageError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStorageError, attrName)
            assert getattr(self.bytesConfigFileStorageError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStorageError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStorageError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStorageError.check_attributes_conformity() == False
            assert self.bytesConfigFileStorageError.to_dict() == {}
            assert str(self.bytesConfigFileStorageError) == "class not conform"

            setattr(self.bytesConfigFileStorageError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStorageError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileStorageError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileStorageError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStorageError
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

        for setTarget in (self.bytesConfigFileStorageError.set_target_from_file, self.bytesConfigFileStorageError.set_target_from_instance):
            self.bytesConfigFileStorageError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStorageError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStorageError.targetConfigIsValid == True
            assert self.bytesConfigFileStorageError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileStorageError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileStorageError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStorageError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileStorageError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStorageError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStorageError, attrName, newValue)
            assert getattr(self.bytesConfigFileStorageError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStorageError, attrName, badValue)

            assert getattr(self.bytesConfigFileStorageError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStorageError, attrName)
            assert getattr(self.bytesConfigFileStorageError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStorageError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStorageError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStorageError.check_attributes_conformity() == False
            assert self.bytesConfigFileStorageError.to_dict() == {}
            assert str(self.bytesConfigFileStorageError) == "class not conform"

            setattr(self.bytesConfigFileStorageError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStorageError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileStorageError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileStorageError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStorageError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileStorageError.to_dict()
        checksum = self.bytesConfigFileStorageError.checksum

        assert self.bytesConfigFileStorageError.update("not_a_dict") == False
        assert self.bytesConfigFileStorageError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileStorageError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileStorageError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStorageError.checksum == checksum

        with mock.patch.object(BytesFileStorageError, "to_dict", return_value=False):
            assert self.bytesConfigFileStorageError.to_dict() == {}
        with mock.patch.object(BytesFileStorageError, "from_dict", return_value=False):
            assert self.bytesConfigFileStorageError.from_dict(data) == False
        with mock.patch.object(BytesFileStorageError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileStorageError.check_attributes_conformity() == False

        self.bytesConfigFileStorageError.lock()
        assert self.bytesConfigFileStorageError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStorageError.from_dict(data) == False
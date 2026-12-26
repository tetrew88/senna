"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.bytesConfigFileMetadataError import *

class Test_bytesConfigFileMetadataError_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileMetadataError

            attribute:
                bytesConfigFileMetadataError: class to test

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
        self.bytesConfigFileMetadataError = BytesConfigFileMetadataError(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="bytesConfigFileMetadataError",
            event="bytes config file metadata error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileMetadataError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileMetadataError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileMetadataError, BytesConfigFileMetadataError)
        assert isinstance(self.bytesConfigFileMetadataError, ClassMetadataError)
        assert isinstance(self.bytesConfigFileMetadataError, ClassMetadataEvent)
        assert isinstance(self.bytesConfigFileMetadataError, ClassError)
        assert isinstance(self.bytesConfigFileMetadataError, BytesConfigFileError)
        assert isinstance(self.bytesConfigFileMetadataError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileMetadataError, ClassEvent)
        assert isinstance(self.bytesConfigFileMetadataError, Error)
        assert isinstance(self.bytesConfigFileMetadataError, Event)
        assert isinstance(self.bytesConfigFileMetadataError, MainClass)
        assert isinstance(self.bytesConfigFileMetadataError, Exception)

        assert self.bytesConfigFileMetadataError.id == 1
        assert self.bytesConfigFileMetadataError.metadataField == "description"
        assert self.bytesConfigFileMetadataError.modifiedKeys == ["description"]
        assert self.bytesConfigFileMetadataError.targetId == 42
        assert self.bytesConfigFileMetadataError.eventType == "bytesConfigFileMetadataError"
        assert self.bytesConfigFileMetadataError.event == "bytes config file metadata error"
        assert self.bytesConfigFileMetadataError.eventCode == 500
        assert self.bytesConfigFileMetadataError.classType == "BytesConfigFileMetadataError"
        assert self.bytesConfigFileMetadataError.className == "BytesConfigFileMetadataError"
        assert self.bytesConfigFileMetadataError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = BytesConfigFileMetadataError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == ""
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileMetadataError"
        assert defaultErr.event == "bytes config file metadata error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "BytesConfigFileMetadataError"
        assert defaultErr.isConform == True

        with self.assertRaises(BytesConfigFileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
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
            BytesConfigFileMetadataError(metadataField=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileMetadataError.to_dict()
        createdError = BytesConfigFileMetadataError.__init_from_dict__(validDict)

        assert isinstance(createdError, BytesConfigFileMetadataError)
        assert isinstance(createdError, ClassMetadataError)
        assert isinstance(createdError, ClassMetadataEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "description"
        assert createdError.modifiedKeys == ["description"]
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileMetadataError.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileMetadataError.to_json()
        createdError = BytesConfigFileMetadataError.__init_from_json__(validJson)

        assert isinstance(createdError, BytesConfigFileMetadataError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileMetadataError.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileMetadataError.to_bytes()
        createdError = BytesConfigFileMetadataError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, BytesConfigFileMetadataError)
        assert isinstance(createdError, BytesConfigFileError)
        assert createdError.metadataField == "description"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileMetadataError.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileMetadataError.set_target_from_file, self.bytesConfigFileMetadataError.set_target_from_instance):
            self.bytesConfigFileMetadataError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileMetadataError.targetId == 55
            assert self.bytesConfigFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileMetadataError.targetClassName == "CustomFile"
            assert self.bytesConfigFileMetadataError.targetClassId == 12
            assert self.bytesConfigFileMetadataError.targetClassCode == 0x120
            assert self.bytesConfigFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileMetadataError.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileMetadataError.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileMetadataError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileMetadataError.targetId == 55
            assert self.bytesConfigFileMetadataError.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileMetadataError.lock()
        assert self.bytesConfigFileMetadataError.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileMetadataError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileMetadataError.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileMetadataError.update({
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
        assert self.bytesConfigFileMetadataError.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileMetadataError.targetFileName == "updated.bin"
        assert self.bytesConfigFileMetadataError.targetFileSize == 88
        assert self.bytesConfigFileMetadataError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileMetadataError.targetId == 43
        assert self.bytesConfigFileMetadataError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileMetadataError, attrName, new=badValue):
                assert self.bytesConfigFileMetadataError.check_attributes_conformity() == False
                assert self.bytesConfigFileMetadataError.to_dict() == {}
                assert str(self.bytesConfigFileMetadataError) == "class not conform"

        with patch.object(ClassMetadataError, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileMetadataError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileMetadataError)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.bytesConfigFileMetadataError.to_dict()
        checksum = self.bytesConfigFileMetadataError.checksum

        assert self.bytesConfigFileMetadataError.update(False) == False
        assert self.bytesConfigFileMetadataError.update({"unknownOnly": 123}) == False
        assert self.bytesConfigFileMetadataError.from_dict(False) == False
        assert self.bytesConfigFileMetadataError.from_dict({"bad": "dict"}) == False

        with patch.object(BytesFileMetadataError, 'from_dict', return_value=False):
            assert self.bytesConfigFileMetadataError.from_dict(data) == False

        with patch.object(BytesFileMetadataError, 'to_dict', return_value=False):
            assert self.bytesConfigFileMetadataError.to_dict() == {}

        assert self.bytesConfigFileMetadataError.checksum == checksum

        self.bytesConfigFileMetadataError.lock()
        checksum = self.bytesConfigFileMetadataError.checksum
        assert self.bytesConfigFileMetadataError.update({"targetFileSize": 999}) == False
        assert self.bytesConfigFileMetadataError.from_dict(data) == False
        assert self.bytesConfigFileMetadataError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileMetadataError(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataError_identity",
            event="bytes config file metadata error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileMetadataError_identity",
            description="instance of bytes config file metadata error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all bytes config file metadata error of the core_identity",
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
                BytesConfigFileMetadataError.__init_from_dict__(instance.to_dict()),
                BytesConfigFileMetadataError.__init_from_json__(instance.to_json()),
                BytesConfigFileMetadataError.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesConfigFileMetadataError, FileEvent)
        assert isinstance(self.bytesConfigFileMetadataError, FileError)
        assert isinstance(self.bytesConfigFileMetadataError, FileMetadataError)
        assert isinstance(self.bytesConfigFileMetadataError, BytesFileEvent)
        assert isinstance(self.bytesConfigFileMetadataError, BytesFileError)
        assert isinstance(self.bytesConfigFileMetadataError, BytesFileMetadataError)
        assert isinstance(self.bytesConfigFileMetadataError, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileMetadataError, ConfigFileError)
        assert isinstance(self.bytesConfigFileMetadataError, ConfigFileMetadataError)
        assert isinstance(self.bytesConfigFileMetadataError, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileMetadataError, BytesConfigFileError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileMetadataError.set_target_from_file, self.bytesConfigFileMetadataError.set_target_from_instance):
            self.bytesConfigFileMetadataError.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileMetadataError.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileMetadataError.targetBytesFormat == "png"
            assert self.bytesConfigFileMetadataError.targetBytesIsBinary == True

            checksum = self.bytesConfigFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileMetadataError.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileMetadataError()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileMetadataError, attrName, newValue)
            assert getattr(self.bytesConfigFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileMetadataError, attrName, badValue)

            assert getattr(self.bytesConfigFileMetadataError, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileMetadataError, attrName)
            assert getattr(self.bytesConfigFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileMetadataError.check_attributes_conformity() == False
            assert self.bytesConfigFileMetadataError.to_dict() == {}
            assert str(self.bytesConfigFileMetadataError) == "class not conform"

            setattr(self.bytesConfigFileMetadataError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileMetadataError.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileMetadataError.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileMetadataError.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileMetadataError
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

        for setTarget in (self.bytesConfigFileMetadataError.set_target_from_file, self.bytesConfigFileMetadataError.set_target_from_instance):
            self.bytesConfigFileMetadataError.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileMetadataError.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileMetadataError.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileMetadataError.targetConfigIsValid == True
            assert self.bytesConfigFileMetadataError.targetConfigFormat == "bytes"
            assert self.bytesConfigFileMetadataError.targetConfigIsComplete == True

            checksum = self.bytesConfigFileMetadataError.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileMetadataError.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileMetadataError()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileMetadataError(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileMetadataError, attrName, newValue)
            assert getattr(self.bytesConfigFileMetadataError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileMetadataError, attrName, badValue)

            assert getattr(self.bytesConfigFileMetadataError, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileMetadataError, attrName)
            assert getattr(self.bytesConfigFileMetadataError, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileMetadataError, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileMetadataError, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileMetadataError.check_attributes_conformity() == False
            assert self.bytesConfigFileMetadataError.to_dict() == {}
            assert str(self.bytesConfigFileMetadataError) == "class not conform"

            setattr(self.bytesConfigFileMetadataError, f"_{attrName}", goodValue)
            assert self.bytesConfigFileMetadataError.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileMetadataError.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileMetadataError.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileMetadataError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileMetadataError
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileMetadataError.to_dict()
        checksum = self.bytesConfigFileMetadataError.checksum

        assert self.bytesConfigFileMetadataError.update("not_a_dict") == False
        assert self.bytesConfigFileMetadataError.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileMetadataError.from_dict("not_a_dict") == False
        assert self.bytesConfigFileMetadataError.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileMetadataError.checksum == checksum

        with mock.patch.object(BytesFileMetadataError, "to_dict", return_value=False):
            assert self.bytesConfigFileMetadataError.to_dict() == {}
        with mock.patch.object(BytesFileMetadataError, "from_dict", return_value=False):
            assert self.bytesConfigFileMetadataError.from_dict(data) == False
        with mock.patch.object(BytesFileMetadataError, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileMetadataError.check_attributes_conformity() == False

        self.bytesConfigFileMetadataError.lock()
        assert self.bytesConfigFileMetadataError.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileMetadataError.from_dict(data) == False
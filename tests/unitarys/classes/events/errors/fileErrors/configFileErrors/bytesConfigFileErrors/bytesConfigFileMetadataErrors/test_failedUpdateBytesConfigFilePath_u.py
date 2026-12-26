"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFilePath import *

class Test_failedUpdateBytesConfigFilePath_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFilePath

            attribute:
                failedUpdateBytesConfigFilePath: class to test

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
        self.failedUpdateBytesConfigFilePath = FailedUpdateBytesConfigFilePath(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            event="failed update bytes config file path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFilePath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFilePath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFilePathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesConfigFilePath, FailedUpdateBytesConfigFilePath)
        assert isinstance(self.failedUpdateBytesConfigFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, Error)
        assert isinstance(self.failedUpdateBytesConfigFilePath, Event)
        assert isinstance(self.failedUpdateBytesConfigFilePath, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFilePath, Exception)

        assert self.failedUpdateBytesConfigFilePath.id == 1
        assert self.failedUpdateBytesConfigFilePath.metadataField == "filePath"
        assert self.failedUpdateBytesConfigFilePath.modifiedKeys == ["filePath"]
        assert self.failedUpdateBytesConfigFilePath.targetId == 42
        assert self.failedUpdateBytesConfigFilePath.eventType == "bytesConfigFileMetadataError"
        assert self.failedUpdateBytesConfigFilePath.event == "failed update bytes config file path"
        assert self.failedUpdateBytesConfigFilePath.eventCode == 500
        assert self.failedUpdateBytesConfigFilePath.classType == "FailedUpdateBytesConfigFilePath"
        assert self.failedUpdateBytesConfigFilePath.className == "FailedUpdateBytesConfigFilePath"
        assert self.failedUpdateBytesConfigFilePath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFilePath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "filePath"
        assert defaultErr.modifiedKeys == ["filePath"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileMetadataError"
        assert defaultErr.event == "failed update bytes config file path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFilePath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFilePath):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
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
            FailedUpdateBytesConfigFilePath(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFilePath.to_dict()
        createdError = FailedUpdateBytesConfigFilePath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "filePath"
        assert createdError.modifiedKeys == ["filePath"]
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFilePath.__init_from_dict__({"metadataField": "filePath"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFilePath.to_json()
        createdError = FailedUpdateBytesConfigFilePath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFilePath.__init_from_json__(json.dumps({"metadataField": "filePath"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFilePath.to_bytes()
        createdError = FailedUpdateBytesConfigFilePath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFilePath)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "filePath"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFilePath.__init_from_bytes__(json.dumps({"metadataField": "filePath"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesConfigFilePath.set_target_from_file, self.failedUpdateBytesConfigFilePath.set_target_from_instance):
            self.failedUpdateBytesConfigFilePath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFilePath.targetId == 55
            assert self.failedUpdateBytesConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFilePath.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFilePath.targetClassId == 12
            assert self.failedUpdateBytesConfigFilePath.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFilePath.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFilePath.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFilePath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesConfigFilePath.targetId == 55
            assert self.failedUpdateBytesConfigFilePath.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesConfigFilePath.lock()
        assert self.failedUpdateBytesConfigFilePath.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFilePath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFilePath.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFilePath.update({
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
        assert self.failedUpdateBytesConfigFilePath.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFilePath.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFilePath.targetFileSize == 88
        assert self.failedUpdateBytesConfigFilePath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFilePath.targetId == 43
        assert self.failedUpdateBytesConfigFilePath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFilePath(
            metadataField="filePath_identity",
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
            event="failed update bytes config file path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFilePath_identity",
            description="instance of failed update bytes config file path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file path error_identity",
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
                FailedUpdateBytesConfigFilePath.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFilePath.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFilePath.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesConfigFilePath, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, FileError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, FailedUpdateFilePath)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, FailedUpdateBytesFilePath)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, FailedUpdateConfigFilePath)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFilePath, BytesConfigFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFilePath.set_target_from_file, self.failedUpdateBytesConfigFilePath.set_target_from_instance):
            self.failedUpdateBytesConfigFilePath.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFilePath.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFilePath.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFilePath.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFilePath.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFilePath()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFilePath, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFilePath, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFilePath, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFilePath, attrName)
            assert getattr(self.failedUpdateBytesConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFilePath.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFilePath.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFilePath) == "class not conform"

            setattr(self.failedUpdateBytesConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFilePath.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFilePath.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFilePath.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFilePath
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

        for setTarget in (self.failedUpdateBytesConfigFilePath.set_target_from_file, self.failedUpdateBytesConfigFilePath.set_target_from_instance):
            self.failedUpdateBytesConfigFilePath.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFilePath.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFilePath.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFilePath.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFilePath.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFilePath.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFilePath.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFilePath.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFilePath()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFilePath(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFilePath, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFilePath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFilePath, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFilePath, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFilePath, attrName)
            assert getattr(self.failedUpdateBytesConfigFilePath, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFilePath, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFilePath, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFilePath.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFilePath.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFilePath) == "class not conform"

            setattr(self.failedUpdateBytesConfigFilePath, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFilePath.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFilePath.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFilePath.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFilePath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFilePath
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateBytesConfigFilePath.to_dict()
        checksum = self.failedUpdateBytesConfigFilePath.checksum

        assert self.failedUpdateBytesConfigFilePath.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFilePath.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFilePath.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFilePath.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFilePath.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFilePath, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFilePath.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFilePath, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFilePath.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFilePath, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFilePath.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFilePath.lock()
        assert self.failedUpdateBytesConfigFilePath.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFilePath.from_dict(data) == False
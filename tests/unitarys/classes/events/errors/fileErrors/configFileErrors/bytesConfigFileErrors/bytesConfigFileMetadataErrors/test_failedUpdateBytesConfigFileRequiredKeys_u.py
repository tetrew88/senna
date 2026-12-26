"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileRequiredKeys import *

class Test_failedUpdateBytesConfigFileRequiredKeys_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileRequiredKeys

            attribute:
                failedUpdateBytesConfigFileRequiredKeys: class to test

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
        self.failedUpdateBytesConfigFileRequiredKeys = FailedUpdateBytesConfigFileRequiredKeys(
            id=1,
            metadataField="configRequiredKeys",
            modifiedKeys=["configRequiredKeys"],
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
            event="failed update bytes config file required keys",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFileRequiredKeys",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFileRequiredKeys",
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
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, FailedUpdateBytesConfigFileRequiredKeys)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, Error)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, Event)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, Exception)

        assert self.failedUpdateBytesConfigFileRequiredKeys.id == 1
        assert self.failedUpdateBytesConfigFileRequiredKeys.metadataField == "configRequiredKeys"
        assert self.failedUpdateBytesConfigFileRequiredKeys.modifiedKeys == ["configRequiredKeys"]
        assert self.failedUpdateBytesConfigFileRequiredKeys.targetId == 42
        assert self.failedUpdateBytesConfigFileRequiredKeys.eventType == "bytesConfigFileMetadataError"
        assert self.failedUpdateBytesConfigFileRequiredKeys.event == "failed update bytes config file required keys"
        assert self.failedUpdateBytesConfigFileRequiredKeys.eventCode == 500
        assert self.failedUpdateBytesConfigFileRequiredKeys.classType == "FailedUpdateBytesConfigFileRequiredKeys"
        assert self.failedUpdateBytesConfigFileRequiredKeys.className == "FailedUpdateBytesConfigFileRequiredKeys"
        assert self.failedUpdateBytesConfigFileRequiredKeys.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFileRequiredKeys(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "configRequiredKeys"
        assert defaultErr.modifiedKeys == ["configRequiredKeys"]
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileMetadataError"
        assert defaultErr.event == "failed update bytes config file required keys"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFileRequiredKeys"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFileRequiredKeys):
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
            FailedUpdateBytesConfigFileRequiredKeys(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFileRequiredKeys.to_dict()
        createdError = FailedUpdateBytesConfigFileRequiredKeys.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFileRequiredKeys)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "configRequiredKeys"
        assert createdError.modifiedKeys == ["configRequiredKeys"]
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileRequiredKeys.__init_from_dict__({"metadataField": "configRequiredKeys"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFileRequiredKeys.to_json()
        createdError = FailedUpdateBytesConfigFileRequiredKeys.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFileRequiredKeys)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "configRequiredKeys"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileRequiredKeys.__init_from_json__(json.dumps({"metadataField": "configRequiredKeys"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFileRequiredKeys.to_bytes()
        createdError = FailedUpdateBytesConfigFileRequiredKeys.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFileRequiredKeys)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "configRequiredKeys"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileRequiredKeys.__init_from_bytes__(json.dumps({"metadataField": "configRequiredKeys"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_file, self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_instance):
            self.failedUpdateBytesConfigFileRequiredKeys.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetId == 55
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetClassId == 12
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetId == 55
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesConfigFileRequiredKeys.lock()
        assert self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFileRequiredKeys.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFileRequiredKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFileRequiredKeys.update({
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
        assert self.failedUpdateBytesConfigFileRequiredKeys.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileSize == 88
        assert self.failedUpdateBytesConfigFileRequiredKeys.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFileRequiredKeys.targetId == 43
        assert self.failedUpdateBytesConfigFileRequiredKeys.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFileRequiredKeys(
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
            event="failed update bytes config file required keys_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFilePath_identity",
            description="instance of failed update bytes config file required keys error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFilePath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file required keys error_identity",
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
                FailedUpdateBytesConfigFileRequiredKeys.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFileRequiredKeys.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFileRequiredKeys.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, FileError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, FailedUpdateConfigFileRequiredKeys)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileRequiredKeys, BytesConfigFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_file, self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_instance):
            self.failedUpdateBytesConfigFileRequiredKeys.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFileRequiredKeys.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileRequiredKeys()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName)
            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileRequiredKeys, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileRequiredKeys) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileRequiredKeys, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileRequiredKeys.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileRequiredKeys.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFileRequiredKeys.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFileRequiredKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileRequiredKeys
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

        for setTarget in (self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_file, self.failedUpdateBytesConfigFileRequiredKeys.set_target_from_instance):
            self.failedUpdateBytesConfigFileRequiredKeys.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFileRequiredKeys.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFileRequiredKeys.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileRequiredKeys()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileRequiredKeys(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileRequiredKeys, attrName)
            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileRequiredKeys, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileRequiredKeys, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileRequiredKeys.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileRequiredKeys) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileRequiredKeys, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileRequiredKeys.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileRequiredKeys.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFileRequiredKeys.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFileRequiredKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileRequiredKeys
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.failedUpdateBytesConfigFileRequiredKeys.to_dict()
        checksum = self.failedUpdateBytesConfigFileRequiredKeys.checksum

        assert self.failedUpdateBytesConfigFileRequiredKeys.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileRequiredKeys.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileRequiredKeys.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileRequiredKeys.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUpdateBytesConfigFileRequiredKeys.checksum == checksum

        with mock.patch.object(FailedUpdateConfigFileRequiredKeys, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileRequiredKeys.to_dict() == {}
        with mock.patch.object(FailedUpdateConfigFileRequiredKeys, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileRequiredKeys.from_dict(data) == False
        with mock.patch.object(FailedUpdateConfigFileRequiredKeys, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFileRequiredKeys.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFileRequiredKeys.lock()
        assert self.failedUpdateBytesConfigFileRequiredKeys.update({"targetBytesIsAnalyzed": False}) == False
        assert self.failedUpdateBytesConfigFileRequiredKeys.from_dict(data) == False
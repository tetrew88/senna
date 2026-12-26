"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileExtraData import *

class Test_failedUpdateBytesConfigFileExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileExtraData

            attribute:
                failedUpdateBytesConfigFileExtraData: class to test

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
        self.failedUpdateBytesConfigFileExtraData = FailedUpdateBytesConfigFileExtraData(
            id=1,
            metadataField="extraData",
            modifiedKeys=["zone", "sensorMode"],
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
            event="failed update bytes config file extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateBytesConfigFileExtraData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateBytesConfigFileExtraData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileExtraDataTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FailedUpdateBytesConfigFileExtraData)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ClassError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ClassEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, Error)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, Event)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, MainClass)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, Exception)

        assert self.failedUpdateBytesConfigFileExtraData.id == 1
        assert self.failedUpdateBytesConfigFileExtraData.metadataField == "extraData"
        assert self.failedUpdateBytesConfigFileExtraData.modifiedKeys == ["zone", "sensorMode"]
        assert self.failedUpdateBytesConfigFileExtraData.targetId == 42
        assert self.failedUpdateBytesConfigFileExtraData.eventType == "bytesConfigFileMetadataError"
        assert self.failedUpdateBytesConfigFileExtraData.event == "failed update bytes config file extra data"
        assert self.failedUpdateBytesConfigFileExtraData.eventCode == 500
        assert self.failedUpdateBytesConfigFileExtraData.classType == "FailedUpdateBytesConfigFileExtraData"
        assert self.failedUpdateBytesConfigFileExtraData.className == "FailedUpdateBytesConfigFileExtraData"
        assert self.failedUpdateBytesConfigFileExtraData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateBytesConfigFileExtraData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "extraData"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileMetadataError"
        assert defaultErr.event == "failed update bytes config file extra data"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateBytesConfigFileExtraData"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateBytesConfigFileExtraData):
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
            FailedUpdateBytesConfigFileExtraData(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateBytesConfigFileExtraData.to_dict()
        createdError = FailedUpdateBytesConfigFileExtraData.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateBytesConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "extraData"
        assert createdError.modifiedKeys == ["zone", "sensorMode"]
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileExtraData.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateBytesConfigFileExtraData.to_json()
        createdError = FailedUpdateBytesConfigFileExtraData.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateBytesConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileExtraData.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateBytesConfigFileExtraData.to_bytes()
        createdError = FailedUpdateBytesConfigFileExtraData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateBytesConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "bytesConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateBytesConfigFileExtraData.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateBytesConfigFileExtraData.set_target_from_file, self.failedUpdateBytesConfigFileExtraData.set_target_from_instance):
            self.failedUpdateBytesConfigFileExtraData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileExtraData.targetId == 55
            assert self.failedUpdateBytesConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileExtraData.targetClassName == "CustomFile"
            assert self.failedUpdateBytesConfigFileExtraData.targetClassId == 12
            assert self.failedUpdateBytesConfigFileExtraData.targetClassCode == 0x120
            assert self.failedUpdateBytesConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileExtraData.targetFileName == sourceFile.fileName
            assert self.failedUpdateBytesConfigFileExtraData.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateBytesConfigFileExtraData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateBytesConfigFileExtraData.targetId == 55
            assert self.failedUpdateBytesConfigFileExtraData.targetFileSize == sourceFile.fileSize

        self.failedUpdateBytesConfigFileExtraData.lock()
        assert self.failedUpdateBytesConfigFileExtraData.set_target_from_file(sourceFile) == False
        assert self.failedUpdateBytesConfigFileExtraData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateBytesConfigFileExtraData.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateBytesConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateBytesConfigFileExtraData.update({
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
        assert self.failedUpdateBytesConfigFileExtraData.targetFilePath == "data/updated.bin"
        assert self.failedUpdateBytesConfigFileExtraData.targetFileName == "updated.bin"
        assert self.failedUpdateBytesConfigFileExtraData.targetFileSize == 88
        assert self.failedUpdateBytesConfigFileExtraData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateBytesConfigFileExtraData.targetId == 43
        assert self.failedUpdateBytesConfigFileExtraData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateBytesConfigFileExtraData(
            metadataField="extraData_identity",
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
            event="failed update bytes config file extra data_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileExtraData_identity",
            description="instance of failed update bytes config file extra data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileExtraData_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update bytes config file extra data error_identity",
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
                FailedUpdateBytesConfigFileExtraData.__init_from_dict__(instance.to_dict()),
                FailedUpdateBytesConfigFileExtraData.__init_from_json__(instance.to_json()),
                FailedUpdateBytesConfigFileExtraData.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FileError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FailedUpdateFileExtraData)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesFileError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FailedUpdateBytesFileExtraData)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, FailedUpdateConfigFileExtraData)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesConfigFileEvent)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesConfigFileError)
        assert isinstance(self.failedUpdateBytesConfigFileExtraData, BytesConfigFileMetadataError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedUpdateBytesConfigFileExtraData.set_target_from_file, self.failedUpdateBytesConfigFileExtraData.set_target_from_instance):
            self.failedUpdateBytesConfigFileExtraData.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileExtraData.targetBytesIsAnalyzed == True
            assert self.failedUpdateBytesConfigFileExtraData.targetBytesFormat == "png"
            assert self.failedUpdateBytesConfigFileExtraData.targetBytesIsBinary == True

            checksum = self.failedUpdateBytesConfigFileExtraData.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileExtraData.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileExtraData()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileExtraData, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileExtraData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileExtraData, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileExtraData, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileExtraData, attrName)
            assert getattr(self.failedUpdateBytesConfigFileExtraData, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileExtraData, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileExtraData, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileExtraData.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileExtraData.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileExtraData) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileExtraData, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileExtraData.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileExtraData.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedUpdateBytesConfigFileExtraData.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedUpdateBytesConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileExtraData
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

        for setTarget in (self.failedUpdateBytesConfigFileExtraData.set_target_from_file, self.failedUpdateBytesConfigFileExtraData.set_target_from_instance):
            self.failedUpdateBytesConfigFileExtraData.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateBytesConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateBytesConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateBytesConfigFileExtraData.targetConfigIsValid == True
            assert self.failedUpdateBytesConfigFileExtraData.targetConfigFormat == "bytes"
            assert self.failedUpdateBytesConfigFileExtraData.targetConfigIsComplete == True

            checksum = self.failedUpdateBytesConfigFileExtraData.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateBytesConfigFileExtraData.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateBytesConfigFileExtraData()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateBytesConfigFileExtraData(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateBytesConfigFileExtraData, attrName, newValue)
            assert getattr(self.failedUpdateBytesConfigFileExtraData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateBytesConfigFileExtraData, attrName, badValue)

            assert getattr(self.failedUpdateBytesConfigFileExtraData, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateBytesConfigFileExtraData, attrName)
            assert getattr(self.failedUpdateBytesConfigFileExtraData, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateBytesConfigFileExtraData, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateBytesConfigFileExtraData, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateBytesConfigFileExtraData.check_attributes_conformity() == False
            assert self.failedUpdateBytesConfigFileExtraData.to_dict() == {}
            assert str(self.failedUpdateBytesConfigFileExtraData) == "class not conform"

            setattr(self.failedUpdateBytesConfigFileExtraData, f"_{attrName}", goodValue)
            assert self.failedUpdateBytesConfigFileExtraData.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateBytesConfigFileExtraData.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateBytesConfigFileExtraData.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateBytesConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateBytesConfigFileExtraData
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateBytesConfigFileExtraData.to_dict()
        checksum = self.failedUpdateBytesConfigFileExtraData.checksum

        assert self.failedUpdateBytesConfigFileExtraData.update("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateBytesConfigFileExtraData.from_dict("not_a_dict") == False
        assert self.failedUpdateBytesConfigFileExtraData.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileExtraData.checksum == checksum

        with mock.patch.object(FailedUpdateBytesFileExtraData, "to_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileExtraData.to_dict() == {}
        with mock.patch.object(FailedUpdateBytesFileExtraData, "from_dict", return_value=False):
            assert self.failedUpdateBytesConfigFileExtraData.from_dict(data) == False
        with mock.patch.object(FailedUpdateBytesFileExtraData, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateBytesConfigFileExtraData.check_attributes_conformity() == False

        self.failedUpdateBytesConfigFileExtraData.lock()
        assert self.failedUpdateBytesConfigFileExtraData.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateBytesConfigFileExtraData.from_dict(data) == False
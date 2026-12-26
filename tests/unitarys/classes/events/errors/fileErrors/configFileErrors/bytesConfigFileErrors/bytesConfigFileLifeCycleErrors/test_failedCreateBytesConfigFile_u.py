"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCreateBytesConfigFile import *

class Test_failedCreateBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedCreateBytesConfigFile

            attribute:
                failedCreateBytesConfigFile: class to test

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
        self.failedCreateBytesConfigFile = FailedCreateBytesConfigFile(
            id=1,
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
            eventType="bytesConfigFileLifeCycleError",
            event="failed create bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCreateBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCreateBytesConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCreateFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCreateBytesConfigFile, FailedCreateBytesConfigFile)
        assert isinstance(self.failedCreateBytesConfigFile, FileLifeCycleError)
        assert isinstance(self.failedCreateBytesConfigFile, ClassLifeCycleError)
        assert isinstance(self.failedCreateBytesConfigFile, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateBytesConfigFile, ClassError)
        assert isinstance(self.failedCreateBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedCreateBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedCreateBytesConfigFile, ClassEvent)
        assert isinstance(self.failedCreateBytesConfigFile, Error)
        assert isinstance(self.failedCreateBytesConfigFile, Event)
        assert isinstance(self.failedCreateBytesConfigFile, MainClass)
        assert isinstance(self.failedCreateBytesConfigFile, Exception)

        assert self.failedCreateBytesConfigFile.id == 1
        assert self.failedCreateBytesConfigFile.targetId == 42
        assert self.failedCreateBytesConfigFile.eventType == "bytesConfigFileLifeCycleError"
        assert self.failedCreateBytesConfigFile.event == "failed create bytes config file"
        assert self.failedCreateBytesConfigFile.eventCode == 500
        assert self.failedCreateBytesConfigFile.classType == "FailedCreateBytesConfigFile"
        assert self.failedCreateBytesConfigFile.className == "FailedCreateBytesConfigFile"
        assert self.failedCreateBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCreateBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileLifeCycleError"
        assert defaultErr.event == "failed create bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCreateBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCreateBytesConfigFile):
            raise defaultErr
        with self.assertRaises(FileLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleError):
            raise defaultErr
        with self.assertRaises(ClassLifeCycleEvent):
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
            FailedCreateBytesConfigFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCreateBytesConfigFile.to_dict()
        createdError = FailedCreateBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCreateBytesConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateBytesConfigFile.__init_from_dict__({"targetId": 42})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCreateBytesConfigFile.to_json()
        createdError = FailedCreateBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCreateBytesConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateBytesConfigFile.__init_from_json__(json.dumps({"targetId": 42}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCreateBytesConfigFile.to_bytes()
        createdError = FailedCreateBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCreateBytesConfigFile)
        assert isinstance(createdError, FileLifeCycleError)
        assert createdError.targetId == 42
        assert createdError.eventType == "bytesConfigFileLifeCycleError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateBytesConfigFile.__init_from_bytes__(json.dumps({"targetId": 42}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCreateBytesConfigFile.set_target_from_file, self.failedCreateBytesConfigFile.set_target_from_instance):
            self.failedCreateBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCreateBytesConfigFile.targetId == 55
            assert self.failedCreateBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCreateBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedCreateBytesConfigFile.targetClassId == 12
            assert self.failedCreateBytesConfigFile.targetClassCode == 0x120
            assert self.failedCreateBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCreateBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedCreateBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedCreateBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCreateBytesConfigFile.targetId == 55
            assert self.failedCreateBytesConfigFile.targetFileSize == sourceFile.fileSize

        self.failedCreateBytesConfigFile.lock()
        assert self.failedCreateBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedCreateBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCreateBytesConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCreateBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCreateBytesConfigFile.update({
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
        assert self.failedCreateBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedCreateBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedCreateBytesConfigFile.targetFileSize == 88
        assert self.failedCreateBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCreateBytesConfigFile.targetId == 43
        assert self.failedCreateBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCreateBytesConfigFile(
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
            eventType="fileLifeCycleError_identity",
            event="failed create file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCreateFile_identity",
            description="instance of failed create bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCreateFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed create bytes config file error_identity",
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
                FailedCreateBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedCreateBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedCreateBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCreateBytesConfigFile, FileEvent)
        assert isinstance(self.failedCreateBytesConfigFile, FileError)
        assert isinstance(self.failedCreateBytesConfigFile, FileLifeCycleError)
        assert isinstance(self.failedCreateBytesConfigFile, FailedCreateFile)
        assert isinstance(self.failedCreateBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedCreateBytesConfigFile, BytesFileError)
        assert isinstance(self.failedCreateBytesConfigFile, BytesFileLifeCycleError)
        assert isinstance(self.failedCreateBytesConfigFile, FailedCreateBytesFile)
        assert isinstance(self.failedCreateBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedCreateBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedCreateBytesConfigFile, ConfigFileLifeCycleError)
        assert isinstance(self.failedCreateBytesConfigFile, FailedCreateConfigFile)
        assert isinstance(self.failedCreateBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedCreateBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedCreateBytesConfigFile, BytesConfigFileLifeCycleError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCreateBytesConfigFile.set_target_from_file, self.failedCreateBytesConfigFile.set_target_from_instance):
            self.failedCreateBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCreateBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCreateBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCreateBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedCreateBytesConfigFile.targetBytesFormat == "png"
            assert self.failedCreateBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedCreateBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCreateBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCreateBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCreateBytesConfigFile, attrName, newValue)
            assert getattr(self.failedCreateBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateBytesConfigFile, attrName, badValue)

            assert getattr(self.failedCreateBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCreateBytesConfigFile, attrName)
            assert getattr(self.failedCreateBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCreateBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCreateBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCreateBytesConfigFile.check_attributes_conformity() == False
            assert self.failedCreateBytesConfigFile.to_dict() == {}
            assert str(self.failedCreateBytesConfigFile) == "class not conform"

            setattr(self.failedCreateBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedCreateBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCreateBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCreateBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCreateBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCreateBytesConfigFile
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

        for setTarget in (self.failedCreateBytesConfigFile.set_target_from_file, self.failedCreateBytesConfigFile.set_target_from_instance):
            self.failedCreateBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedCreateBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedCreateBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedCreateBytesConfigFile.targetConfigIsValid == True
            assert self.failedCreateBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedCreateBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedCreateBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedCreateBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedCreateBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedCreateBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedCreateBytesConfigFile, attrName, newValue)
            assert getattr(self.failedCreateBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateBytesConfigFile, attrName, badValue)

            assert getattr(self.failedCreateBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCreateBytesConfigFile, attrName)
            assert getattr(self.failedCreateBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedCreateBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedCreateBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedCreateBytesConfigFile.check_attributes_conformity() == False
            assert self.failedCreateBytesConfigFile.to_dict() == {}
            assert str(self.failedCreateBytesConfigFile) == "class not conform"

            setattr(self.failedCreateBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedCreateBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedCreateBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedCreateBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedCreateBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCreateBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedCreateBytesConfigFile.to_dict()
        checksum = self.failedCreateBytesConfigFile.checksum

        assert self.failedCreateBytesConfigFile.update("not_a_dict") == False
        assert self.failedCreateBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedCreateBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedCreateBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedCreateBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedCreateBytesFile, "to_dict", return_value=False):
            assert self.failedCreateBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedCreateBytesFile, "from_dict", return_value=False):
            assert self.failedCreateBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedCreateBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedCreateBytesConfigFile.check_attributes_conformity() == False

        self.failedCreateBytesConfigFile.lock()
        assert self.failedCreateBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedCreateBytesConfigFile.from_dict(data) == False
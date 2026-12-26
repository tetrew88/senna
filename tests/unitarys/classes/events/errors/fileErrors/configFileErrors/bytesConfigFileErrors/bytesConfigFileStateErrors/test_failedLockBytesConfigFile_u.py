"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedLockBytesConfigFile import *

class Test_failedLockBytesConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedLockBytesConfigFile

            attribute:
                failedLockBytesConfigFile: class to test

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
        self.failedLockBytesConfigFile = FailedLockBytesConfigFile(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="bytesConfigFileStateError",
            event="failed lock bytes config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedLockBytesConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedLockBytesConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedLockFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedLockBytesConfigFile, FailedLockBytesConfigFile)
        assert isinstance(self.failedLockBytesConfigFile, FileStateError)
        assert isinstance(self.failedLockBytesConfigFile, ClassStateError)
        assert isinstance(self.failedLockBytesConfigFile, ClassStateEvent)
        assert isinstance(self.failedLockBytesConfigFile, ClassError)
        assert isinstance(self.failedLockBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedLockBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedLockBytesConfigFile, ClassEvent)
        assert isinstance(self.failedLockBytesConfigFile, Error)
        assert isinstance(self.failedLockBytesConfigFile, Event)
        assert isinstance(self.failedLockBytesConfigFile, MainClass)
        assert isinstance(self.failedLockBytesConfigFile, Exception)

        assert self.failedLockBytesConfigFile.id == 1
        assert self.failedLockBytesConfigFile.stateName == "readOnly"
        assert self.failedLockBytesConfigFile.oldState == "False"
        assert self.failedLockBytesConfigFile.newState == "True"
        assert self.failedLockBytesConfigFile.targetId == 42
        assert self.failedLockBytesConfigFile.eventType == "bytesConfigFileStateError"
        assert self.failedLockBytesConfigFile.event == "failed lock bytes config file"
        assert self.failedLockBytesConfigFile.eventCode == 500
        assert self.failedLockBytesConfigFile.classType == "FailedLockBytesConfigFile"
        assert self.failedLockBytesConfigFile.className == "FailedLockBytesConfigFile"
        assert self.failedLockBytesConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedLockBytesConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "readOnly"
        assert defaultErr.oldState == "False"
        assert defaultErr.newState == "True"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesConfigFileStateError"
        assert defaultErr.event == "failed lock bytes config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedLockBytesConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedLockBytesConfigFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedLockBytesConfigFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(newState=123)
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedLockBytesConfigFile.to_dict()
        createdError = FailedLockBytesConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedLockBytesConfigFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, BytesConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "readOnly"
        assert createdError.oldState == "False"
        assert createdError.newState == "True"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockBytesConfigFile.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedLockBytesConfigFile.to_json()
        createdError = FailedLockBytesConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedLockBytesConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockBytesConfigFile.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedLockBytesConfigFile.to_bytes()
        createdError = FailedLockBytesConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedLockBytesConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "readOnly"
        assert createdError.eventType == "bytesConfigFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockBytesConfigFile.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedLockBytesConfigFile.set_target_from_file, self.failedLockBytesConfigFile.set_target_from_instance):
            self.failedLockBytesConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedLockBytesConfigFile.targetId == 55
            assert self.failedLockBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockBytesConfigFile.targetClassName == "CustomFile"
            assert self.failedLockBytesConfigFile.targetClassId == 12
            assert self.failedLockBytesConfigFile.targetClassCode == 0x120
            assert self.failedLockBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLockBytesConfigFile.targetFileName == sourceFile.fileName
            assert self.failedLockBytesConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedLockBytesConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedLockBytesConfigFile.targetId == 55
            assert self.failedLockBytesConfigFile.targetFileSize == sourceFile.fileSize

        self.failedLockBytesConfigFile.lock()
        assert self.failedLockBytesConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedLockBytesConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedLockBytesConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedLockBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedLockBytesConfigFile.update({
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
        assert self.failedLockBytesConfigFile.targetFilePath == "data/updated.bin"
        assert self.failedLockBytesConfigFile.targetFileName == "updated.bin"
        assert self.failedLockBytesConfigFile.targetFileSize == 88
        assert self.failedLockBytesConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedLockBytesConfigFile.targetId == 43
        assert self.failedLockBytesConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedLockBytesConfigFile(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateError_identity",
            event="failed lock file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedLockFile_identity",
            description="instance of failed lock bytes config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedLockFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed lock bytes config file error_identity",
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
                FailedLockBytesConfigFile.__init_from_dict__(instance.to_dict()),
                FailedLockBytesConfigFile.__init_from_json__(instance.to_json()),
                FailedLockBytesConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedLockBytesConfigFile, FileEvent)
        assert isinstance(self.failedLockBytesConfigFile, FileError)
        assert isinstance(self.failedLockBytesConfigFile, FileStateError)
        assert isinstance(self.failedLockBytesConfigFile, FailedLockFile)
        assert isinstance(self.failedLockBytesConfigFile, BytesFileEvent)
        assert isinstance(self.failedLockBytesConfigFile, BytesFileError)
        assert isinstance(self.failedLockBytesConfigFile, BytesFileStateError)
        assert isinstance(self.failedLockBytesConfigFile, FailedLockBytesFile)
        assert isinstance(self.failedLockBytesConfigFile, ConfigFileEvent)
        assert isinstance(self.failedLockBytesConfigFile, ConfigFileError)
        assert isinstance(self.failedLockBytesConfigFile, ConfigFileStateError)
        assert isinstance(self.failedLockBytesConfigFile, FailedLockConfigFile)
        assert isinstance(self.failedLockBytesConfigFile, BytesConfigFileEvent)
        assert isinstance(self.failedLockBytesConfigFile, BytesConfigFileError)
        assert isinstance(self.failedLockBytesConfigFile, BytesConfigFileStateError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedLockBytesConfigFile.set_target_from_file, self.failedLockBytesConfigFile.set_target_from_instance):
            self.failedLockBytesConfigFile.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedLockBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLockBytesConfigFile.targetBytesIsAnalyzed == True
            assert self.failedLockBytesConfigFile.targetBytesFormat == "png"
            assert self.failedLockBytesConfigFile.targetBytesIsBinary == True

            checksum = self.failedLockBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockBytesConfigFile.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedLockBytesConfigFile()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedLockBytesConfigFile, attrName, newValue)
            assert getattr(self.failedLockBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockBytesConfigFile, attrName, badValue)

            assert getattr(self.failedLockBytesConfigFile, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLockBytesConfigFile, attrName)
            assert getattr(self.failedLockBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockBytesConfigFile.check_attributes_conformity() == False
            assert self.failedLockBytesConfigFile.to_dict() == {}
            assert str(self.failedLockBytesConfigFile) == "class not conform"

            setattr(self.failedLockBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedLockBytesConfigFile.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedLockBytesConfigFile.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedLockBytesConfigFile.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedLockBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockBytesConfigFile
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

        for setTarget in (self.failedLockBytesConfigFile.set_target_from_file, self.failedLockBytesConfigFile.set_target_from_instance):
            self.failedLockBytesConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedLockBytesConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedLockBytesConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedLockBytesConfigFile.targetConfigIsValid == True
            assert self.failedLockBytesConfigFile.targetConfigFormat == "bytes"
            assert self.failedLockBytesConfigFile.targetConfigIsComplete == True

            checksum = self.failedLockBytesConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedLockBytesConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedLockBytesConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedLockBytesConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedLockBytesConfigFile, attrName, newValue)
            assert getattr(self.failedLockBytesConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockBytesConfigFile, attrName, badValue)

            assert getattr(self.failedLockBytesConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedLockBytesConfigFile, attrName)
            assert getattr(self.failedLockBytesConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedLockBytesConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedLockBytesConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedLockBytesConfigFile.check_attributes_conformity() == False
            assert self.failedLockBytesConfigFile.to_dict() == {}
            assert str(self.failedLockBytesConfigFile) == "class not conform"

            setattr(self.failedLockBytesConfigFile, f"_{attrName}", goodValue)
            assert self.failedLockBytesConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedLockBytesConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedLockBytesConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedLockBytesConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedLockBytesConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedLockBytesConfigFile.to_dict()
        checksum = self.failedLockBytesConfigFile.checksum

        assert self.failedLockBytesConfigFile.update("not_a_dict") == False
        assert self.failedLockBytesConfigFile.update({"unknownKey": 1}) == False
        assert self.failedLockBytesConfigFile.from_dict("not_a_dict") == False
        assert self.failedLockBytesConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedLockBytesConfigFile.checksum == checksum

        with mock.patch.object(FailedLockBytesFile, "to_dict", return_value=False):
            assert self.failedLockBytesConfigFile.to_dict() == {}
        with mock.patch.object(FailedLockBytesFile, "from_dict", return_value=False):
            assert self.failedLockBytesConfigFile.from_dict(data) == False
        with mock.patch.object(FailedLockBytesFile, "check_attributes_conformity", return_value=False):
            assert self.failedLockBytesConfigFile.check_attributes_conformity() == False

        self.failedLockBytesConfigFile.lock()
        assert self.failedLockBytesConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedLockBytesConfigFile.from_dict(data) == False
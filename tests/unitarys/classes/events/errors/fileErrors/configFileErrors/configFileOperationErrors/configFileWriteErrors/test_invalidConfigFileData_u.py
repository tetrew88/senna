"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.invalidConfigFileData import *

class Test_invalidConfigFileData_u(unittest.TestCase):
    """
        testing class of the InvalidConfigFileData

            attribute:
                invalidConfigFileData: class to test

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
        self.invalidConfigFileData = InvalidConfigFileData(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileWriteError",
            event="invalid config file data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidConfigFileData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidConfigFileData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidConfigFileData, InvalidConfigFileData)
        assert isinstance(self.invalidConfigFileData, ConfigFileWriteError)
        assert isinstance(self.invalidConfigFileData, FileWriteEvent)
        assert isinstance(self.invalidConfigFileData, FileOperationError)
        assert isinstance(self.invalidConfigFileData, FileOperationEvent)
        assert isinstance(self.invalidConfigFileData, ConfigFileError)
        assert isinstance(self.invalidConfigFileData, ConfigFileEvent)
        assert isinstance(self.invalidConfigFileData, ClassError)
        assert isinstance(self.invalidConfigFileData, ClassEvent)
        assert isinstance(self.invalidConfigFileData, Error)
        assert isinstance(self.invalidConfigFileData, Event)
        assert isinstance(self.invalidConfigFileData, MainClass)
        assert isinstance(self.invalidConfigFileData, Exception)

        assert self.invalidConfigFileData.id == 1
        assert self.invalidConfigFileData.targetFilePath == "data/report.toml"
        assert self.invalidConfigFileData.fileAction == "write"
        assert self.invalidConfigFileData.targetId == 42
        assert self.invalidConfigFileData.eventType == "configFileWriteError"
        assert self.invalidConfigFileData.event == "invalid config file data"
        assert self.invalidConfigFileData.eventCode == 422
        assert self.invalidConfigFileData.classType == "InvalidConfigFileData"
        assert self.invalidConfigFileData.className == "InvalidConfigFileData"
        assert self.invalidConfigFileData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidConfigFileData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileWriteError"
        assert defaultErr.event == "invalid config file data"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidConfigFileData"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidConfigFileData):
            raise defaultErr
        with self.assertRaises(ConfigFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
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
            InvalidConfigFileData(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidConfigFileData(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidConfigFileData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidConfigFileData.to_dict()
        createdError = InvalidConfigFileData.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidConfigFileData)
        assert isinstance(createdError, ConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.fileAction == "write"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidConfigFileData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidConfigFileData.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidConfigFileData.to_json()
        createdError = InvalidConfigFileData.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidConfigFileData)
        assert isinstance(createdError, ConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidConfigFileData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidConfigFileData.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidConfigFileData.to_bytes()
        createdError = InvalidConfigFileData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidConfigFileData)
        assert isinstance(createdError, ConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, ConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.toml"
        assert createdError.eventType == "configFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidConfigFileData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidConfigFileData.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidConfigFileData.set_target_from_file, self.invalidConfigFileData.set_target_from_instance):
            self.invalidConfigFileData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidConfigFileData.targetId == 55
            assert self.invalidConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidConfigFileData.targetClassName == "CustomFile"
            assert self.invalidConfigFileData.targetClassId == 12
            assert self.invalidConfigFileData.targetClassCode == 0x120
            assert self.invalidConfigFileData.targetFileSize == sourceFile.fileSize
            assert self.invalidConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidConfigFileData.targetFileName == sourceFile.fileName
            assert self.invalidConfigFileData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidConfigFileData.lock()
        assert self.invalidConfigFileData.set_target_from_file(sourceFile) == False
        assert self.invalidConfigFileData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidConfigFileData.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidConfigFileData.update({
            "targetFileSize": 88,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidConfigFileData.targetFileSize == 88
        assert self.invalidConfigFileData.targetFilePath == "data/updated.toml"
        assert self.invalidConfigFileData.targetFileName == "updated.toml"
        assert self.invalidConfigFileData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidConfigFileData.targetId == 43
        assert self.invalidConfigFileData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidConfigFileData(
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
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of invalid config file data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid config file data error_identity",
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
                InvalidConfigFileData.__init_from_dict__(instance.to_dict()),
                InvalidConfigFileData.__init_from_json__(instance.to_json()),
                InvalidConfigFileData.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.invalidConfigFileData, FileEvent)
        assert isinstance(self.invalidConfigFileData, FileError)
        assert isinstance(self.invalidConfigFileData, FileOperationEvent)
        assert isinstance(self.invalidConfigFileData, FileOperationError)
        assert isinstance(self.invalidConfigFileData, FileWriteEvent)
        assert isinstance(self.invalidConfigFileData, FileWriteError)
        assert isinstance(self.invalidConfigFileData, ConfigFileEvent)
        assert isinstance(self.invalidConfigFileData, ConfigFileError)
        assert isinstance(self.invalidConfigFileData, ConfigFileOperationError)
        assert isinstance(self.invalidConfigFileData, ConfigFileWriteError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.invalidConfigFileData.set_target_from_file, self.invalidConfigFileData.set_target_from_instance):
            self.invalidConfigFileData.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.invalidConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidConfigFileData.targetConfigIsValid == True
            assert self.invalidConfigFileData.targetConfigFormat == "toml"
            assert self.invalidConfigFileData.targetConfigIsComplete == True

            checksum = self.invalidConfigFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidConfigFileData.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = InvalidConfigFileData()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            InvalidConfigFileData(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidConfigFileData(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            InvalidConfigFileData(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.invalidConfigFileData, attrName, newValue)
            assert getattr(self.invalidConfigFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidConfigFileData, attrName, badValue)

            assert getattr(self.invalidConfigFileData, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidConfigFileData, attrName)
            assert getattr(self.invalidConfigFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidConfigFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidConfigFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidConfigFileData.check_attributes_conformity() == False
            assert self.invalidConfigFileData.to_dict() == {}
            assert str(self.invalidConfigFileData) == "class not conform"

            setattr(self.invalidConfigFileData, f"_{attrName}", goodValue)
            assert self.invalidConfigFileData.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.invalidConfigFileData.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.invalidConfigFileData.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = InvalidConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidConfigFileData
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)
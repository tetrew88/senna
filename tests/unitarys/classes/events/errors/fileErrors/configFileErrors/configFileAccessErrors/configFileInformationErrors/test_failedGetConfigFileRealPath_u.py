"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileRealPath import *

class Test_failedGetConfigFileRealPath_u(unittest.TestCase):
    """
        testing class of the FailedGetConfigFileRealPath

            attribute:
                failedGetConfigFileRealPath: class to test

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
        self.failedGetConfigFileRealPath = FailedGetConfigFileRealPath(
            id=1,
            accessorName="testAccessor",
            accessType="get",
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileInformationError",
            event="failed get config file real path",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetConfigFileRealPath",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetConfigFileRealPath",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileRealPathTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetConfigFileRealPath, FailedGetConfigFileRealPath)
        assert isinstance(self.failedGetConfigFileRealPath, FileInformationError)
        assert isinstance(self.failedGetConfigFileRealPath, FileAccessError)
        assert isinstance(self.failedGetConfigFileRealPath, ClassAccessError)
        assert isinstance(self.failedGetConfigFileRealPath, ClassAccessEvent)
        assert isinstance(self.failedGetConfigFileRealPath, ClassError)
        assert isinstance(self.failedGetConfigFileRealPath, ConfigFileError)
        assert isinstance(self.failedGetConfigFileRealPath, ConfigFileEvent)
        assert isinstance(self.failedGetConfigFileRealPath, ClassEvent)
        assert isinstance(self.failedGetConfigFileRealPath, Error)
        assert isinstance(self.failedGetConfigFileRealPath, Event)
        assert isinstance(self.failedGetConfigFileRealPath, MainClass)
        assert isinstance(self.failedGetConfigFileRealPath, Exception)

        assert self.failedGetConfigFileRealPath.id == 1
        assert self.failedGetConfigFileRealPath.accessorName == "testAccessor"
        assert self.failedGetConfigFileRealPath.accessType == "get"
        assert self.failedGetConfigFileRealPath.targetId == 42
        assert self.failedGetConfigFileRealPath.eventType == "configFileInformationError"
        assert self.failedGetConfigFileRealPath.event == "failed get config file real path"
        assert self.failedGetConfigFileRealPath.eventCode == 500
        assert self.failedGetConfigFileRealPath.classType == "FailedGetConfigFileRealPath"
        assert self.failedGetConfigFileRealPath.className == "FailedGetConfigFileRealPath"
        assert self.failedGetConfigFileRealPath.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetConfigFileRealPath(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "failed get config file real path"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetConfigFileRealPath"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetConfigFileRealPath):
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
        with self.assertRaises(ConfigFileError):
            raise defaultErr
        with self.assertRaises(ConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetConfigFileRealPath.to_dict()
        createdError = FailedGetConfigFileRealPath.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetConfigFileRealPath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testAccessor"
        assert createdError.accessType == "get"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileRealPath.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetConfigFileRealPath.to_json()
        createdError = FailedGetConfigFileRealPath.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetConfigFileRealPath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileRealPath.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetConfigFileRealPath.to_bytes()
        createdError = FailedGetConfigFileRealPath.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetConfigFileRealPath)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileRealPath.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetConfigFileRealPath.set_target_from_file, self.failedGetConfigFileRealPath.set_target_from_instance):
            self.failedGetConfigFileRealPath.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetConfigFileRealPath.targetId == 55
            assert self.failedGetConfigFileRealPath.targetClassUuid == sourceFile.uuid
            assert self.failedGetConfigFileRealPath.targetClassName == "CustomFile"
            assert self.failedGetConfigFileRealPath.targetClassId == 12
            assert self.failedGetConfigFileRealPath.targetClassCode == 0x120
            assert self.failedGetConfigFileRealPath.targetFilePath == sourceFile.filePath
            assert self.failedGetConfigFileRealPath.targetFileName == sourceFile.fileName
            assert self.failedGetConfigFileRealPath.targetFileSize == sourceFile.fileSize
            assert self.failedGetConfigFileRealPath.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetConfigFileRealPath.targetId == 55
            assert self.failedGetConfigFileRealPath.targetFileSize == sourceFile.fileSize

        self.failedGetConfigFileRealPath.lock()
        assert self.failedGetConfigFileRealPath.set_target_from_file(sourceFile) == False
        assert self.failedGetConfigFileRealPath.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetConfigFileRealPath.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetConfigFileRealPath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetConfigFileRealPath.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedGetConfigFileRealPath.targetFilePath == "data/updated.toml"
        assert self.failedGetConfigFileRealPath.targetFileName == "updated.toml"
        assert self.failedGetConfigFileRealPath.targetFileSize == 88
        assert self.failedGetConfigFileRealPath.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetConfigFileRealPath.targetId == 43
        assert self.failedGetConfigFileRealPath.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetConfigFileRealPath(
            accessorName="_identity",
            accessType="get_identity",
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
            event="failed get config file real path_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileRealPath_identity",
            description="instance of failed get config file real path error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileRealPath_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get config file real path error_identity",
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
                FailedGetConfigFileRealPath.__init_from_dict__(instance.to_dict()),
                FailedGetConfigFileRealPath.__init_from_json__(instance.to_json()),
                FailedGetConfigFileRealPath.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetConfigFileRealPath, FileEvent)
        assert isinstance(self.failedGetConfigFileRealPath, FileError)
        assert isinstance(self.failedGetConfigFileRealPath, FileAccessError)
        assert isinstance(self.failedGetConfigFileRealPath, FileInformationError)
        assert isinstance(self.failedGetConfigFileRealPath, FailedGetFileRealPath)
        assert isinstance(self.failedGetConfigFileRealPath, ConfigFileEvent)
        assert isinstance(self.failedGetConfigFileRealPath, ConfigFileError)
        assert isinstance(self.failedGetConfigFileRealPath, ConfigFileAccessError)
        assert isinstance(self.failedGetConfigFileRealPath, ConfigFileInformationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetConfigFileRealPath.set_target_from_file, self.failedGetConfigFileRealPath.set_target_from_instance):
            self.failedGetConfigFileRealPath.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetConfigFileRealPath.targetClassUuid == sourceFile.uuid
            assert self.failedGetConfigFileRealPath.targetFilePath == sourceFile.filePath
            assert self.failedGetConfigFileRealPath.targetConfigIsValid == True
            assert self.failedGetConfigFileRealPath.targetConfigFormat == "toml"
            assert self.failedGetConfigFileRealPath.targetConfigIsComplete == True

            checksum = self.failedGetConfigFileRealPath.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetConfigFileRealPath.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetConfigFileRealPath()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileRealPath(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetConfigFileRealPath, attrName, newValue)
            assert getattr(self.failedGetConfigFileRealPath, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetConfigFileRealPath, attrName, badValue)

            assert getattr(self.failedGetConfigFileRealPath, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetConfigFileRealPath, attrName)
            assert getattr(self.failedGetConfigFileRealPath, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetConfigFileRealPath, f"_{attrName}", badValue)
            assert getattr(self.failedGetConfigFileRealPath, f"check_{attrName}_conformity")() == False
            assert self.failedGetConfigFileRealPath.check_attributes_conformity() == False
            assert self.failedGetConfigFileRealPath.to_dict() == {}
            assert str(self.failedGetConfigFileRealPath) == "class not conform"

            setattr(self.failedGetConfigFileRealPath, f"_{attrName}", goodValue)
            assert self.failedGetConfigFileRealPath.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetConfigFileRealPath.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetConfigFileRealPath.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetConfigFileRealPath(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetConfigFileRealPath
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetConfigFileRealPath.to_dict()
        checksum = self.failedGetConfigFileRealPath.checksum

        assert self.failedGetConfigFileRealPath.update("not_a_dict") == False
        assert self.failedGetConfigFileRealPath.update({"unknownKey": 1}) == False
        assert self.failedGetConfigFileRealPath.from_dict("not_a_dict") == False
        assert self.failedGetConfigFileRealPath.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetConfigFileRealPath.checksum == checksum

        with mock.patch.object(FailedGetFileRealPath, "to_dict", return_value=False):
            assert self.failedGetConfigFileRealPath.to_dict() == {}
        with mock.patch.object(FailedGetFileRealPath, "from_dict", return_value=False):
            assert self.failedGetConfigFileRealPath.from_dict(data) == False
        with mock.patch.object(FailedGetFileRealPath, "check_attributes_conformity", return_value=False):
            assert self.failedGetConfigFileRealPath.check_attributes_conformity() == False

        self.failedGetConfigFileRealPath.lock()
        assert self.failedGetConfigFileRealPath.update({"targetConfigIsValid": False}) == False
        assert self.failedGetConfigFileRealPath.from_dict(data) == False
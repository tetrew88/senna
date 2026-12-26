"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileBaseName import *

class Test_failedGetConfigFileBaseName_u(unittest.TestCase):
    """
        testing class of the FailedGetConfigFileBaseName

            attribute:
                failedGetConfigFileBaseName: class to test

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
        self.failedGetConfigFileBaseName = FailedGetConfigFileBaseName(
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
            event="failed get config file base name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetConfigFileBaseName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetConfigFileBaseName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileBaseNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetConfigFileBaseName, FailedGetConfigFileBaseName)
        assert isinstance(self.failedGetConfigFileBaseName, FileInformationError)
        assert isinstance(self.failedGetConfigFileBaseName, FileAccessError)
        assert isinstance(self.failedGetConfigFileBaseName, ClassAccessError)
        assert isinstance(self.failedGetConfigFileBaseName, ClassAccessEvent)
        assert isinstance(self.failedGetConfigFileBaseName, ClassError)
        assert isinstance(self.failedGetConfigFileBaseName, ConfigFileError)
        assert isinstance(self.failedGetConfigFileBaseName, ConfigFileEvent)
        assert isinstance(self.failedGetConfigFileBaseName, ClassEvent)
        assert isinstance(self.failedGetConfigFileBaseName, Error)
        assert isinstance(self.failedGetConfigFileBaseName, Event)
        assert isinstance(self.failedGetConfigFileBaseName, MainClass)
        assert isinstance(self.failedGetConfigFileBaseName, Exception)

        assert self.failedGetConfigFileBaseName.id == 1
        assert self.failedGetConfigFileBaseName.accessorName == "testAccessor"
        assert self.failedGetConfigFileBaseName.accessType == "get"
        assert self.failedGetConfigFileBaseName.targetId == 42
        assert self.failedGetConfigFileBaseName.eventType == "configFileInformationError"
        assert self.failedGetConfigFileBaseName.event == "failed get config file base name"
        assert self.failedGetConfigFileBaseName.eventCode == 500
        assert self.failedGetConfigFileBaseName.classType == "FailedGetConfigFileBaseName"
        assert self.failedGetConfigFileBaseName.className == "FailedGetConfigFileBaseName"
        assert self.failedGetConfigFileBaseName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetConfigFileBaseName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "failed get config file base name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetConfigFileBaseName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetConfigFileBaseName):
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
            FailedGetConfigFileBaseName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetConfigFileBaseName.to_dict()
        createdError = FailedGetConfigFileBaseName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetConfigFileBaseName)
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
            FailedGetConfigFileBaseName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileBaseName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetConfigFileBaseName.to_json()
        createdError = FailedGetConfigFileBaseName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetConfigFileBaseName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileBaseName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetConfigFileBaseName.to_bytes()
        createdError = FailedGetConfigFileBaseName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetConfigFileBaseName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileBaseName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetConfigFileBaseName.set_target_from_file, self.failedGetConfigFileBaseName.set_target_from_instance):
            self.failedGetConfigFileBaseName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetConfigFileBaseName.targetId == 55
            assert self.failedGetConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetConfigFileBaseName.targetClassName == "CustomFile"
            assert self.failedGetConfigFileBaseName.targetClassId == 12
            assert self.failedGetConfigFileBaseName.targetClassCode == 0x120
            assert self.failedGetConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetConfigFileBaseName.targetFileName == sourceFile.fileName
            assert self.failedGetConfigFileBaseName.targetFileSize == sourceFile.fileSize
            assert self.failedGetConfigFileBaseName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetConfigFileBaseName.targetId == 55
            assert self.failedGetConfigFileBaseName.targetFileSize == sourceFile.fileSize

        self.failedGetConfigFileBaseName.lock()
        assert self.failedGetConfigFileBaseName.set_target_from_file(sourceFile) == False
        assert self.failedGetConfigFileBaseName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetConfigFileBaseName.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetConfigFileBaseName.update({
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
        assert self.failedGetConfigFileBaseName.targetFilePath == "data/updated.toml"
        assert self.failedGetConfigFileBaseName.targetFileName == "updated.toml"
        assert self.failedGetConfigFileBaseName.targetFileSize == 88
        assert self.failedGetConfigFileBaseName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetConfigFileBaseName.targetId == 43
        assert self.failedGetConfigFileBaseName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetConfigFileBaseName(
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
            event="failed get config file base name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileBaseName_identity",
            description="instance of failed get config file base name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileBaseName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get config file base name error_identity",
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
                FailedGetConfigFileBaseName.__init_from_dict__(instance.to_dict()),
                FailedGetConfigFileBaseName.__init_from_json__(instance.to_json()),
                FailedGetConfigFileBaseName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetConfigFileBaseName, FileEvent)
        assert isinstance(self.failedGetConfigFileBaseName, FileError)
        assert isinstance(self.failedGetConfigFileBaseName, FileAccessError)
        assert isinstance(self.failedGetConfigFileBaseName, FileInformationError)
        assert isinstance(self.failedGetConfigFileBaseName, FailedGetFileBaseName)
        assert isinstance(self.failedGetConfigFileBaseName, ConfigFileEvent)
        assert isinstance(self.failedGetConfigFileBaseName, ConfigFileError)
        assert isinstance(self.failedGetConfigFileBaseName, ConfigFileAccessError)
        assert isinstance(self.failedGetConfigFileBaseName, ConfigFileInformationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetConfigFileBaseName.set_target_from_file, self.failedGetConfigFileBaseName.set_target_from_instance):
            self.failedGetConfigFileBaseName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetConfigFileBaseName.targetClassUuid == sourceFile.uuid
            assert self.failedGetConfigFileBaseName.targetFilePath == sourceFile.filePath
            assert self.failedGetConfigFileBaseName.targetConfigIsValid == True
            assert self.failedGetConfigFileBaseName.targetConfigFormat == "toml"
            assert self.failedGetConfigFileBaseName.targetConfigIsComplete == True

            checksum = self.failedGetConfigFileBaseName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetConfigFileBaseName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetConfigFileBaseName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileBaseName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetConfigFileBaseName, attrName, newValue)
            assert getattr(self.failedGetConfigFileBaseName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetConfigFileBaseName, attrName, badValue)

            assert getattr(self.failedGetConfigFileBaseName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetConfigFileBaseName, attrName)
            assert getattr(self.failedGetConfigFileBaseName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetConfigFileBaseName, f"_{attrName}", badValue)
            assert getattr(self.failedGetConfigFileBaseName, f"check_{attrName}_conformity")() == False
            assert self.failedGetConfigFileBaseName.check_attributes_conformity() == False
            assert self.failedGetConfigFileBaseName.to_dict() == {}
            assert str(self.failedGetConfigFileBaseName) == "class not conform"

            setattr(self.failedGetConfigFileBaseName, f"_{attrName}", goodValue)
            assert self.failedGetConfigFileBaseName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetConfigFileBaseName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetConfigFileBaseName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetConfigFileBaseName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetConfigFileBaseName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetConfigFileBaseName.to_dict()
        checksum = self.failedGetConfigFileBaseName.checksum

        assert self.failedGetConfigFileBaseName.update("not_a_dict") == False
        assert self.failedGetConfigFileBaseName.update({"unknownKey": 1}) == False
        assert self.failedGetConfigFileBaseName.from_dict("not_a_dict") == False
        assert self.failedGetConfigFileBaseName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetConfigFileBaseName.checksum == checksum

        with mock.patch.object(FailedGetFileBaseName, "to_dict", return_value=False):
            assert self.failedGetConfigFileBaseName.to_dict() == {}
        with mock.patch.object(FailedGetFileBaseName, "from_dict", return_value=False):
            assert self.failedGetConfigFileBaseName.from_dict(data) == False
        with mock.patch.object(FailedGetFileBaseName, "check_attributes_conformity", return_value=False):
            assert self.failedGetConfigFileBaseName.check_attributes_conformity() == False

        self.failedGetConfigFileBaseName.lock()
        assert self.failedGetConfigFileBaseName.update({"targetConfigIsValid": False}) == False
        assert self.failedGetConfigFileBaseName.from_dict(data) == False
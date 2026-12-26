"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileName import *

class Test_failedGetConfigFileName_u(unittest.TestCase):
    """
        testing class of the FailedGetConfigFileName

            attribute:
                failedGetConfigFileName: class to test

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
        self.failedGetConfigFileName = FailedGetConfigFileName(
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
            event="failed get config file name",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedGetConfigFileName",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedGetConfigFileName",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedGetFileNameTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedGetConfigFileName, FailedGetConfigFileName)
        assert isinstance(self.failedGetConfigFileName, FileInformationError)
        assert isinstance(self.failedGetConfigFileName, FileAccessError)
        assert isinstance(self.failedGetConfigFileName, ClassAccessError)
        assert isinstance(self.failedGetConfigFileName, ClassAccessEvent)
        assert isinstance(self.failedGetConfigFileName, ClassError)
        assert isinstance(self.failedGetConfigFileName, ConfigFileError)
        assert isinstance(self.failedGetConfigFileName, ConfigFileEvent)
        assert isinstance(self.failedGetConfigFileName, ClassEvent)
        assert isinstance(self.failedGetConfigFileName, Error)
        assert isinstance(self.failedGetConfigFileName, Event)
        assert isinstance(self.failedGetConfigFileName, MainClass)
        assert isinstance(self.failedGetConfigFileName, Exception)

        assert self.failedGetConfigFileName.id == 1
        assert self.failedGetConfigFileName.accessorName == "testAccessor"
        assert self.failedGetConfigFileName.accessType == "get"
        assert self.failedGetConfigFileName.targetId == 42
        assert self.failedGetConfigFileName.eventType == "configFileInformationError"
        assert self.failedGetConfigFileName.event == "failed get config file name"
        assert self.failedGetConfigFileName.eventCode == 500
        assert self.failedGetConfigFileName.classType == "FailedGetConfigFileName"
        assert self.failedGetConfigFileName.className == "FailedGetConfigFileName"
        assert self.failedGetConfigFileName.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedGetConfigFileName(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "get"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileInformationError"
        assert defaultErr.event == "failed get config file name"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedGetConfigFileName"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedGetConfigFileName):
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
            FailedGetConfigFileName(accessorName=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileName(accessType=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileName(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedGetConfigFileName.to_dict()
        createdError = FailedGetConfigFileName.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedGetConfigFileName)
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
            FailedGetConfigFileName.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileName.__init_from_dict__({"accessorName": "testAccessor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedGetConfigFileName.to_json()
        createdError = FailedGetConfigFileName.__init_from_json__(validJson)

        assert isinstance(createdError, FailedGetConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileName.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileName.__init_from_json__(json.dumps({"accessorName": "testAccessor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedGetConfigFileName.to_bytes()
        createdError = FailedGetConfigFileName.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedGetConfigFileName)
        assert isinstance(createdError, FileInformationError)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "testAccessor"
        assert createdError.eventType == "configFileInformationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedGetConfigFileName.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetConfigFileName.__init_from_bytes__(json.dumps({"accessorName": "testAccessor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedGetConfigFileName.set_target_from_file, self.failedGetConfigFileName.set_target_from_instance):
            self.failedGetConfigFileName.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedGetConfigFileName.targetId == 55
            assert self.failedGetConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetConfigFileName.targetClassName == "CustomFile"
            assert self.failedGetConfigFileName.targetClassId == 12
            assert self.failedGetConfigFileName.targetClassCode == 0x120
            assert self.failedGetConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetConfigFileName.targetFileName == sourceFile.fileName
            assert self.failedGetConfigFileName.targetFileSize == sourceFile.fileSize
            assert self.failedGetConfigFileName.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedGetConfigFileName.targetId == 55
            assert self.failedGetConfigFileName.targetFileSize == sourceFile.fileSize

        self.failedGetConfigFileName.lock()
        assert self.failedGetConfigFileName.set_target_from_file(sourceFile) == False
        assert self.failedGetConfigFileName.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedGetConfigFileName.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedGetConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedGetConfigFileName.update({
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
        assert self.failedGetConfigFileName.targetFilePath == "data/updated.toml"
        assert self.failedGetConfigFileName.targetFileName == "updated.toml"
        assert self.failedGetConfigFileName.targetFileSize == 88
        assert self.failedGetConfigFileName.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedGetConfigFileName.targetId == 43
        assert self.failedGetConfigFileName.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedGetConfigFileName(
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
            event="failed get config file name_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedGetFileName_identity",
            description="instance of failed get config file name error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedGetFileName_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed get config file name error_identity",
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
                FailedGetConfigFileName.__init_from_dict__(instance.to_dict()),
                FailedGetConfigFileName.__init_from_json__(instance.to_json()),
                FailedGetConfigFileName.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedGetConfigFileName, FileEvent)
        assert isinstance(self.failedGetConfigFileName, FileError)
        assert isinstance(self.failedGetConfigFileName, FileAccessError)
        assert isinstance(self.failedGetConfigFileName, FileInformationError)
        assert isinstance(self.failedGetConfigFileName, FailedGetFileName)
        assert isinstance(self.failedGetConfigFileName, ConfigFileEvent)
        assert isinstance(self.failedGetConfigFileName, ConfigFileError)
        assert isinstance(self.failedGetConfigFileName, ConfigFileAccessError)
        assert isinstance(self.failedGetConfigFileName, ConfigFileInformationError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedGetConfigFileName.set_target_from_file, self.failedGetConfigFileName.set_target_from_instance):
            self.failedGetConfigFileName.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedGetConfigFileName.targetClassUuid == sourceFile.uuid
            assert self.failedGetConfigFileName.targetFilePath == sourceFile.filePath
            assert self.failedGetConfigFileName.targetConfigIsValid == True
            assert self.failedGetConfigFileName.targetConfigFormat == "toml"
            assert self.failedGetConfigFileName.targetConfigIsComplete == True

            checksum = self.failedGetConfigFileName.checksum
            assert setTarget(basicFile) == False
            assert self.failedGetConfigFileName.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedGetConfigFileName()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedGetConfigFileName(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedGetConfigFileName(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedGetConfigFileName(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedGetConfigFileName, attrName, newValue)
            assert getattr(self.failedGetConfigFileName, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetConfigFileName, attrName, badValue)

            assert getattr(self.failedGetConfigFileName, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedGetConfigFileName, attrName)
            assert getattr(self.failedGetConfigFileName, f"check_{attrName}_conformity")() == True

            setattr(self.failedGetConfigFileName, f"_{attrName}", badValue)
            assert getattr(self.failedGetConfigFileName, f"check_{attrName}_conformity")() == False
            assert self.failedGetConfigFileName.check_attributes_conformity() == False
            assert self.failedGetConfigFileName.to_dict() == {}
            assert str(self.failedGetConfigFileName) == "class not conform"

            setattr(self.failedGetConfigFileName, f"_{attrName}", goodValue)
            assert self.failedGetConfigFileName.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedGetConfigFileName.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedGetConfigFileName.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedGetConfigFileName(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedGetConfigFileName
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedGetConfigFileName.to_dict()
        checksum = self.failedGetConfigFileName.checksum

        assert self.failedGetConfigFileName.update("not_a_dict") == False
        assert self.failedGetConfigFileName.update({"unknownKey": 1}) == False
        assert self.failedGetConfigFileName.from_dict("not_a_dict") == False
        assert self.failedGetConfigFileName.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedGetConfigFileName.checksum == checksum

        with mock.patch.object(FailedGetFileName, "to_dict", return_value=False):
            assert self.failedGetConfigFileName.to_dict() == {}
        with mock.patch.object(FailedGetFileName, "from_dict", return_value=False):
            assert self.failedGetConfigFileName.from_dict(data) == False
        with mock.patch.object(FailedGetFileName, "check_attributes_conformity", return_value=False):
            assert self.failedGetConfigFileName.check_attributes_conformity() == False

        self.failedGetConfigFileName.lock()
        assert self.failedGetConfigFileName.update({"targetConfigIsValid": False}) == False
        assert self.failedGetConfigFileName.from_dict(data) == False
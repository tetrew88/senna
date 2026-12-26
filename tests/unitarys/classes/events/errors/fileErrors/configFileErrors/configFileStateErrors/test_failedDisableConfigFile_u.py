"""extra import"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedDisableConfigFile import *

class Test_failedDisableConfigFile_u(unittest.TestCase):
    """
        testing class of the FailedDisableConfigFile

            attribute:
                failedDisableConfigFile: class to test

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
        self.failedDisableConfigFile = FailedDisableConfigFile(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="configFileStateError",
            event="failed disable config file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDisableConfigFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDisableConfigFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDisableFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDisableConfigFile, FailedDisableConfigFile)
        assert isinstance(self.failedDisableConfigFile, FileStateError)
        assert isinstance(self.failedDisableConfigFile, ClassStateError)
        assert isinstance(self.failedDisableConfigFile, ClassStateEvent)
        assert isinstance(self.failedDisableConfigFile, ClassError)
        assert isinstance(self.failedDisableConfigFile, ConfigFileError)
        assert isinstance(self.failedDisableConfigFile, ConfigFileEvent)
        assert isinstance(self.failedDisableConfigFile, ClassEvent)
        assert isinstance(self.failedDisableConfigFile, Error)
        assert isinstance(self.failedDisableConfigFile, Event)
        assert isinstance(self.failedDisableConfigFile, MainClass)
        assert isinstance(self.failedDisableConfigFile, Exception)

        assert self.failedDisableConfigFile.id == 1
        assert self.failedDisableConfigFile.stateName == "isActive"
        assert self.failedDisableConfigFile.oldState == "True"
        assert self.failedDisableConfigFile.newState == "False"
        assert self.failedDisableConfigFile.targetId == 42
        assert self.failedDisableConfigFile.eventType == "configFileStateError"
        assert self.failedDisableConfigFile.event == "failed disable config file"
        assert self.failedDisableConfigFile.eventCode == 500
        assert self.failedDisableConfigFile.classType == "FailedDisableConfigFile"
        assert self.failedDisableConfigFile.className == "FailedDisableConfigFile"
        assert self.failedDisableConfigFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDisableConfigFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.stateName == "isActive"
        assert defaultErr.oldState == "True"
        assert defaultErr.newState == "False"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileStateError"
        assert defaultErr.event == "failed disable config file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDisableConfigFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDisableConfigFile):
            raise defaultErr
        with self.assertRaises(FileStateError):
            raise defaultErr
        with self.assertRaises(ClassStateError):
            raise defaultErr
        with self.assertRaises(ClassStateEvent):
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
            FailedDisableConfigFile(stateName=123)
        with self.assertRaises(TypeError):
            FailedDisableConfigFile(oldState=123)
        with self.assertRaises(TypeError):
            FailedDisableConfigFile(newState=123)
        with self.assertRaises(TypeError):
            FailedDisableConfigFile(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDisableConfigFile.to_dict()
        createdError = FailedDisableConfigFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDisableConfigFile)
        assert isinstance(createdError, FileStateError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.stateName == "isActive"
        assert createdError.oldState == "True"
        assert createdError.newState == "False"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableConfigFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableConfigFile.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDisableConfigFile.to_json()
        createdError = FailedDisableConfigFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDisableConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableConfigFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableConfigFile.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDisableConfigFile.to_bytes()
        createdError = FailedDisableConfigFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDisableConfigFile)
        assert isinstance(createdError, FileStateError)
        assert createdError.stateName == "isActive"
        assert createdError.eventType == "configFileStateError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDisableConfigFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableConfigFile.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedDisableConfigFile.set_target_from_file, self.failedDisableConfigFile.set_target_from_instance):
            self.failedDisableConfigFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDisableConfigFile.targetId == 55
            assert self.failedDisableConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDisableConfigFile.targetClassName == "CustomFile"
            assert self.failedDisableConfigFile.targetClassId == 12
            assert self.failedDisableConfigFile.targetClassCode == 0x120
            assert self.failedDisableConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDisableConfigFile.targetFileName == sourceFile.fileName
            assert self.failedDisableConfigFile.targetFileSize == sourceFile.fileSize
            assert self.failedDisableConfigFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDisableConfigFile.targetId == 55
            assert self.failedDisableConfigFile.targetFileSize == sourceFile.fileSize

        self.failedDisableConfigFile.lock()
        assert self.failedDisableConfigFile.set_target_from_file(sourceFile) == False
        assert self.failedDisableConfigFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDisableConfigFile.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDisableConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDisableConfigFile.update({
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
        assert self.failedDisableConfigFile.targetFilePath == "data/updated.toml"
        assert self.failedDisableConfigFile.targetFileName == "updated.toml"
        assert self.failedDisableConfigFile.targetFileSize == 88
        assert self.failedDisableConfigFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDisableConfigFile.targetId == 43
        assert self.failedDisableConfigFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDisableConfigFile(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="failed disable file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDisableFile_identity",
            description="instance of failed disable config file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDisableFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed disable config file error_identity",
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
                FailedDisableConfigFile.__init_from_dict__(instance.to_dict()),
                FailedDisableConfigFile.__init_from_json__(instance.to_json()),
                FailedDisableConfigFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedDisableConfigFile, FileEvent)
        assert isinstance(self.failedDisableConfigFile, FileError)
        assert isinstance(self.failedDisableConfigFile, FileStateError)
        assert isinstance(self.failedDisableConfigFile, FailedDisableFile)
        assert isinstance(self.failedDisableConfigFile, ConfigFileEvent)
        assert isinstance(self.failedDisableConfigFile, ConfigFileError)
        assert isinstance(self.failedDisableConfigFile, ConfigFileStateError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDisableConfigFile.set_target_from_file, self.failedDisableConfigFile.set_target_from_instance):
            self.failedDisableConfigFile.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedDisableConfigFile.targetClassUuid == sourceFile.uuid
            assert self.failedDisableConfigFile.targetFilePath == sourceFile.filePath
            assert self.failedDisableConfigFile.targetConfigIsValid == True
            assert self.failedDisableConfigFile.targetConfigFormat == "toml"
            assert self.failedDisableConfigFile.targetConfigIsComplete == True

            checksum = self.failedDisableConfigFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDisableConfigFile.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedDisableConfigFile()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedDisableConfigFile(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDisableConfigFile(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedDisableConfigFile(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedDisableConfigFile, attrName, newValue)
            assert getattr(self.failedDisableConfigFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableConfigFile, attrName, badValue)

            assert getattr(self.failedDisableConfigFile, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedDisableConfigFile, attrName)
            assert getattr(self.failedDisableConfigFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDisableConfigFile, f"_{attrName}", badValue)
            assert getattr(self.failedDisableConfigFile, f"check_{attrName}_conformity")() == False
            assert self.failedDisableConfigFile.check_attributes_conformity() == False
            assert self.failedDisableConfigFile.to_dict() == {}
            assert str(self.failedDisableConfigFile) == "class not conform"

            setattr(self.failedDisableConfigFile, f"_{attrName}", goodValue)
            assert self.failedDisableConfigFile.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedDisableConfigFile.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedDisableConfigFile.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedDisableConfigFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDisableConfigFile
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedDisableConfigFile.to_dict()
        checksum = self.failedDisableConfigFile.checksum

        assert self.failedDisableConfigFile.update("not_a_dict") == False
        assert self.failedDisableConfigFile.update({"unknownKey": 1}) == False
        assert self.failedDisableConfigFile.from_dict("not_a_dict") == False
        assert self.failedDisableConfigFile.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedDisableConfigFile.checksum == checksum

        with mock.patch.object(FailedDisableFile, "to_dict", return_value=False):
            assert self.failedDisableConfigFile.to_dict() == {}
        with mock.patch.object(FailedDisableFile, "from_dict", return_value=False):
            assert self.failedDisableConfigFile.from_dict(data) == False
        with mock.patch.object(FailedDisableFile, "check_attributes_conformity", return_value=False):
            assert self.failedDisableConfigFile.check_attributes_conformity() == False

        self.failedDisableConfigFile.lock()
        assert self.failedDisableConfigFile.update({"targetConfigIsValid": False}) == False
        assert self.failedDisableConfigFile.from_dict(data) == False
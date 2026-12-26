"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedUpdateConfigFileTags import *

class Test_failedUpdateConfigFileTags_u(unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileTags

            attribute:
                failedUpdateConfigFileTags: class to test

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
        self.failedUpdateConfigFileTags = FailedUpdateConfigFileTags(
            id=1,
            tagAction="update",
            targetTag="critical",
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
            eventType="configFileTagsError",
            event="failed update config file tags",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateConfigFileTags",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateConfigFileTags",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileTagsTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateConfigFileTags, FailedUpdateConfigFileTags)
        assert isinstance(self.failedUpdateConfigFileTags, FileTagsError)
        assert isinstance(self.failedUpdateConfigFileTags, ClassTagsError)
        assert isinstance(self.failedUpdateConfigFileTags, ClassTagsEvent)
        assert isinstance(self.failedUpdateConfigFileTags, ClassError)
        assert isinstance(self.failedUpdateConfigFileTags, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFileTags, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFileTags, ClassEvent)
        assert isinstance(self.failedUpdateConfigFileTags, Error)
        assert isinstance(self.failedUpdateConfigFileTags, Event)
        assert isinstance(self.failedUpdateConfigFileTags, MainClass)
        assert isinstance(self.failedUpdateConfigFileTags, Exception)

        assert self.failedUpdateConfigFileTags.id == 1
        assert self.failedUpdateConfigFileTags.tagAction == "update"
        assert self.failedUpdateConfigFileTags.targetTag == "critical"
        assert self.failedUpdateConfigFileTags.targetId == 42
        assert self.failedUpdateConfigFileTags.eventType == "configFileTagsError"
        assert self.failedUpdateConfigFileTags.event == "failed update config file tags"
        assert self.failedUpdateConfigFileTags.eventCode == 500
        assert self.failedUpdateConfigFileTags.classType == "FailedUpdateConfigFileTags"
        assert self.failedUpdateConfigFileTags.className == "FailedUpdateConfigFileTags"
        assert self.failedUpdateConfigFileTags.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateConfigFileTags(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "update"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileTagsError"
        assert defaultErr.event == "failed update config file tags"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateConfigFileTags"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateConfigFileTags):
            raise defaultErr
        with self.assertRaises(FileTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsError):
            raise defaultErr
        with self.assertRaises(ClassTagsEvent):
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
            FailedUpdateConfigFileTags(tagAction=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags(targetTag=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateConfigFileTags.to_dict()
        createdError = FailedUpdateConfigFileTags.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateConfigFileTags)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileTags.__init_from_dict__({"tagAction": "update"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateConfigFileTags.to_json()
        createdError = FailedUpdateConfigFileTags.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateConfigFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileTags.__init_from_json__(json.dumps({"tagAction": "update"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateConfigFileTags.to_bytes()
        createdError = FailedUpdateConfigFileTags.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateConfigFileTags)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "update"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateConfigFileTags.__init_from_bytes__(json.dumps({"tagAction": "update"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateConfigFileTags.set_target_from_file, self.failedUpdateConfigFileTags.set_target_from_instance):
            self.failedUpdateConfigFileTags.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFileTags.targetId == 55
            assert self.failedUpdateConfigFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFileTags.targetClassName == "CustomFile"
            assert self.failedUpdateConfigFileTags.targetClassId == 12
            assert self.failedUpdateConfigFileTags.targetClassCode == 0x120
            assert self.failedUpdateConfigFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFileTags.targetFileName == sourceFile.fileName
            assert self.failedUpdateConfigFileTags.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateConfigFileTags.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateConfigFileTags.targetId == 55
            assert self.failedUpdateConfigFileTags.targetFileSize == sourceFile.fileSize

        self.failedUpdateConfigFileTags.lock()
        assert self.failedUpdateConfigFileTags.set_target_from_file(sourceFile) == False
        assert self.failedUpdateConfigFileTags.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateConfigFileTags.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateConfigFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateConfigFileTags.update({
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
        assert self.failedUpdateConfigFileTags.targetFilePath == "data/updated.toml"
        assert self.failedUpdateConfigFileTags.targetFileName == "updated.toml"
        assert self.failedUpdateConfigFileTags.targetFileSize == 88
        assert self.failedUpdateConfigFileTags.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateConfigFileTags.targetId == 43
        assert self.failedUpdateConfigFileTags.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateConfigFileTags(
            targetTag="_identity",
            tagAction="update_identity",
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
            eventType="fileTagsError_identity",
            event="failed update config file tags_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileTags_identity",
            description="instance of failed update config file tags error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileTags_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update config file tags error_identity",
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
                FailedUpdateConfigFileTags.__init_from_dict__(instance.to_dict()),
                FailedUpdateConfigFileTags.__init_from_json__(instance.to_json()),
                FailedUpdateConfigFileTags.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUpdateConfigFileTags, FileEvent)
        assert isinstance(self.failedUpdateConfigFileTags, FileError)
        assert isinstance(self.failedUpdateConfigFileTags, FileTagsError)
        assert isinstance(self.failedUpdateConfigFileTags, FailedUpdateFileTags)
        assert isinstance(self.failedUpdateConfigFileTags, ConfigFileEvent)
        assert isinstance(self.failedUpdateConfigFileTags, ConfigFileError)
        assert isinstance(self.failedUpdateConfigFileTags, ConfigFileTagsError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedUpdateConfigFileTags.set_target_from_file, self.failedUpdateConfigFileTags.set_target_from_instance):
            self.failedUpdateConfigFileTags.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateConfigFileTags.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateConfigFileTags.targetFilePath == sourceFile.filePath
            assert self.failedUpdateConfigFileTags.targetConfigIsValid == True
            assert self.failedUpdateConfigFileTags.targetConfigFormat == "toml"
            assert self.failedUpdateConfigFileTags.targetConfigIsComplete == True

            checksum = self.failedUpdateConfigFileTags.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateConfigFileTags.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateConfigFileTags()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateConfigFileTags(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateConfigFileTags, attrName, newValue)
            assert getattr(self.failedUpdateConfigFileTags, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateConfigFileTags, attrName, badValue)

            assert getattr(self.failedUpdateConfigFileTags, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateConfigFileTags, attrName)
            assert getattr(self.failedUpdateConfigFileTags, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateConfigFileTags, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateConfigFileTags, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateConfigFileTags.check_attributes_conformity() == False
            assert self.failedUpdateConfigFileTags.to_dict() == {}
            assert str(self.failedUpdateConfigFileTags) == "class not conform"

            setattr(self.failedUpdateConfigFileTags, f"_{attrName}", goodValue)
            assert self.failedUpdateConfigFileTags.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateConfigFileTags.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateConfigFileTags.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateConfigFileTags(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateConfigFileTags
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateConfigFileTags.to_dict()
        checksum = self.failedUpdateConfigFileTags.checksum

        assert self.failedUpdateConfigFileTags.update("not_a_dict") == False
        assert self.failedUpdateConfigFileTags.update({"unknownKey": 1}) == False
        assert self.failedUpdateConfigFileTags.from_dict("not_a_dict") == False
        assert self.failedUpdateConfigFileTags.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFileTags.checksum == checksum

        with mock.patch.object(FailedUpdateFileTags, "to_dict", return_value=False):
            assert self.failedUpdateConfigFileTags.to_dict() == {}
        with mock.patch.object(FailedUpdateFileTags, "from_dict", return_value=False):
            assert self.failedUpdateConfigFileTags.from_dict(data) == False
        with mock.patch.object(FailedUpdateFileTags, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateConfigFileTags.check_attributes_conformity() == False

        self.failedUpdateConfigFileTags.lock()
        assert self.failedUpdateConfigFileTags.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateConfigFileTags.from_dict(data) == False
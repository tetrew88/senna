"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedAddConfigFileTag import *

class Test_failedAddConfigFileTag_u(unittest.TestCase):
    """
        testing class of the FailedAddConfigFileTag

            attribute:
                failedAddConfigFileTag: class to test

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
        self.failedAddConfigFileTag = FailedAddConfigFileTag(
            id=1,
            tagAction="add",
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
            event="failed add config file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedAddConfigFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedAddConfigFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedAddFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedAddConfigFileTag, FailedAddConfigFileTag)
        assert isinstance(self.failedAddConfigFileTag, FileTagsError)
        assert isinstance(self.failedAddConfigFileTag, ClassTagsError)
        assert isinstance(self.failedAddConfigFileTag, ClassTagsEvent)
        assert isinstance(self.failedAddConfigFileTag, ClassError)
        assert isinstance(self.failedAddConfigFileTag, ConfigFileError)
        assert isinstance(self.failedAddConfigFileTag, ConfigFileEvent)
        assert isinstance(self.failedAddConfigFileTag, ClassEvent)
        assert isinstance(self.failedAddConfigFileTag, Error)
        assert isinstance(self.failedAddConfigFileTag, Event)
        assert isinstance(self.failedAddConfigFileTag, MainClass)
        assert isinstance(self.failedAddConfigFileTag, Exception)

        assert self.failedAddConfigFileTag.id == 1
        assert self.failedAddConfigFileTag.tagAction == "add"
        assert self.failedAddConfigFileTag.targetTag == "critical"
        assert self.failedAddConfigFileTag.targetId == 42
        assert self.failedAddConfigFileTag.eventType == "configFileTagsError"
        assert self.failedAddConfigFileTag.event == "failed add config file tag"
        assert self.failedAddConfigFileTag.eventCode == 500
        assert self.failedAddConfigFileTag.classType == "FailedAddConfigFileTag"
        assert self.failedAddConfigFileTag.className == "FailedAddConfigFileTag"
        assert self.failedAddConfigFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedAddConfigFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "add"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileTagsError"
        assert defaultErr.event == "failed add config file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedAddConfigFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedAddConfigFileTag):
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
            FailedAddConfigFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedAddConfigFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedAddConfigFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedAddConfigFileTag.to_dict()
        createdError = FailedAddConfigFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedAddConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddConfigFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddConfigFileTag.__init_from_dict__({"tagAction": "add"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedAddConfigFileTag.to_json()
        createdError = FailedAddConfigFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedAddConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddConfigFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddConfigFileTag.__init_from_json__(json.dumps({"tagAction": "add"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedAddConfigFileTag.to_bytes()
        createdError = FailedAddConfigFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedAddConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "add"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedAddConfigFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddConfigFileTag.__init_from_bytes__(json.dumps({"tagAction": "add"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedAddConfigFileTag.set_target_from_file, self.failedAddConfigFileTag.set_target_from_instance):
            self.failedAddConfigFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedAddConfigFileTag.targetId == 55
            assert self.failedAddConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddConfigFileTag.targetClassName == "CustomFile"
            assert self.failedAddConfigFileTag.targetClassId == 12
            assert self.failedAddConfigFileTag.targetClassCode == 0x120
            assert self.failedAddConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddConfigFileTag.targetFileName == sourceFile.fileName
            assert self.failedAddConfigFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedAddConfigFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedAddConfigFileTag.targetId == 55
            assert self.failedAddConfigFileTag.targetFileSize == sourceFile.fileSize

        self.failedAddConfigFileTag.lock()
        assert self.failedAddConfigFileTag.set_target_from_file(sourceFile) == False
        assert self.failedAddConfigFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedAddConfigFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedAddConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedAddConfigFileTag.update({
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
        assert self.failedAddConfigFileTag.targetFilePath == "data/updated.toml"
        assert self.failedAddConfigFileTag.targetFileName == "updated.toml"
        assert self.failedAddConfigFileTag.targetFileSize == 88
        assert self.failedAddConfigFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedAddConfigFileTag.targetId == 43
        assert self.failedAddConfigFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedAddConfigFileTag(
            targetTag="_identity",
            tagAction="add_identity",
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
            event="failed add config file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedAddFileTag_identity",
            description="instance of failed add config file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedAddFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed add config file tag error_identity",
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
                FailedAddConfigFileTag.__init_from_dict__(instance.to_dict()),
                FailedAddConfigFileTag.__init_from_json__(instance.to_json()),
                FailedAddConfigFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedAddConfigFileTag, FileEvent)
        assert isinstance(self.failedAddConfigFileTag, FileError)
        assert isinstance(self.failedAddConfigFileTag, FileTagsError)
        assert isinstance(self.failedAddConfigFileTag, FailedAddFileTag)
        assert isinstance(self.failedAddConfigFileTag, ConfigFileEvent)
        assert isinstance(self.failedAddConfigFileTag, ConfigFileError)
        assert isinstance(self.failedAddConfigFileTag, ConfigFileTagsError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedAddConfigFileTag.set_target_from_file, self.failedAddConfigFileTag.set_target_from_instance):
            self.failedAddConfigFileTag.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedAddConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedAddConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedAddConfigFileTag.targetConfigIsValid == True
            assert self.failedAddConfigFileTag.targetConfigFormat == "toml"
            assert self.failedAddConfigFileTag.targetConfigIsComplete == True

            checksum = self.failedAddConfigFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedAddConfigFileTag.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedAddConfigFileTag()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedAddConfigFileTag(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedAddConfigFileTag(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedAddConfigFileTag(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedAddConfigFileTag, attrName, newValue)
            assert getattr(self.failedAddConfigFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddConfigFileTag, attrName, badValue)

            assert getattr(self.failedAddConfigFileTag, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedAddConfigFileTag, attrName)
            assert getattr(self.failedAddConfigFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedAddConfigFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedAddConfigFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedAddConfigFileTag.check_attributes_conformity() == False
            assert self.failedAddConfigFileTag.to_dict() == {}
            assert str(self.failedAddConfigFileTag) == "class not conform"

            setattr(self.failedAddConfigFileTag, f"_{attrName}", goodValue)
            assert self.failedAddConfigFileTag.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedAddConfigFileTag.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedAddConfigFileTag.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedAddConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedAddConfigFileTag
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedAddConfigFileTag.to_dict()
        checksum = self.failedAddConfigFileTag.checksum

        assert self.failedAddConfigFileTag.update("not_a_dict") == False
        assert self.failedAddConfigFileTag.update({"unknownKey": 1}) == False
        assert self.failedAddConfigFileTag.from_dict("not_a_dict") == False
        assert self.failedAddConfigFileTag.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedAddConfigFileTag.checksum == checksum

        with mock.patch.object(FailedAddFileTag, "to_dict", return_value=False):
            assert self.failedAddConfigFileTag.to_dict() == {}
        with mock.patch.object(FailedAddFileTag, "from_dict", return_value=False):
            assert self.failedAddConfigFileTag.from_dict(data) == False
        with mock.patch.object(FailedAddFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedAddConfigFileTag.check_attributes_conformity() == False

        self.failedAddConfigFileTag.lock()
        assert self.failedAddConfigFileTag.update({"targetConfigIsValid": False}) == False
        assert self.failedAddConfigFileTag.from_dict(data) == False
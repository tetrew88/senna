"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedRemoveConfigFileTag import *

class Test_failedRemoveConfigFileTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveConfigFileTag

            attribute:
                failedRemoveConfigFileTag: class to test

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
        self.failedRemoveConfigFileTag = FailedRemoveConfigFileTag(
            id=1,
            tagAction="remove",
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
            event="failed remove config file tag",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedRemoveConfigFileTag",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedRemoveConfigFileTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedRemoveFileTagTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedRemoveConfigFileTag, FailedRemoveConfigFileTag)
        assert isinstance(self.failedRemoveConfigFileTag, FileTagsError)
        assert isinstance(self.failedRemoveConfigFileTag, ClassTagsError)
        assert isinstance(self.failedRemoveConfigFileTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveConfigFileTag, ClassError)
        assert isinstance(self.failedRemoveConfigFileTag, ConfigFileError)
        assert isinstance(self.failedRemoveConfigFileTag, ConfigFileEvent)
        assert isinstance(self.failedRemoveConfigFileTag, ClassEvent)
        assert isinstance(self.failedRemoveConfigFileTag, Error)
        assert isinstance(self.failedRemoveConfigFileTag, Event)
        assert isinstance(self.failedRemoveConfigFileTag, MainClass)
        assert isinstance(self.failedRemoveConfigFileTag, Exception)

        assert self.failedRemoveConfigFileTag.id == 1
        assert self.failedRemoveConfigFileTag.tagAction == "remove"
        assert self.failedRemoveConfigFileTag.targetTag == "critical"
        assert self.failedRemoveConfigFileTag.targetId == 42
        assert self.failedRemoveConfigFileTag.eventType == "configFileTagsError"
        assert self.failedRemoveConfigFileTag.event == "failed remove config file tag"
        assert self.failedRemoveConfigFileTag.eventCode == 500
        assert self.failedRemoveConfigFileTag.classType == "FailedRemoveConfigFileTag"
        assert self.failedRemoveConfigFileTag.className == "FailedRemoveConfigFileTag"
        assert self.failedRemoveConfigFileTag.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedRemoveConfigFileTag(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.tagAction == "remove"
        assert defaultErr.targetTag == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileTagsError"
        assert defaultErr.event == "failed remove config file tag"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedRemoveConfigFileTag"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedRemoveConfigFileTag):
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
            FailedRemoveConfigFileTag(tagAction=123)
        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag(targetTag=123)
        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedRemoveConfigFileTag.to_dict()
        createdError = FailedRemoveConfigFileTag.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedRemoveConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveConfigFileTag.__init_from_dict__({"tagAction": "remove"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedRemoveConfigFileTag.to_json()
        createdError = FailedRemoveConfigFileTag.__init_from_json__(validJson)

        assert isinstance(createdError, FailedRemoveConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveConfigFileTag.__init_from_json__(json.dumps({"tagAction": "remove"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedRemoveConfigFileTag.to_bytes()
        createdError = FailedRemoveConfigFileTag.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedRemoveConfigFileTag)
        assert isinstance(createdError, FileTagsError)
        assert createdError.tagAction == "remove"
        assert createdError.targetTag == "critical"
        assert createdError.eventType == "configFileTagsError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveConfigFileTag.__init_from_bytes__(json.dumps({"tagAction": "remove"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedRemoveConfigFileTag.set_target_from_file, self.failedRemoveConfigFileTag.set_target_from_instance):
            self.failedRemoveConfigFileTag.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveConfigFileTag.targetId == 55
            assert self.failedRemoveConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveConfigFileTag.targetClassName == "CustomFile"
            assert self.failedRemoveConfigFileTag.targetClassId == 12
            assert self.failedRemoveConfigFileTag.targetClassCode == 0x120
            assert self.failedRemoveConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveConfigFileTag.targetFileName == sourceFile.fileName
            assert self.failedRemoveConfigFileTag.targetFileSize == sourceFile.fileSize
            assert self.failedRemoveConfigFileTag.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedRemoveConfigFileTag.targetId == 55
            assert self.failedRemoveConfigFileTag.targetFileSize == sourceFile.fileSize

        self.failedRemoveConfigFileTag.lock()
        assert self.failedRemoveConfigFileTag.set_target_from_file(sourceFile) == False
        assert self.failedRemoveConfigFileTag.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedRemoveConfigFileTag.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedRemoveConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedRemoveConfigFileTag.update({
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
        assert self.failedRemoveConfigFileTag.targetFilePath == "data/updated.toml"
        assert self.failedRemoveConfigFileTag.targetFileName == "updated.toml"
        assert self.failedRemoveConfigFileTag.targetFileSize == 88
        assert self.failedRemoveConfigFileTag.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedRemoveConfigFileTag.targetId == 43
        assert self.failedRemoveConfigFileTag.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedRemoveConfigFileTag(
            targetTag="_identity",
            tagAction="remove_identity",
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
            event="failed remove config file tag_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedRemoveFileTag_identity",
            description="instance of failed remove config file tag error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedRemoveFileTag_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed remove config file tag error_identity",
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
                FailedRemoveConfigFileTag.__init_from_dict__(instance.to_dict()),
                FailedRemoveConfigFileTag.__init_from_json__(instance.to_json()),
                FailedRemoveConfigFileTag.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedRemoveConfigFileTag, FileEvent)
        assert isinstance(self.failedRemoveConfigFileTag, FileError)
        assert isinstance(self.failedRemoveConfigFileTag, FileTagsError)
        assert isinstance(self.failedRemoveConfigFileTag, FailedRemoveFileTag)
        assert isinstance(self.failedRemoveConfigFileTag, ConfigFileEvent)
        assert isinstance(self.failedRemoveConfigFileTag, ConfigFileError)
        assert isinstance(self.failedRemoveConfigFileTag, ConfigFileTagsError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedRemoveConfigFileTag.set_target_from_file, self.failedRemoveConfigFileTag.set_target_from_instance):
            self.failedRemoveConfigFileTag.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedRemoveConfigFileTag.targetClassUuid == sourceFile.uuid
            assert self.failedRemoveConfigFileTag.targetFilePath == sourceFile.filePath
            assert self.failedRemoveConfigFileTag.targetConfigIsValid == True
            assert self.failedRemoveConfigFileTag.targetConfigFormat == "toml"
            assert self.failedRemoveConfigFileTag.targetConfigIsComplete == True

            checksum = self.failedRemoveConfigFileTag.checksum
            assert setTarget(basicFile) == False
            assert self.failedRemoveConfigFileTag.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedRemoveConfigFileTag()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedRemoveConfigFileTag(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedRemoveConfigFileTag, attrName, newValue)
            assert getattr(self.failedRemoveConfigFileTag, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveConfigFileTag, attrName, badValue)

            assert getattr(self.failedRemoveConfigFileTag, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedRemoveConfigFileTag, attrName)
            assert getattr(self.failedRemoveConfigFileTag, f"check_{attrName}_conformity")() == True

            setattr(self.failedRemoveConfigFileTag, f"_{attrName}", badValue)
            assert getattr(self.failedRemoveConfigFileTag, f"check_{attrName}_conformity")() == False
            assert self.failedRemoveConfigFileTag.check_attributes_conformity() == False
            assert self.failedRemoveConfigFileTag.to_dict() == {}
            assert str(self.failedRemoveConfigFileTag) == "class not conform"

            setattr(self.failedRemoveConfigFileTag, f"_{attrName}", goodValue)
            assert self.failedRemoveConfigFileTag.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedRemoveConfigFileTag.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedRemoveConfigFileTag.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedRemoveConfigFileTag(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedRemoveConfigFileTag
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedRemoveConfigFileTag.to_dict()
        checksum = self.failedRemoveConfigFileTag.checksum

        assert self.failedRemoveConfigFileTag.update("not_a_dict") == False
        assert self.failedRemoveConfigFileTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveConfigFileTag.from_dict("not_a_dict") == False
        assert self.failedRemoveConfigFileTag.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedRemoveConfigFileTag.checksum == checksum

        with mock.patch.object(FailedRemoveFileTag, "to_dict", return_value=False):
            assert self.failedRemoveConfigFileTag.to_dict() == {}
        with mock.patch.object(FailedRemoveFileTag, "from_dict", return_value=False):
            assert self.failedRemoveConfigFileTag.from_dict(data) == False
        with mock.patch.object(FailedRemoveFileTag, "check_attributes_conformity", return_value=False):
            assert self.failedRemoveConfigFileTag.check_attributes_conformity() == False

        self.failedRemoveConfigFileTag.lock()
        assert self.failedRemoveConfigFileTag.update({"targetConfigIsValid": False}) == False
        assert self.failedRemoveConfigFileTag.from_dict(data) == False
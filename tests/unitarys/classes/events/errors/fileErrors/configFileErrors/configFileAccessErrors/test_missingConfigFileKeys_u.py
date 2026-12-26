"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.missingConfigFileKeys import *

class Test_missingConfigFileKeys_u(unittest.TestCase):
    """
        testing class of the MissingConfigFileKeys

            attribute:
                missingConfigFileKeys: class to test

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
        self.missingConfigFileKeys = MissingConfigFileKeys(
            id=1,
            accessorName="testInspector",
            accessType="check",
            missingKeys=["language"],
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
            eventType="configFileAccessError",
            event="missing config file keys",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="MissingConfigFileKeys",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="MissingConfigFileKeys",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedInspectFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.missingConfigFileKeys, MissingConfigFileKeys)
        assert isinstance(self.missingConfigFileKeys, ConfigFileAccessError)
        assert isinstance(self.missingConfigFileKeys, ClassAccessError)
        assert isinstance(self.missingConfigFileKeys, ClassAccessEvent)
        assert isinstance(self.missingConfigFileKeys, ClassError)
        assert isinstance(self.missingConfigFileKeys, ConfigFileError)
        assert isinstance(self.missingConfigFileKeys, ConfigFileEvent)
        assert isinstance(self.missingConfigFileKeys, ClassEvent)
        assert isinstance(self.missingConfigFileKeys, Error)
        assert isinstance(self.missingConfigFileKeys, Event)
        assert isinstance(self.missingConfigFileKeys, MainClass)
        assert isinstance(self.missingConfigFileKeys, Exception)

        assert self.missingConfigFileKeys.id == 1
        assert self.missingConfigFileKeys.accessorName == "testInspector"
        assert self.missingConfigFileKeys.accessType == "check"
        assert self.missingConfigFileKeys.targetId == 42
        assert self.missingConfigFileKeys.eventType == "configFileAccessError"
        assert self.missingConfigFileKeys.event == "missing config file keys"
        assert self.missingConfigFileKeys.eventCode == 422
        assert self.missingConfigFileKeys.classType == "MissingConfigFileKeys"
        assert self.missingConfigFileKeys.className == "MissingConfigFileKeys"
        assert self.missingConfigFileKeys.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = MissingConfigFileKeys(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "check"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileAccessError"
        assert defaultErr.event == "missing config file keys"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "MissingConfigFileKeys"
        assert defaultErr.isConform == True

        with self.assertRaises(MissingConfigFileKeys):
            raise defaultErr
        with self.assertRaises(ConfigFileAccessError):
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
            MissingConfigFileKeys(accessorName=123)
        with self.assertRaises(TypeError):
            MissingConfigFileKeys(accessType=123)
        with self.assertRaises(TypeError):
            MissingConfigFileKeys(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.missingConfigFileKeys.to_dict()
        createdError = MissingConfigFileKeys.__init_from_dict__(validDict)

        assert isinstance(createdError, MissingConfigFileKeys)
        assert isinstance(createdError, ConfigFileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "testInspector"
        assert createdError.accessType == "check"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            MissingConfigFileKeys.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            MissingConfigFileKeys.__init_from_dict__({"accessorName": "testInspector"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.missingConfigFileKeys.to_json()
        createdError = MissingConfigFileKeys.__init_from_json__(validJson)

        assert isinstance(createdError, MissingConfigFileKeys)
        assert isinstance(createdError, ConfigFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            MissingConfigFileKeys.__init_from_json__(False)
        with self.assertRaises(KeyError):
            MissingConfigFileKeys.__init_from_json__(json.dumps({"accessorName": "testInspector"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.missingConfigFileKeys.to_bytes()
        createdError = MissingConfigFileKeys.__init_from_bytes__(validBytes)

        assert isinstance(createdError, MissingConfigFileKeys)
        assert isinstance(createdError, ConfigFileAccessError)
        assert createdError.accessorName == "testInspector"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            MissingConfigFileKeys.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            MissingConfigFileKeys.__init_from_bytes__(json.dumps({"accessorName": "testInspector"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.missingConfigFileKeys.set_target_from_file, self.missingConfigFileKeys.set_target_from_instance):
            self.missingConfigFileKeys.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.missingConfigFileKeys.targetId == 55
            assert self.missingConfigFileKeys.targetClassUuid == sourceFile.uuid
            assert self.missingConfigFileKeys.targetClassName == "CustomFile"
            assert self.missingConfigFileKeys.targetClassId == 12
            assert self.missingConfigFileKeys.targetClassCode == 0x120
            assert self.missingConfigFileKeys.targetFilePath == sourceFile.filePath
            assert self.missingConfigFileKeys.targetFileName == sourceFile.fileName
            assert self.missingConfigFileKeys.targetFileSize == sourceFile.fileSize
            assert self.missingConfigFileKeys.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.missingConfigFileKeys.targetId == 55
            assert self.missingConfigFileKeys.targetFileSize == sourceFile.fileSize

        self.missingConfigFileKeys.lock()
        assert self.missingConfigFileKeys.set_target_from_file(sourceFile) == False
        assert self.missingConfigFileKeys.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.missingConfigFileKeys.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = MissingConfigFileKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.missingConfigFileKeys.update({
            "missingKeys": ["language"],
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
        assert self.missingConfigFileKeys.targetFilePath == "data/updated.toml"
        assert self.missingConfigFileKeys.targetFileName == "updated.toml"
        assert self.missingConfigFileKeys.targetFileSize == 88
        assert self.missingConfigFileKeys.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.missingConfigFileKeys.targetId == 43
        assert self.missingConfigFileKeys.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return MissingConfigFileKeys(
            accessorName="_identity",
            accessType="inspect_identity",
            missingKeys=["_identity"],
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
            eventType="fileAccessError_identity",
            event="failed inspect file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedInspectFile_identity",
            description="instance of missing config file keys error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedInspectFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a missing config file keys error_identity",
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
                MissingConfigFileKeys.__init_from_dict__(instance.to_dict()),
                MissingConfigFileKeys.__init_from_json__(instance.to_json()),
                MissingConfigFileKeys.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.missingConfigFileKeys, FileEvent)
        assert isinstance(self.missingConfigFileKeys, FileError)
        assert isinstance(self.missingConfigFileKeys, FileAccessError)
        assert isinstance(self.missingConfigFileKeys, ConfigFileEvent)
        assert isinstance(self.missingConfigFileKeys, ConfigFileError)
        assert isinstance(self.missingConfigFileKeys, ConfigFileAccessError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.missingConfigFileKeys.set_target_from_file, self.missingConfigFileKeys.set_target_from_instance):
            self.missingConfigFileKeys.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.missingConfigFileKeys.targetClassUuid == sourceFile.uuid
            assert self.missingConfigFileKeys.targetFilePath == sourceFile.filePath
            assert self.missingConfigFileKeys.targetConfigIsValid == True
            assert self.missingConfigFileKeys.targetConfigFormat == "toml"
            assert self.missingConfigFileKeys.targetConfigIsComplete == True

            checksum = self.missingConfigFileKeys.checksum
            assert setTarget(basicFile) == False
            assert self.missingConfigFileKeys.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = MissingConfigFileKeys()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            MissingConfigFileKeys(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            MissingConfigFileKeys(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            MissingConfigFileKeys(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.missingConfigFileKeys, attrName, newValue)
            assert getattr(self.missingConfigFileKeys, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.missingConfigFileKeys, attrName, badValue)

            assert getattr(self.missingConfigFileKeys, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.missingConfigFileKeys, attrName)
            assert getattr(self.missingConfigFileKeys, f"check_{attrName}_conformity")() == True

            setattr(self.missingConfigFileKeys, f"_{attrName}", badValue)
            assert getattr(self.missingConfigFileKeys, f"check_{attrName}_conformity")() == False
            assert self.missingConfigFileKeys.check_attributes_conformity() == False
            assert self.missingConfigFileKeys.to_dict() == {}
            assert str(self.missingConfigFileKeys) == "class not conform"

            setattr(self.missingConfigFileKeys, f"_{attrName}", goodValue)
            assert self.missingConfigFileKeys.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.missingConfigFileKeys.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.missingConfigFileKeys.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = MissingConfigFileKeys(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.missingConfigFileKeys
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    """missingKeys tests"""
    def test_missingKeys(self):
        assert MissingConfigFileKeys().missingKeys == []
        assert self.missingConfigFileKeys.missingKeys == ["language"]

        self.missingConfigFileKeys.missingKeys = ["level"]
        assert self.missingConfigFileKeys.missingKeys == ["level"]
        assert self.missingConfigFileKeys.update({"missingKeys": ["name"]}) == True
        assert self.missingConfigFileKeys.to_dict()["missingKeys"] == ["name"]
        assert "missingKeys: ['name']" in str(self.missingConfigFileKeys)

        for badValue in ("name", [1], [{"name": "senna"}]):
            with self.assertRaises(TypeError):
                MissingConfigFileKeys(missingKeys=badValue)
            with self.assertRaises(TypeError):
                self.missingConfigFileKeys.missingKeys = badValue

        assert self.missingConfigFileKeys.missingKeys == ["name"]
        self.missingConfigFileKeys._missingKeys = [1]
        assert self.missingConfigFileKeys.check_missingKeys_conformity() == False
        assert self.missingConfigFileKeys.check_attributes_conformity() == False
        assert self.missingConfigFileKeys.to_dict() == {}
        assert str(self.missingConfigFileKeys) == "class not conform"


    def test_update_and_from_dict_refusals(self):
        data = self.missingConfigFileKeys.to_dict()

        assert self.missingConfigFileKeys.update("not_a_dict") == False
        assert self.missingConfigFileKeys.update({"unknownKey": 1}) == False
        assert self.missingConfigFileKeys.from_dict("not_a_dict") == False

        with mock.patch.object(ConfigFileAccessError, "to_dict", return_value=False):
            assert self.missingConfigFileKeys.to_dict() == {}

        self.missingConfigFileKeys.lock()
        assert self.missingConfigFileKeys.update({"missingKeys": []}) == False
        assert self.missingConfigFileKeys.from_dict(data) == False
        with self.assertRaises(PermissionError):
            self.missingConfigFileKeys.missingKeys = []
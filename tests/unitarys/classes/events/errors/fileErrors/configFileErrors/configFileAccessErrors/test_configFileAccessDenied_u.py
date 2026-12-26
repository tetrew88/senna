"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessDenied import *

class Test_configFileAccessDenied_u(unittest.TestCase):
    """
        testing class of the ConfigFileAccessDenied

            attribute:
                configFileAccessDenied: class to test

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
        self.configFileAccessDenied = ConfigFileAccessDenied(
            id=1,
            accessorName="unauthorizedActor",
            accessType="read",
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
            event="config file access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False,
            classType="ConfigFileAccessDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileAccessDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileAccessDenied, ConfigFileAccessDenied)
        assert isinstance(self.configFileAccessDenied, FileAccessError)
        assert isinstance(self.configFileAccessDenied, ClassAccessError)
        assert isinstance(self.configFileAccessDenied, ClassAccessEvent)
        assert isinstance(self.configFileAccessDenied, ClassError)
        assert isinstance(self.configFileAccessDenied, ConfigFileError)
        assert isinstance(self.configFileAccessDenied, ConfigFileEvent)
        assert isinstance(self.configFileAccessDenied, ClassEvent)
        assert isinstance(self.configFileAccessDenied, Error)
        assert isinstance(self.configFileAccessDenied, Event)
        assert isinstance(self.configFileAccessDenied, MainClass)
        assert isinstance(self.configFileAccessDenied, Exception)

        assert self.configFileAccessDenied.id == 1
        assert self.configFileAccessDenied.accessorName == "unauthorizedActor"
        assert self.configFileAccessDenied.accessType == "read"
        assert self.configFileAccessDenied.targetId == 42
        assert self.configFileAccessDenied.eventType == "configFileAccessError"
        assert self.configFileAccessDenied.event == "config file access denied"
        assert self.configFileAccessDenied.eventCode == 403
        assert self.configFileAccessDenied.eventLevel == 3
        assert self.configFileAccessDenied.classType == "ConfigFileAccessDenied"
        assert self.configFileAccessDenied.className == "ConfigFileAccessDenied"
        assert self.configFileAccessDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = ConfigFileAccessDenied(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.accessorName == ""
        assert defaultErr.accessType == "read"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "configFileAccessError"
        assert defaultErr.event == "config file access denied"
        assert defaultErr.eventCode == 403
        assert defaultErr.eventLevel == 3
        assert defaultErr.classType == "ConfigFileAccessDenied"
        assert defaultErr.isConform == True

        with self.assertRaises(ConfigFileAccessDenied):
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
            ConfigFileAccessDenied(accessorName=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessDenied(accessType=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileAccessDenied.to_dict()
        createdError = ConfigFileAccessDenied.__init_from_dict__(validDict)

        assert isinstance(createdError, ConfigFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert isinstance(createdError, ConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.accessType == "read"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessDenied.__init_from_dict__({"accessorName": "unauthorizedActor"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileAccessDenied.to_json()
        createdError = ConfigFileAccessDenied.__init_from_json__(validJson)

        assert isinstance(createdError, ConfigFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessDenied.__init_from_json__(json.dumps({"accessorName": "unauthorizedActor"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileAccessDenied.to_bytes()
        createdError = ConfigFileAccessDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdError, ConfigFileAccessDenied)
        assert isinstance(createdError, FileAccessError)
        assert createdError.accessorName == "unauthorizedActor"
        assert createdError.eventType == "configFileAccessError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessDenied.__init_from_bytes__(json.dumps({"accessorName": "unauthorizedActor"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileAccessDenied.set_target_from_file, self.configFileAccessDenied.set_target_from_instance):
            self.configFileAccessDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileAccessDenied.targetId == 55
            assert self.configFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.configFileAccessDenied.targetClassName == "CustomFile"
            assert self.configFileAccessDenied.targetClassId == 12
            assert self.configFileAccessDenied.targetClassCode == 0x120
            assert self.configFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.configFileAccessDenied.targetFileName == sourceFile.fileName
            assert self.configFileAccessDenied.targetFileSize == sourceFile.fileSize
            assert self.configFileAccessDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileAccessDenied.targetId == 55
            assert self.configFileAccessDenied.targetFileSize == sourceFile.fileSize

        self.configFileAccessDenied.lock()
        assert self.configFileAccessDenied.set_target_from_file(sourceFile) == False
        assert self.configFileAccessDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileAccessDenied.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileAccessDenied.update({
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
        assert self.configFileAccessDenied.targetFilePath == "data/updated.toml"
        assert self.configFileAccessDenied.targetFileName == "updated.toml"
        assert self.configFileAccessDenied.targetFileSize == 88
        assert self.configFileAccessDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileAccessDenied.targetId == 43
        assert self.configFileAccessDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileAccessDenied(
            accessorName="_identity",
            accessType="read_identity",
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
            event="config file access denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=404,
            eventLevel=2,
            processed=True,
            id=1,
            classType="FileAccessDenied_identity",
            description="instance of config file access denied error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file access denied error_identity",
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
                ConfigFileAccessDenied.__init_from_dict__(instance.to_dict()),
                ConfigFileAccessDenied.__init_from_json__(instance.to_json()),
                ConfigFileAccessDenied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileAccessDenied, FileEvent)
        assert isinstance(self.configFileAccessDenied, FileError)
        assert isinstance(self.configFileAccessDenied, FileAccessError)
        assert isinstance(self.configFileAccessDenied, FileAccessDenied)
        assert isinstance(self.configFileAccessDenied, ConfigFileEvent)
        assert isinstance(self.configFileAccessDenied, ConfigFileError)
        assert isinstance(self.configFileAccessDenied, ConfigFileAccessError)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileAccessDenied.set_target_from_file, self.configFileAccessDenied.set_target_from_instance):
            self.configFileAccessDenied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileAccessDenied.targetClassUuid == sourceFile.uuid
            assert self.configFileAccessDenied.targetFilePath == sourceFile.filePath
            assert self.configFileAccessDenied.targetConfigIsValid == True
            assert self.configFileAccessDenied.targetConfigFormat == "toml"
            assert self.configFileAccessDenied.targetConfigIsComplete == True

            checksum = self.configFileAccessDenied.checksum
            assert setTarget(basicFile) == False
            assert self.configFileAccessDenied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileAccessDenied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileAccessDenied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileAccessDenied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessDenied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileAccessDenied, attrName, newValue)
            assert getattr(self.configFileAccessDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileAccessDenied, attrName, badValue)

            assert getattr(self.configFileAccessDenied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileAccessDenied, attrName)
            assert getattr(self.configFileAccessDenied, f"check_{attrName}_conformity")() == True

            setattr(self.configFileAccessDenied, f"_{attrName}", badValue)
            assert getattr(self.configFileAccessDenied, f"check_{attrName}_conformity")() == False
            assert self.configFileAccessDenied.check_attributes_conformity() == False
            assert self.configFileAccessDenied.to_dict() == {}
            assert str(self.configFileAccessDenied) == "class not conform"

            setattr(self.configFileAccessDenied, f"_{attrName}", goodValue)
            assert self.configFileAccessDenied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileAccessDenied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileAccessDenied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileAccessDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileAccessDenied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileAccessDenied.to_dict()
        checksum = self.configFileAccessDenied.checksum

        assert self.configFileAccessDenied.update("not_a_dict") == False
        assert self.configFileAccessDenied.update({"unknownKey": 1}) == False
        assert self.configFileAccessDenied.from_dict("not_a_dict") == False
        assert self.configFileAccessDenied.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileAccessDenied.checksum == checksum

        with mock.patch.object(FileAccessDenied, "to_dict", return_value=False):
            assert self.configFileAccessDenied.to_dict() == {}
        with mock.patch.object(FileAccessDenied, "from_dict", return_value=False):
            assert self.configFileAccessDenied.from_dict(data) == False
        with mock.patch.object(FileAccessDenied, "check_attributes_conformity", return_value=False):
            assert self.configFileAccessDenied.check_attributes_conformity() == False

        self.configFileAccessDenied.lock()
        assert self.configFileAccessDenied.update({"targetConfigIsValid": False}) == False
        assert self.configFileAccessDenied.from_dict(data) == False
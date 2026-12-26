"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileChecksumVerified import *

class Test_configFileChecksumVerified_u(unittest.TestCase):
    """
        testing class of the ConfigFileChecksumVerified

            attribute:
                configFileChecksumVerified: class to test

            test list:
                class conformity
                creation

                properties:
                    isValid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isValid_conformity
                        check_attributes_conformity

                    verify methods:
                        verify_instance_checksum

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileChecksumVerified = ConfigFileChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="configFileAccessEvent",
            event="config file checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileChecksumVerified, ConfigFileChecksumVerified)
        assert isinstance(self.configFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.configFileChecksumVerified, ClassAccessEvent)
        assert isinstance(self.configFileChecksumVerified, ConfigFileEvent)
        assert isinstance(self.configFileChecksumVerified, ClassEvent)
        assert isinstance(self.configFileChecksumVerified, Event)
        assert isinstance(self.configFileChecksumVerified, MainClass)
        assert isinstance(self.configFileChecksumVerified, Exception)

        assert self.configFileChecksumVerified.id == 1
        assert self.configFileChecksumVerified.isValid == False
        assert self.configFileChecksumVerified.accessorName == "integrity_checker"
        assert self.configFileChecksumVerified.accessType == "verify"
        assert self.configFileChecksumVerified.targetFilePath == "data/report.toml"
        assert self.configFileChecksumVerified.targetFileName == "report.toml"
        assert self.configFileChecksumVerified.targetFileSize == 100
        assert self.configFileChecksumVerified.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileChecksumVerified.targetId == 42
        assert self.configFileChecksumVerified.eventType == "configFileAccessEvent"
        assert self.configFileChecksumVerified.classType == "ConfigFileChecksumVerified"
        assert self.configFileChecksumVerified.className == "ConfigFileChecksumVerified"
        assert self.configFileChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileAccessEvent"
        assert defaultEvt.event == "config file checksum verified"
        assert defaultEvt.classType == "ConfigFileChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileChecksumVerified.to_dict()
        createdEvent = ConfigFileChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileChecksumVerified)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileChecksumVerified.to_json()
        createdEvent = ConfigFileChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileChecksumVerified)
        assert createdEvent.isValid == self.configFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.configFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileChecksumVerified.to_bytes()
        createdEvent = ConfigFileChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileChecksumVerified)
        assert createdEvent.isValid == self.configFileChecksumVerified.isValid
        assert createdEvent.accessorName == self.configFileChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.configFileChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.configFileChecksumVerified.isValid = True
        assert self.configFileChecksumVerified.isValid == True

        self.configFileChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileChecksumVerified.isValid = False
        self.configFileChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.configFileChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.configFileChecksumVerified, "_isValid", new="bad"):
            assert self.configFileChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileChecksumVerified.check_attributes_conformity() == True

        with patch.object(FileAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.configFileChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.configFileChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = ConfigFile(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.configFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.configFileChecksumVerified.targetId == 202
        assert self.configFileChecksumVerified.isValid == True

        assert self.configFileChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.configFileChecksumVerified.isValid == False

        assert self.configFileChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.configFileChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.configFileChecksumVerified._readOnly = True
        assert self.configFileChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.configFileChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.configFileChecksumVerified.update(updateData) == True
        assert self.configFileChecksumVerified.id == 99
        assert self.configFileChecksumVerified.isValid == True
        assert self.configFileChecksumVerified.accessorName == "security_guard"

        assert self.configFileChecksumVerified.update(False) == False
        assert self.configFileChecksumVerified.update({"unknownOnly": 123}) == False

        self.configFileChecksumVerified._readOnly = True
        assert self.configFileChecksumVerified.update(updateData) == False
        self.configFileChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.configFileChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileChecksumVerified, 'check_conformity', return_value=False):
            assert self.configFileChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.configFileChecksumVerified.from_dict(data) == True
        assert self.configFileChecksumVerified.isValid == True

        assert self.configFileChecksumVerified.from_dict(False) == False
        assert self.configFileChecksumVerified.from_dict({"bad": "dict"}) == False

        self.configFileChecksumVerified._readOnly = True
        assert self.configFileChecksumVerified.from_dict(data) == False
        self.configFileChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.configFileChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.configFileChecksumVerified) == "class not conform"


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

        for setTarget in (self.configFileChecksumVerified.set_target_from_file, self.configFileChecksumVerified.set_target_from_instance):
            self.configFileChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileChecksumVerified.targetId == 55
            assert self.configFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.configFileChecksumVerified.targetClassName == "CustomFile"
            assert self.configFileChecksumVerified.targetClassId == 12
            assert self.configFileChecksumVerified.targetClassCode == 0x120
            assert self.configFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.configFileChecksumVerified.targetFileName == sourceFile.fileName
            assert self.configFileChecksumVerified.targetFileSize == sourceFile.fileSize
            assert self.configFileChecksumVerified.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileChecksumVerified.targetId == 55
            assert self.configFileChecksumVerified.targetFileSize == sourceFile.fileSize

        self.configFileChecksumVerified.lock()
        assert self.configFileChecksumVerified.set_target_from_file(sourceFile) == False
        assert self.configFileChecksumVerified.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileChecksumVerified.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileChecksumVerified.update({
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
        assert self.configFileChecksumVerified.targetFilePath == "data/updated.toml"
        assert self.configFileChecksumVerified.targetFileName == "updated.toml"
        assert self.configFileChecksumVerified.targetFileSize == 88
        assert self.configFileChecksumVerified.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileChecksumVerified.targetId == 43
        assert self.configFileChecksumVerified.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.configFileChecksumVerified.checksum

        assert self.configFileChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.configFileChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="fileAccessEvent_identity",
            event="config file checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumVerified_identity",
            description="instance of config file checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file checksum verified event_identity",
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
                ConfigFileChecksumVerified.__init_from_dict__(instance.to_dict()),
                ConfigFileChecksumVerified.__init_from_json__(instance.to_json()),
                ConfigFileChecksumVerified.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileChecksumVerified, FileEvent)
        assert isinstance(self.configFileChecksumVerified, FileAccessEvent)
        assert isinstance(self.configFileChecksumVerified, FileChecksumVerified)
        assert isinstance(self.configFileChecksumVerified, ConfigFileEvent)
        assert isinstance(self.configFileChecksumVerified, ConfigFileAccessEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileChecksumVerified.set_target_from_file, self.configFileChecksumVerified.set_target_from_instance):
            self.configFileChecksumVerified.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileChecksumVerified.targetClassUuid == sourceFile.uuid
            assert self.configFileChecksumVerified.targetFilePath == sourceFile.filePath
            assert self.configFileChecksumVerified.targetConfigIsValid == True
            assert self.configFileChecksumVerified.targetConfigFormat == "toml"
            assert self.configFileChecksumVerified.targetConfigIsComplete == True

            checksum = self.configFileChecksumVerified.checksum
            assert setTarget(basicFile) == False
            assert self.configFileChecksumVerified.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileChecksumVerified()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileChecksumVerified(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileChecksumVerified, attrName, newValue)
            assert getattr(self.configFileChecksumVerified, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileChecksumVerified, attrName, badValue)

            assert getattr(self.configFileChecksumVerified, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileChecksumVerified, attrName)
            assert getattr(self.configFileChecksumVerified, f"check_{attrName}_conformity")() == True

            setattr(self.configFileChecksumVerified, f"_{attrName}", badValue)
            assert getattr(self.configFileChecksumVerified, f"check_{attrName}_conformity")() == False
            assert self.configFileChecksumVerified.check_attributes_conformity() == False
            assert self.configFileChecksumVerified.to_dict() == {}
            assert str(self.configFileChecksumVerified) == "class not conform"

            setattr(self.configFileChecksumVerified, f"_{attrName}", goodValue)
            assert self.configFileChecksumVerified.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileChecksumVerified.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileChecksumVerified.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileChecksumVerified
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileChecksumVerified.to_dict()
        checksum = self.configFileChecksumVerified.checksum

        assert self.configFileChecksumVerified.update("not_a_dict") == False
        assert self.configFileChecksumVerified.update({"unknownKey": 1}) == False
        assert self.configFileChecksumVerified.from_dict("not_a_dict") == False
        assert self.configFileChecksumVerified.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileChecksumVerified.checksum == checksum

        with mock.patch.object(FileChecksumVerified, "to_dict", return_value=False):
            assert self.configFileChecksumVerified.to_dict() == {}
        with mock.patch.object(FileChecksumVerified, "from_dict", return_value=False):
            assert self.configFileChecksumVerified.from_dict(data) == False
        with mock.patch.object(FileChecksumVerified, "check_attributes_conformity", return_value=False):
            assert self.configFileChecksumVerified.check_attributes_conformity() == False

        self.configFileChecksumVerified.lock()
        assert self.configFileChecksumVerified.update({"targetConfigIsValid": False}) == False
        assert self.configFileChecksumVerified.from_dict(data) == False
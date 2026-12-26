"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCloned import *

class Test_configFileCloned_u(unittest.TestCase):
    """
        testing class of the ConfigFileCloned

            attribute:
                configFileCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
        self.configFileCloned = ConfigFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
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
            eventType="configFileLifeCycleEvent",
            event="config file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileCloned, ConfigFileCloned)
        assert isinstance(self.configFileCloned, FileLifeCycleEvent)
        assert isinstance(self.configFileCloned, ClassLifeCycleEvent)
        assert isinstance(self.configFileCloned, ConfigFileEvent)
        assert isinstance(self.configFileCloned, ClassEvent)
        assert isinstance(self.configFileCloned, Event)
        assert isinstance(self.configFileCloned, MainClass)
        assert isinstance(self.configFileCloned, Exception)

        assert self.configFileCloned.id == 1
        assert self.configFileCloned.cloneId == 99
        assert self.configFileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.configFileCloned.targetFilePath == "data/report.toml"
        assert self.configFileCloned.targetFileName == "report.toml"
        assert self.configFileCloned.targetFileSize == 100
        assert self.configFileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileCloned.targetId == 42
        assert self.configFileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileCloned.targetClassName == "TestTargetFile"
        assert self.configFileCloned.targetClassId == 10
        assert self.configFileCloned.targetClassCode == 0x100
        assert self.configFileCloned.eventType == "configFileLifeCycleEvent"
        assert self.configFileCloned.event == "config file cloned"
        assert self.configFileCloned.classType == "ConfigFileCloned"
        assert self.configFileCloned.className == "ConfigFileCloned"
        assert self.configFileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = ConfigFileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "configFileLifeCycleEvent"
        assert defaultFileCloned.event == "config file cloned"
        assert defaultFileCloned.classType == "ConfigFileCloned"
        assert defaultFileCloned.className == "ConfigFileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(ConfigFileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            ConfigFileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            ConfigFileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileCloned.to_dict()
        createdEvent = ConfigFileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "configFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileCloned.to_json()
        createdEvent = ConfigFileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.configFileCloned.id
        assert createdEvent.cloneId == self.configFileCloned.cloneId
        assert createdEvent.cloneUuid == self.configFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileCloned.to_bytes()
        createdEvent = ConfigFileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.configFileCloned.id
        assert createdEvent.cloneId == self.configFileCloned.cloneId
        assert createdEvent.cloneUuid == self.configFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.configFileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.configFileCloned.cloneId = 150
        assert self.configFileCloned.cloneId == 150

        self.configFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileCloned.cloneId = 200
        self.configFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.configFileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.configFileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.configFileCloned.cloneUuid == "new-clone-uuid-9999"

        self.configFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileCloned.cloneUuid = "blocked"
        self.configFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.configFileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.configFileCloned, "_cloneId", new="bad"):
            assert self.configFileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.configFileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.configFileCloned, "_cloneUuid", new=123):
            assert self.configFileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileCloned.check_attributes_conformity() == False

        with patch.object(self.configFileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.configFileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = ConfigFile(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.configFileCloned.set_clone_from_instance(clonedObj) == True
        assert self.configFileCloned.cloneId == 202
        assert self.configFileCloned.cloneUuid == clonedObj.uuid

        assert self.configFileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.configFileCloned._readOnly = True
        assert self.configFileCloned.set_clone_from_instance(clonedObj) == False
        self.configFileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileCloned.update(updateData) == True
        assert self.configFileCloned.id == 99
        assert self.configFileCloned.cloneId == 303
        assert self.configFileCloned.cloneUuid == "updated-clone-uuid"
        assert self.configFileCloned.targetId == 88

        assert self.configFileCloned.update(False) == False
        assert self.configFileCloned.update({"unknownOnly": 123}) == False

        self.configFileCloned._readOnly = True
        assert self.configFileCloned.update(updateData) == False
        self.configFileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.configFileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileCloned, 'check_conformity', return_value=False):
            assert self.configFileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.configFileCloned.from_dict(data) == True
        assert self.configFileCloned.cloneId == 404
        assert self.configFileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.configFileCloned.from_dict(False) == False
        assert self.configFileCloned.from_dict({"bad": "dict"}) == False

        self.configFileCloned._readOnly = True
        assert self.configFileCloned.from_dict(data) == False
        self.configFileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.configFileCloned, 'check_conformity', return_value=False):
            assert str(self.configFileCloned) == "class not conform"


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

        for setTarget in (self.configFileCloned.set_target_from_file, self.configFileCloned.set_target_from_instance):
            self.configFileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileCloned.targetId == 55
            assert self.configFileCloned.targetClassUuid == sourceFile.uuid
            assert self.configFileCloned.targetClassName == "CustomFile"
            assert self.configFileCloned.targetClassId == 12
            assert self.configFileCloned.targetClassCode == 0x120
            assert self.configFileCloned.targetFilePath == sourceFile.filePath
            assert self.configFileCloned.targetFileName == sourceFile.fileName
            assert self.configFileCloned.targetFileSize == sourceFile.fileSize
            assert self.configFileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileCloned.targetId == 55
            assert self.configFileCloned.targetFileSize == sourceFile.fileSize

        self.configFileCloned.lock()
        assert self.configFileCloned.set_target_from_file(sourceFile) == False
        assert self.configFileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileCloned.update({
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
        assert self.configFileCloned.targetFilePath == "data/updated.toml"
        assert self.configFileCloned.targetFileName == "updated.toml"
        assert self.configFileCloned.targetFileSize == 88
        assert self.configFileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileCloned.targetId == 43
        assert self.configFileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.configFileCloned.checksum

        assert self.configFileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.configFileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileCloned(
            cloneId=1,
            cloneUuid="_identity",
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
            eventType="fileLifeCycleEvent_identity",
            event="config file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of config file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file cloned event_identity",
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
                ConfigFileCloned.__init_from_dict__(instance.to_dict()),
                ConfigFileCloned.__init_from_json__(instance.to_json()),
                ConfigFileCloned.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileCloned, FileEvent)
        assert isinstance(self.configFileCloned, FileLifeCycleEvent)
        assert isinstance(self.configFileCloned, FileCloned)
        assert isinstance(self.configFileCloned, ConfigFileEvent)
        assert isinstance(self.configFileCloned, ConfigFileLifeCycleEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileCloned.set_target_from_file, self.configFileCloned.set_target_from_instance):
            self.configFileCloned.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileCloned.targetClassUuid == sourceFile.uuid
            assert self.configFileCloned.targetFilePath == sourceFile.filePath
            assert self.configFileCloned.targetConfigIsValid == True
            assert self.configFileCloned.targetConfigFormat == "toml"
            assert self.configFileCloned.targetConfigIsComplete == True

            checksum = self.configFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.configFileCloned.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileCloned()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileCloned(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileCloned(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileCloned(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileCloned, attrName, newValue)
            assert getattr(self.configFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileCloned, attrName, badValue)

            assert getattr(self.configFileCloned, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileCloned, attrName)
            assert getattr(self.configFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.configFileCloned, f"_{attrName}", badValue)
            assert getattr(self.configFileCloned, f"check_{attrName}_conformity")() == False
            assert self.configFileCloned.check_attributes_conformity() == False
            assert self.configFileCloned.to_dict() == {}
            assert str(self.configFileCloned) == "class not conform"

            setattr(self.configFileCloned, f"_{attrName}", goodValue)
            assert self.configFileCloned.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileCloned.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileCloned.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileCloned
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileCloned.to_dict()
        checksum = self.configFileCloned.checksum

        assert self.configFileCloned.update("not_a_dict") == False
        assert self.configFileCloned.update({"unknownKey": 1}) == False
        assert self.configFileCloned.from_dict("not_a_dict") == False
        assert self.configFileCloned.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileCloned.checksum == checksum

        with mock.patch.object(FileCloned, "to_dict", return_value=False):
            assert self.configFileCloned.to_dict() == {}
        with mock.patch.object(FileCloned, "from_dict", return_value=False):
            assert self.configFileCloned.from_dict(data) == False
        with mock.patch.object(FileCloned, "check_attributes_conformity", return_value=False):
            assert self.configFileCloned.check_attributes_conformity() == False

        self.configFileCloned.lock()
        assert self.configFileCloned.update({"targetConfigIsValid": False}) == False
        assert self.configFileCloned.from_dict(data) == False


    def test_basic_file_clone_is_refused(self):
        checksum = self.configFileCloned.checksum
        assert self.configFileCloned.set_clone_from_instance(File(id=2)) == False
        assert self.configFileCloned.checksum == checksum

        assert self.configFileCloned.set_clone_from_instance(ConfigFile(id=2)) == True
        assert self.configFileCloned.cloneId == 2
        self.configFileCloned.lock()
        assert self.configFileCloned.set_clone_from_instance(ConfigFile(id=3)) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileMetadataEvent import *

class Test_configFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileMetadataEvent

            attribute:
                configFileMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
                        check_attributes_conformity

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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileMetadataEvent = ConfigFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="configFileMetadataEvent",
            event="config file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileMetadataEvent, ConfigFileMetadataEvent)
        assert isinstance(self.configFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.configFileMetadataEvent, ConfigFileEvent)
        assert isinstance(self.configFileMetadataEvent, ClassEvent)
        assert isinstance(self.configFileMetadataEvent, Event)
        assert isinstance(self.configFileMetadataEvent, MainClass)
        assert isinstance(self.configFileMetadataEvent, Exception)

        assert self.configFileMetadataEvent.id == 1
        assert self.configFileMetadataEvent.metadataField == "extraData"
        assert self.configFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.configFileMetadataEvent.targetFilePath == "data/report.toml"
        assert self.configFileMetadataEvent.targetFileName == "report.toml"
        assert self.configFileMetadataEvent.targetFileSize == 100
        assert self.configFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileMetadataEvent.targetId == 42
        assert self.configFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileMetadataEvent.eventType == "configFileMetadataEvent"
        assert self.configFileMetadataEvent.classType == "ConfigFileMetadataEvent"
        assert self.configFileMetadataEvent.className == "ConfigFileMetadataEvent"
        assert self.configFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ConfigFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "configFileMetadataEvent"
        assert defaultEvent.event == "config file metadata event"
        assert defaultEvent.classType == "ConfigFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ConfigFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileMetadataEvent.to_dict()
        createdEvent = ConfigFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileMetadataEvent.to_json()
        createdEvent = ConfigFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileMetadataEvent)
        assert createdEvent.metadataField == self.configFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.configFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileMetadataEvent.to_bytes()
        createdEvent = ConfigFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileMetadataEvent)
        assert createdEvent.metadataField == self.configFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.configFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.configFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.configFileMetadataEvent.metadataField = "description"
        assert self.configFileMetadataEvent.metadataField == "description"

        self.configFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileMetadataEvent.metadataField = "blocked"
        self.configFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.configFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.configFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.configFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.configFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileMetadataEvent.modifiedKeys = ["blocked"]
        self.configFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.configFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.configFileMetadataEvent, "_metadataField", new=123):
            assert self.configFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.configFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.configFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.configFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.configFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.configFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileMetadataEvent.update(updateData) == True
        assert self.configFileMetadataEvent.id == 99
        assert self.configFileMetadataEvent.metadataField == "sourceName"
        assert self.configFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.configFileMetadataEvent.targetId == 88

        assert self.configFileMetadataEvent.update(False) == False
        assert self.configFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.configFileMetadataEvent._readOnly = True
        assert self.configFileMetadataEvent.update(updateData) == False
        self.configFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.configFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.configFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.configFileMetadataEvent.from_dict(data) == True
        assert self.configFileMetadataEvent.metadataField == "description"
        assert self.configFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.configFileMetadataEvent.from_dict(False) == False
        assert self.configFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.configFileMetadataEvent._readOnly = True
        assert self.configFileMetadataEvent.from_dict(data) == False
        self.configFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.configFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.configFileMetadataEvent) == "class not conform"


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

        for setTarget in (self.configFileMetadataEvent.set_target_from_file, self.configFileMetadataEvent.set_target_from_instance):
            self.configFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileMetadataEvent.targetId == 55
            assert self.configFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileMetadataEvent.targetClassName == "CustomFile"
            assert self.configFileMetadataEvent.targetClassId == 12
            assert self.configFileMetadataEvent.targetClassCode == 0x120
            assert self.configFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.configFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.configFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileMetadataEvent.targetId == 55
            assert self.configFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.configFileMetadataEvent.lock()
        assert self.configFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.configFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileMetadataEvent.update({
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
        assert self.configFileMetadataEvent.targetFilePath == "data/updated.toml"
        assert self.configFileMetadataEvent.targetFileName == "updated.toml"
        assert self.configFileMetadataEvent.targetFileSize == 88
        assert self.configFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileMetadataEvent.targetId == 43
        assert self.configFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileMetadataEvent, attrName, new=badValue):
                assert self.configFileMetadataEvent.check_attributes_conformity() == False
                assert self.configFileMetadataEvent.to_dict() == {}
                assert str(self.configFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileMetadataEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="config file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of config file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file metadata event_identity",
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
                ConfigFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileMetadataEvent.__init_from_json__(instance.to_json()),
                ConfigFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = ConfigFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileMetadataEvent, FileEvent)
        assert isinstance(self.configFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.configFileMetadataEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileMetadataEvent.set_target_from_file, self.configFileMetadataEvent.set_target_from_instance):
            self.configFileMetadataEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.configFileMetadataEvent.targetConfigIsValid == True
            assert self.configFileMetadataEvent.targetConfigFormat == "toml"
            assert self.configFileMetadataEvent.targetConfigIsComplete == True

            checksum = self.configFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileMetadataEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileMetadataEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileMetadataEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileMetadataEvent, attrName, newValue)
            assert getattr(self.configFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileMetadataEvent, attrName, badValue)

            assert getattr(self.configFileMetadataEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileMetadataEvent, attrName)
            assert getattr(self.configFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileMetadataEvent.check_attributes_conformity() == False
            assert self.configFileMetadataEvent.to_dict() == {}
            assert str(self.configFileMetadataEvent) == "class not conform"

            setattr(self.configFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.configFileMetadataEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileMetadataEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileMetadataEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileMetadataEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileMetadataEvent.to_dict()
        checksum = self.configFileMetadataEvent.checksum

        assert self.configFileMetadataEvent.update("not_a_dict") == False
        assert self.configFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.configFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.configFileMetadataEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileMetadataEvent.checksum == checksum

        with mock.patch.object(FileMetadataEvent, "to_dict", return_value=False):
            assert self.configFileMetadataEvent.to_dict() == {}
        with mock.patch.object(FileMetadataEvent, "from_dict", return_value=False):
            assert self.configFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(FileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileMetadataEvent.check_attributes_conformity() == False

        self.configFileMetadataEvent.lock()
        assert self.configFileMetadataEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileMetadataEvent.from_dict(data) == False
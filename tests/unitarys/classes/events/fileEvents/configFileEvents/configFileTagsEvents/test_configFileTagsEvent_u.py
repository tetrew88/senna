"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsEvent import *

class Test_configFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileTagsEvent

            attribute:
                configFileTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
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
        self.configFileTagsEvent = ConfigFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="configFileTagsEvent",
            event="config file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileTagsEvent, ConfigFileTagsEvent)
        assert isinstance(self.configFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.configFileTagsEvent, ConfigFileEvent)
        assert isinstance(self.configFileTagsEvent, ClassEvent)
        assert isinstance(self.configFileTagsEvent, Event)
        assert isinstance(self.configFileTagsEvent, MainClass)
        assert isinstance(self.configFileTagsEvent, Exception)

        assert self.configFileTagsEvent.id == 1
        assert self.configFileTagsEvent.tagAction == "added"
        assert self.configFileTagsEvent.targetTag == "critical_sensor"
        assert self.configFileTagsEvent.targetFilePath == "data/report.toml"
        assert self.configFileTagsEvent.targetFileName == "report.toml"
        assert self.configFileTagsEvent.targetFileSize == 100
        assert self.configFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileTagsEvent.targetId == 42
        assert self.configFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.configFileTagsEvent.targetClassId == 10
        assert self.configFileTagsEvent.targetClassCode == 0x100
        assert self.configFileTagsEvent.eventType == "configFileTagsEvent"
        assert self.configFileTagsEvent.event == "config file tags event"
        assert self.configFileTagsEvent.classType == "ConfigFileTagsEvent"
        assert self.configFileTagsEvent.className == "ConfigFileTagsEvent"
        assert self.configFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = ConfigFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "configFileTagsEvent"
        assert defaultFileTagsEvent.event == "config file tags event"
        assert defaultFileTagsEvent.classType == "ConfigFileTagsEvent"
        assert defaultFileTagsEvent.className == "ConfigFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(ConfigFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileTagsEvent.to_dict()
        createdEvent = ConfigFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ConfigFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileTagsEvent.to_json()
        createdEvent = ConfigFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileTagsEvent)
        assert createdEvent.id == self.configFileTagsEvent.id
        assert createdEvent.tagAction == self.configFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.configFileTagsEvent.targetTag
        assert createdEvent.targetId == self.configFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ConfigFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileTagsEvent.to_bytes()
        createdEvent = ConfigFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileTagsEvent)
        assert createdEvent.id == self.configFileTagsEvent.id
        assert createdEvent.tagAction == self.configFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.configFileTagsEvent.targetTag
        assert createdEvent.targetId == self.configFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ConfigFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.configFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.configFileTagsEvent.tagAction = "removed"
        assert self.configFileTagsEvent.tagAction == "removed"

        self.configFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileTagsEvent.tagAction = "updated"
        self.configFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.configFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.configFileTagsEvent.targetTag = "maintenance_mode"
        assert self.configFileTagsEvent.targetTag == "maintenance_mode"

        self.configFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileTagsEvent.targetTag = "blocked"
        self.configFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.configFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.configFileTagsEvent, "_tagAction", new=123):
            assert self.configFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.configFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.configFileTagsEvent, "_targetTag", new=123):
            assert self.configFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.configFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.configFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileTagsEvent.update(updateData) == True
        assert self.configFileTagsEvent.id == 99
        assert self.configFileTagsEvent.tagAction == "removed"
        assert self.configFileTagsEvent.targetTag == "obsolete_tag"
        assert self.configFileTagsEvent.targetId == 88

        assert self.configFileTagsEvent.update(False) == False
        assert self.configFileTagsEvent.update({"unknownOnly": 123}) == False

        self.configFileTagsEvent._readOnly = True
        assert self.configFileTagsEvent.update(updateData) == False
        self.configFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.configFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileTagsEvent, 'check_conformity', return_value=False):
            assert self.configFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.configFileTagsEvent.from_dict(data) == True
        assert self.configFileTagsEvent.tagAction == "updated"
        assert self.configFileTagsEvent.targetTag == "new_tag"

        assert self.configFileTagsEvent.from_dict(False) == False
        assert self.configFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.configFileTagsEvent._readOnly = True
        assert self.configFileTagsEvent.from_dict(data) == False
        self.configFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.configFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.configFileTagsEvent) == "class not conform"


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

        for setTarget in (self.configFileTagsEvent.set_target_from_file, self.configFileTagsEvent.set_target_from_instance):
            self.configFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileTagsEvent.targetId == 55
            assert self.configFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileTagsEvent.targetClassName == "CustomFile"
            assert self.configFileTagsEvent.targetClassId == 12
            assert self.configFileTagsEvent.targetClassCode == 0x120
            assert self.configFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.configFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.configFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileTagsEvent.targetId == 55
            assert self.configFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.configFileTagsEvent.lock()
        assert self.configFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.configFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileTagsEvent.update({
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
        assert self.configFileTagsEvent.targetFilePath == "data/updated.toml"
        assert self.configFileTagsEvent.targetFileName == "updated.toml"
        assert self.configFileTagsEvent.targetFileSize == 88
        assert self.configFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileTagsEvent.targetId == 43
        assert self.configFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileTagsEvent, attrName, new=badValue):
                assert self.configFileTagsEvent.check_attributes_conformity() == False
                assert self.configFileTagsEvent.to_dict() == {}
                assert str(self.configFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileTagsEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsEvent_identity",
            event="config file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of config file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file tags event_identity",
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
                ConfigFileTagsEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileTagsEvent.__init_from_json__(instance.to_json()),
                ConfigFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileTagsEvent, FileEvent)
        assert isinstance(self.configFileTagsEvent, FileTagsEvent)
        assert isinstance(self.configFileTagsEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileTagsEvent.set_target_from_file, self.configFileTagsEvent.set_target_from_instance):
            self.configFileTagsEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.configFileTagsEvent.targetConfigIsValid == True
            assert self.configFileTagsEvent.targetConfigFormat == "toml"
            assert self.configFileTagsEvent.targetConfigIsComplete == True

            checksum = self.configFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileTagsEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileTagsEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileTagsEvent, attrName, newValue)
            assert getattr(self.configFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileTagsEvent, attrName, badValue)

            assert getattr(self.configFileTagsEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileTagsEvent, attrName)
            assert getattr(self.configFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileTagsEvent.check_attributes_conformity() == False
            assert self.configFileTagsEvent.to_dict() == {}
            assert str(self.configFileTagsEvent) == "class not conform"

            setattr(self.configFileTagsEvent, f"_{attrName}", goodValue)
            assert self.configFileTagsEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileTagsEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileTagsEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileTagsEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileTagsEvent.to_dict()
        checksum = self.configFileTagsEvent.checksum

        assert self.configFileTagsEvent.update("not_a_dict") == False
        assert self.configFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.configFileTagsEvent.from_dict("not_a_dict") == False
        assert self.configFileTagsEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileTagsEvent.checksum == checksum

        with mock.patch.object(FileTagsEvent, "to_dict", return_value=False):
            assert self.configFileTagsEvent.to_dict() == {}
        with mock.patch.object(FileTagsEvent, "from_dict", return_value=False):
            assert self.configFileTagsEvent.from_dict(data) == False
        with mock.patch.object(FileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileTagsEvent.check_attributes_conformity() == False

        self.configFileTagsEvent.lock()
        assert self.configFileTagsEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileTagsEvent.from_dict(data) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileUnlocked import *

class Test_jsonConfigFileUnlocked_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileUnlocked

            attribute:
                jsonConfigFileUnlocked: class to test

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
        self.jsonConfigFileUnlocked = JsonConfigFileUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileUnlocked",
            event="json config file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileUnlocked, JsonConfigFileUnlocked)
        assert isinstance(self.jsonConfigFileUnlocked, FileStateChanged)
        assert isinstance(self.jsonConfigFileUnlocked, FileStateEvent)
        assert isinstance(self.jsonConfigFileUnlocked, ClassStateEvent)
        assert isinstance(self.jsonConfigFileUnlocked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileUnlocked, ClassEvent)
        assert isinstance(self.jsonConfigFileUnlocked, Event)
        assert isinstance(self.jsonConfigFileUnlocked, MainClass)
        assert isinstance(self.jsonConfigFileUnlocked, Exception)

        assert self.jsonConfigFileUnlocked.id == 1
        assert self.jsonConfigFileUnlocked.stateName == "readOnly"
        assert self.jsonConfigFileUnlocked.oldState == "True"
        assert self.jsonConfigFileUnlocked.newState == "False"
        assert self.jsonConfigFileUnlocked.targetFilePath == "data/report.json"
        assert self.jsonConfigFileUnlocked.targetFileName == "report.json"
        assert self.jsonConfigFileUnlocked.targetFileSize == 100
        assert self.jsonConfigFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileUnlocked.targetId == 42
        assert self.jsonConfigFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileUnlocked.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileUnlocked.targetClassId == 10
        assert self.jsonConfigFileUnlocked.targetClassCode == 0x100
        assert self.jsonConfigFileUnlocked.eventType == "jsonConfigFileUnlocked"
        assert self.jsonConfigFileUnlocked.event == "json config file unlocked"
        assert self.jsonConfigFileUnlocked.classType == "JsonConfigFileUnlocked"
        assert self.jsonConfigFileUnlocked.className == "JsonConfigFileUnlocked"
        assert self.jsonConfigFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = JsonConfigFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "jsonConfigFileStateEvent"
        assert defaultFileUnlocked.event == "json config file unlocked"
        assert defaultFileUnlocked.classType == "JsonConfigFileUnlocked"
        assert defaultFileUnlocked.className == "JsonConfigFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(JsonConfigFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileUnlocked.to_dict()
        createdEvent = JsonConfigFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonConfigFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileUnlocked.to_json()
        createdEvent = JsonConfigFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonConfigFileUnlocked.id
        assert createdEvent.stateName == self.jsonConfigFileUnlocked.stateName
        assert createdEvent.oldState == self.jsonConfigFileUnlocked.oldState
        assert createdEvent.newState == self.jsonConfigFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileUnlocked.to_bytes()
        createdEvent = JsonConfigFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonConfigFileUnlocked.id
        assert createdEvent.stateName == self.jsonConfigFileUnlocked.stateName
        assert createdEvent.oldState == self.jsonConfigFileUnlocked.oldState
        assert createdEvent.newState == self.jsonConfigFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileUnlocked.set_target_from_file, self.jsonConfigFileUnlocked.set_target_from_instance):
            self.jsonConfigFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUnlocked.targetId == 55
            assert self.jsonConfigFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUnlocked.targetClassName == "CustomFile"
            assert self.jsonConfigFileUnlocked.targetClassId == 12
            assert self.jsonConfigFileUnlocked.targetClassCode == 0x120
            assert self.jsonConfigFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUnlocked.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileUnlocked.targetId == 55
            assert self.jsonConfigFileUnlocked.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileUnlocked.lock()
        assert self.jsonConfigFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileUnlocked.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileUnlocked.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileUnlocked.targetFileName == "updated.json"
        assert self.jsonConfigFileUnlocked.targetFileSize == 88
        assert self.jsonConfigFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileUnlocked.targetId == 43
        assert self.jsonConfigFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileStateEvent_identity",
            event="json config file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of json config file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file unlocked event_identity",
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
                JsonConfigFileUnlocked.__init_from_dict__(instance.to_dict()),
                JsonConfigFileUnlocked.__init_from_json__(instance.to_json()),
                JsonConfigFileUnlocked.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonConfigFileUnlocked, FileEvent)
        assert isinstance(self.jsonConfigFileUnlocked, FileStateEvent)
        assert isinstance(self.jsonConfigFileUnlocked, FileStateChanged)
        assert isinstance(self.jsonConfigFileUnlocked, FileUnlocked)
        assert isinstance(self.jsonConfigFileUnlocked, JsonFileEvent)
        assert isinstance(self.jsonConfigFileUnlocked, JsonFileStateEvent)
        assert isinstance(self.jsonConfigFileUnlocked, JsonFileStateChanged)
        assert isinstance(self.jsonConfigFileUnlocked, JsonFileUnlocked)
        assert isinstance(self.jsonConfigFileUnlocked, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileUnlocked, ConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileUnlocked, ConfigFileStateChanged)
        assert isinstance(self.jsonConfigFileUnlocked, ConfigFileUnlocked)
        assert isinstance(self.jsonConfigFileUnlocked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileUnlocked, JsonConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileUnlocked, JsonConfigFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileUnlocked.set_target_from_file, self.jsonConfigFileUnlocked.set_target_from_instance):
            self.jsonConfigFileUnlocked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUnlocked.targetJsonIsValid == True
            assert self.jsonConfigFileUnlocked.targetJsonRootType == "object"
            assert self.jsonConfigFileUnlocked.targetJsonLength == 2

            checksum = self.jsonConfigFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileUnlocked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileUnlocked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileUnlocked, attrName, newValue)
            assert getattr(self.jsonConfigFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileUnlocked, attrName, badValue)

            assert getattr(self.jsonConfigFileUnlocked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileUnlocked, attrName)
            assert getattr(self.jsonConfigFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileUnlocked.check_attributes_conformity() == False
            assert self.jsonConfigFileUnlocked.to_dict() == {}
            assert str(self.jsonConfigFileUnlocked) == "class not conform"

            setattr(self.jsonConfigFileUnlocked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileUnlocked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileUnlocked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileUnlocked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileUnlocked
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileUnlocked.set_target_from_file, self.jsonConfigFileUnlocked.set_target_from_instance):
            self.jsonConfigFileUnlocked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUnlocked.targetConfigIsValid == True
            assert self.jsonConfigFileUnlocked.targetConfigFormat == "json"
            assert self.jsonConfigFileUnlocked.targetConfigIsComplete == True

            checksum = self.jsonConfigFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileUnlocked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileUnlocked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUnlocked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileUnlocked, attrName, newValue)
            assert getattr(self.jsonConfigFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileUnlocked, attrName, badValue)

            assert getattr(self.jsonConfigFileUnlocked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileUnlocked, attrName)
            assert getattr(self.jsonConfigFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileUnlocked.check_attributes_conformity() == False
            assert self.jsonConfigFileUnlocked.to_dict() == {}
            assert str(self.jsonConfigFileUnlocked) == "class not conform"

            setattr(self.jsonConfigFileUnlocked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileUnlocked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileUnlocked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileUnlocked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileUnlocked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileUnlocked.to_dict()
        checksum = self.jsonConfigFileUnlocked.checksum

        assert self.jsonConfigFileUnlocked.update("not_a_dict") == False
        assert self.jsonConfigFileUnlocked.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileUnlocked.from_dict("not_a_dict") == False
        assert self.jsonConfigFileUnlocked.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileUnlocked.checksum == checksum

        with mock.patch.object(JsonFileUnlocked, "to_dict", return_value=False):
            assert self.jsonConfigFileUnlocked.to_dict() == {}
        with mock.patch.object(JsonFileUnlocked, "from_dict", return_value=False):
            assert self.jsonConfigFileUnlocked.from_dict(data) == False
        with mock.patch.object(JsonFileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileUnlocked.check_attributes_conformity() == False

        self.jsonConfigFileUnlocked.lock()
        assert self.jsonConfigFileUnlocked.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileUnlocked.from_dict(data) == False
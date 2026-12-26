"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagRemoved import *

class Test_jsonConfigFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileTagRemoved

            attribute:
                jsonConfigFileTagRemoved: class to test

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
        self.jsonConfigFileTagRemoved = JsonConfigFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="jsonConfigFileTagRemoved",
            event="json config file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileTagRemoved, JsonConfigFileTagRemoved)
        assert isinstance(self.jsonConfigFileTagRemoved, FileTagsEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, ClassEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, Event)
        assert isinstance(self.jsonConfigFileTagRemoved, MainClass)
        assert isinstance(self.jsonConfigFileTagRemoved, Exception)

        assert self.jsonConfigFileTagRemoved.id == 1
        assert self.jsonConfigFileTagRemoved.targetTag == "deprecated_tag"
        assert self.jsonConfigFileTagRemoved.tagAction == "removed"
        assert self.jsonConfigFileTagRemoved.targetFilePath == "data/report.json"
        assert self.jsonConfigFileTagRemoved.targetFileName == "report.json"
        assert self.jsonConfigFileTagRemoved.targetFileSize == 100
        assert self.jsonConfigFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileTagRemoved.targetId == 42
        assert self.jsonConfigFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileTagRemoved.targetClassId == 10
        assert self.jsonConfigFileTagRemoved.targetClassCode == 0x100
        assert self.jsonConfigFileTagRemoved.eventType == "jsonConfigFileTagRemoved"
        assert self.jsonConfigFileTagRemoved.event == "json config file tag removed"
        assert self.jsonConfigFileTagRemoved.classType == "JsonConfigFileTagRemoved"
        assert self.jsonConfigFileTagRemoved.className == "JsonConfigFileTagRemoved"
        assert self.jsonConfigFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = JsonConfigFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "jsonConfigFileTagsEvent"
        assert defaultFileTagRemoved.event == "json config file tag removed"
        assert defaultFileTagRemoved.classType == "JsonConfigFileTagRemoved"
        assert defaultFileTagRemoved.className == "JsonConfigFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(JsonConfigFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileTagRemoved.to_dict()
        createdEvent = JsonConfigFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonConfigFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileTagRemoved.to_json()
        createdEvent = JsonConfigFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonConfigFileTagRemoved.id
        assert createdEvent.targetTag == self.jsonConfigFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.jsonConfigFileTagRemoved.tagAction
        assert createdEvent.targetId == self.jsonConfigFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileTagRemoved.to_bytes()
        createdEvent = JsonConfigFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonConfigFileTagRemoved.id
        assert createdEvent.targetTag == self.jsonConfigFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.jsonConfigFileTagRemoved.tagAction
        assert createdEvent.targetId == self.jsonConfigFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileTagRemoved.set_target_from_file, self.jsonConfigFileTagRemoved.set_target_from_instance):
            self.jsonConfigFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagRemoved.targetId == 55
            assert self.jsonConfigFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagRemoved.targetClassName == "CustomFile"
            assert self.jsonConfigFileTagRemoved.targetClassId == 12
            assert self.jsonConfigFileTagRemoved.targetClassCode == 0x120
            assert self.jsonConfigFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileTagRemoved.targetId == 55
            assert self.jsonConfigFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileTagRemoved.lock()
        assert self.jsonConfigFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileTagRemoved.update({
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
        assert self.jsonConfigFileTagRemoved.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileTagRemoved.targetFileName == "updated.json"
        assert self.jsonConfigFileTagRemoved.targetFileSize == 88
        assert self.jsonConfigFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileTagRemoved.targetId == 43
        assert self.jsonConfigFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="fileTagsEvent_identity",
            event="json config file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of json config file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file tag removed event_identity",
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
                JsonConfigFileTagRemoved.__init_from_dict__(instance.to_dict()),
                JsonConfigFileTagRemoved.__init_from_json__(instance.to_json()),
                JsonConfigFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileTagRemoved, FileEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, FileTagsEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, FileTagRemoved)
        assert isinstance(self.jsonConfigFileTagRemoved, JsonFileEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, JsonFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, JsonFileTagRemoved)
        assert isinstance(self.jsonConfigFileTagRemoved, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, ConfigFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, ConfigFileTagRemoved)
        assert isinstance(self.jsonConfigFileTagRemoved, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagRemoved, JsonConfigFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileTagRemoved.set_target_from_file, self.jsonConfigFileTagRemoved.set_target_from_instance):
            self.jsonConfigFileTagRemoved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagRemoved.targetJsonIsValid == True
            assert self.jsonConfigFileTagRemoved.targetJsonRootType == "object"
            assert self.jsonConfigFileTagRemoved.targetJsonLength == 2

            checksum = self.jsonConfigFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTagRemoved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileTagRemoved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileTagRemoved, attrName, newValue)
            assert getattr(self.jsonConfigFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTagRemoved, attrName, badValue)

            assert getattr(self.jsonConfigFileTagRemoved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileTagRemoved, attrName)
            assert getattr(self.jsonConfigFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTagRemoved.check_attributes_conformity() == False
            assert self.jsonConfigFileTagRemoved.to_dict() == {}
            assert str(self.jsonConfigFileTagRemoved) == "class not conform"

            setattr(self.jsonConfigFileTagRemoved, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTagRemoved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileTagRemoved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileTagRemoved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTagRemoved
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

        for setTarget in (self.jsonConfigFileTagRemoved.set_target_from_file, self.jsonConfigFileTagRemoved.set_target_from_instance):
            self.jsonConfigFileTagRemoved.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagRemoved.targetConfigIsValid == True
            assert self.jsonConfigFileTagRemoved.targetConfigFormat == "json"
            assert self.jsonConfigFileTagRemoved.targetConfigIsComplete == True

            checksum = self.jsonConfigFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTagRemoved.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileTagRemoved()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagRemoved(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileTagRemoved, attrName, newValue)
            assert getattr(self.jsonConfigFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTagRemoved, attrName, badValue)

            assert getattr(self.jsonConfigFileTagRemoved, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileTagRemoved, attrName)
            assert getattr(self.jsonConfigFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTagRemoved.check_attributes_conformity() == False
            assert self.jsonConfigFileTagRemoved.to_dict() == {}
            assert str(self.jsonConfigFileTagRemoved) == "class not conform"

            setattr(self.jsonConfigFileTagRemoved, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTagRemoved.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileTagRemoved.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileTagRemoved.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTagRemoved
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileTagRemoved.to_dict()
        checksum = self.jsonConfigFileTagRemoved.checksum

        assert self.jsonConfigFileTagRemoved.update("not_a_dict") == False
        assert self.jsonConfigFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileTagRemoved.from_dict("not_a_dict") == False
        assert self.jsonConfigFileTagRemoved.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTagRemoved.checksum == checksum

        with mock.patch.object(JsonFileTagRemoved, "to_dict", return_value=False):
            assert self.jsonConfigFileTagRemoved.to_dict() == {}
        with mock.patch.object(JsonFileTagRemoved, "from_dict", return_value=False):
            assert self.jsonConfigFileTagRemoved.from_dict(data) == False
        with mock.patch.object(JsonFileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileTagRemoved.check_attributes_conformity() == False

        self.jsonConfigFileTagRemoved.lock()
        assert self.jsonConfigFileTagRemoved.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTagRemoved.from_dict(data) == False
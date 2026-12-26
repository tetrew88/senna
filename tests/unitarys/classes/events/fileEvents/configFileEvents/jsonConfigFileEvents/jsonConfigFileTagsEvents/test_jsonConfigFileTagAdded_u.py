"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagAdded import *

class Test_jsonConfigFileTagAdded_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileTagAdded

            attribute:
                jsonConfigFileTagAdded: class to test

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
        self.jsonConfigFileTagAdded = JsonConfigFileTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="jsonConfigFileTagAdded",
            event="json config file tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileTagAdded, JsonConfigFileTagAdded)
        assert isinstance(self.jsonConfigFileTagAdded, FileTagsEvent)
        assert isinstance(self.jsonConfigFileTagAdded, ClassTagsEvent)
        assert isinstance(self.jsonConfigFileTagAdded, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagAdded, ClassEvent)
        assert isinstance(self.jsonConfigFileTagAdded, Event)
        assert isinstance(self.jsonConfigFileTagAdded, MainClass)
        assert isinstance(self.jsonConfigFileTagAdded, Exception)

        assert self.jsonConfigFileTagAdded.id == 1
        assert self.jsonConfigFileTagAdded.targetTag == "production_ready"
        assert self.jsonConfigFileTagAdded.tagAction == "added"
        assert self.jsonConfigFileTagAdded.targetFilePath == "data/report.json"
        assert self.jsonConfigFileTagAdded.targetFileName == "report.json"
        assert self.jsonConfigFileTagAdded.targetFileSize == 100
        assert self.jsonConfigFileTagAdded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileTagAdded.targetId == 42
        assert self.jsonConfigFileTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileTagAdded.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileTagAdded.targetClassId == 10
        assert self.jsonConfigFileTagAdded.targetClassCode == 0x100
        assert self.jsonConfigFileTagAdded.eventType == "jsonConfigFileTagAdded"
        assert self.jsonConfigFileTagAdded.event == "json config file tag added"
        assert self.jsonConfigFileTagAdded.classType == "JsonConfigFileTagAdded"
        assert self.jsonConfigFileTagAdded.className == "JsonConfigFileTagAdded"
        assert self.jsonConfigFileTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagAdded = JsonConfigFileTagAdded(readOnly=False)
        assert defaultFileTagAdded.id == 0
        assert defaultFileTagAdded.targetTag == ""
        assert defaultFileTagAdded.tagAction == "added"
        assert defaultFileTagAdded.targetId == 0
        assert defaultFileTagAdded.targetClassUuid == ""
        assert defaultFileTagAdded.eventType == "jsonConfigFileTagsEvent"
        assert defaultFileTagAdded.event == "json config file tag added"
        assert defaultFileTagAdded.classType == "JsonConfigFileTagAdded"
        assert defaultFileTagAdded.className == "JsonConfigFileTagAdded"
        assert defaultFileTagAdded.isConform == True

        with self.assertRaises(JsonConfigFileTagAdded):
            raise defaultFileTagAdded

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagAdded
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFileTagAdded

        with self.assertRaises(Event):
            raise defaultFileTagAdded

        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileTagAdded.to_dict()
        createdEvent = JsonConfigFileTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileTagAdded)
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
        assert createdEvent.eventType == "jsonConfigFileTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileTagAdded.to_json()
        createdEvent = JsonConfigFileTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonConfigFileTagAdded.id
        assert createdEvent.targetTag == self.jsonConfigFileTagAdded.targetTag
        assert createdEvent.tagAction == self.jsonConfigFileTagAdded.tagAction
        assert createdEvent.targetId == self.jsonConfigFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileTagAdded.to_bytes()
        createdEvent = JsonConfigFileTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonConfigFileTagAdded.id
        assert createdEvent.targetTag == self.jsonConfigFileTagAdded.targetTag
        assert createdEvent.tagAction == self.jsonConfigFileTagAdded.tagAction
        assert createdEvent.targetId == self.jsonConfigFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileTagAdded.set_target_from_file, self.jsonConfigFileTagAdded.set_target_from_instance):
            self.jsonConfigFileTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagAdded.targetId == 55
            assert self.jsonConfigFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagAdded.targetClassName == "CustomFile"
            assert self.jsonConfigFileTagAdded.targetClassId == 12
            assert self.jsonConfigFileTagAdded.targetClassCode == 0x120
            assert self.jsonConfigFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagAdded.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileTagAdded.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileTagAdded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileTagAdded.targetId == 55
            assert self.jsonConfigFileTagAdded.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileTagAdded.lock()
        assert self.jsonConfigFileTagAdded.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileTagAdded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileTagAdded.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileTagAdded.update({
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
        assert self.jsonConfigFileTagAdded.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileTagAdded.targetFileName == "updated.json"
        assert self.jsonConfigFileTagAdded.targetFileSize == 88
        assert self.jsonConfigFileTagAdded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileTagAdded.targetId == 43
        assert self.jsonConfigFileTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="json config file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of json config file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file tag added event_identity",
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
                JsonConfigFileTagAdded.__init_from_dict__(instance.to_dict()),
                JsonConfigFileTagAdded.__init_from_json__(instance.to_json()),
                JsonConfigFileTagAdded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileTagAdded, FileEvent)
        assert isinstance(self.jsonConfigFileTagAdded, FileTagsEvent)
        assert isinstance(self.jsonConfigFileTagAdded, FileTagAdded)
        assert isinstance(self.jsonConfigFileTagAdded, JsonFileEvent)
        assert isinstance(self.jsonConfigFileTagAdded, JsonFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagAdded, JsonFileTagAdded)
        assert isinstance(self.jsonConfigFileTagAdded, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagAdded, ConfigFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagAdded, ConfigFileTagAdded)
        assert isinstance(self.jsonConfigFileTagAdded, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagAdded, JsonConfigFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileTagAdded.set_target_from_file, self.jsonConfigFileTagAdded.set_target_from_instance):
            self.jsonConfigFileTagAdded.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagAdded.targetJsonIsValid == True
            assert self.jsonConfigFileTagAdded.targetJsonRootType == "object"
            assert self.jsonConfigFileTagAdded.targetJsonLength == 2

            checksum = self.jsonConfigFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTagAdded.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileTagAdded()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileTagAdded, attrName, newValue)
            assert getattr(self.jsonConfigFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTagAdded, attrName, badValue)

            assert getattr(self.jsonConfigFileTagAdded, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileTagAdded, attrName)
            assert getattr(self.jsonConfigFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTagAdded.check_attributes_conformity() == False
            assert self.jsonConfigFileTagAdded.to_dict() == {}
            assert str(self.jsonConfigFileTagAdded) == "class not conform"

            setattr(self.jsonConfigFileTagAdded, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTagAdded.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileTagAdded.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileTagAdded.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTagAdded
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

        for setTarget in (self.jsonConfigFileTagAdded.set_target_from_file, self.jsonConfigFileTagAdded.set_target_from_instance):
            self.jsonConfigFileTagAdded.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagAdded.targetConfigIsValid == True
            assert self.jsonConfigFileTagAdded.targetConfigFormat == "json"
            assert self.jsonConfigFileTagAdded.targetConfigIsComplete == True

            checksum = self.jsonConfigFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTagAdded.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileTagAdded()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagAdded(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileTagAdded, attrName, newValue)
            assert getattr(self.jsonConfigFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTagAdded, attrName, badValue)

            assert getattr(self.jsonConfigFileTagAdded, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileTagAdded, attrName)
            assert getattr(self.jsonConfigFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTagAdded.check_attributes_conformity() == False
            assert self.jsonConfigFileTagAdded.to_dict() == {}
            assert str(self.jsonConfigFileTagAdded) == "class not conform"

            setattr(self.jsonConfigFileTagAdded, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTagAdded.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileTagAdded.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileTagAdded.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTagAdded
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileTagAdded.to_dict()
        checksum = self.jsonConfigFileTagAdded.checksum

        assert self.jsonConfigFileTagAdded.update("not_a_dict") == False
        assert self.jsonConfigFileTagAdded.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileTagAdded.from_dict("not_a_dict") == False
        assert self.jsonConfigFileTagAdded.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTagAdded.checksum == checksum

        with mock.patch.object(JsonFileTagAdded, "to_dict", return_value=False):
            assert self.jsonConfigFileTagAdded.to_dict() == {}
        with mock.patch.object(JsonFileTagAdded, "from_dict", return_value=False):
            assert self.jsonConfigFileTagAdded.from_dict(data) == False
        with mock.patch.object(JsonFileTagAdded, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileTagAdded.check_attributes_conformity() == False

        self.jsonConfigFileTagAdded.lock()
        assert self.jsonConfigFileTagAdded.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTagAdded.from_dict(data) == False
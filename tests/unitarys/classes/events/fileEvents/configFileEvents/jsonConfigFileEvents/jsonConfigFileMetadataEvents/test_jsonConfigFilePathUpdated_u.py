"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFilePathUpdated import *

class Test_jsonConfigFilePathUpdated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFilePathUpdated

            attribute:
                jsonConfigFilePathUpdated: class to test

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
        self.jsonConfigFilePathUpdated = JsonConfigFilePathUpdated(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            eventType="jsonConfigFileMetadataEvent",
            event="json config file path updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFilePathUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFilePathUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePathUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFilePathUpdated, JsonConfigFilePathUpdated)
        assert isinstance(self.jsonConfigFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, ClassEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, Event)
        assert isinstance(self.jsonConfigFilePathUpdated, MainClass)
        assert isinstance(self.jsonConfigFilePathUpdated, Exception)

        assert self.jsonConfigFilePathUpdated.id == 1
        assert self.jsonConfigFilePathUpdated.metadataField == "filePath"
        assert self.jsonConfigFilePathUpdated.modifiedKeys == ["filePath"]
        assert self.jsonConfigFilePathUpdated.targetFilePath == "data/report.json"
        assert self.jsonConfigFilePathUpdated.targetFileName == "report.json"
        assert self.jsonConfigFilePathUpdated.targetFileSize == 100
        assert self.jsonConfigFilePathUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFilePathUpdated.targetId == 42
        assert self.jsonConfigFilePathUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFilePathUpdated.targetClassName == "TestTargetFile"
        assert self.jsonConfigFilePathUpdated.targetClassId == 10
        assert self.jsonConfigFilePathUpdated.targetClassCode == 0x100
        assert self.jsonConfigFilePathUpdated.eventType == "jsonConfigFileMetadataEvent"
        assert self.jsonConfigFilePathUpdated.event == "json config file path updated"
        assert self.jsonConfigFilePathUpdated.classType == "JsonConfigFilePathUpdated"
        assert self.jsonConfigFilePathUpdated.className == "JsonConfigFilePathUpdated"
        assert self.jsonConfigFilePathUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFilePathUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "filePath"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonConfigFileMetadataEvent"
        assert defaultEvt.event == "json config file path updated"
        assert defaultEvt.classType == "JsonConfigFilePathUpdated"
        assert defaultEvt.className == "JsonConfigFilePathUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFilePathUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFilePathUpdated.to_dict()
        createdEvent = JsonConfigFilePathUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonConfigFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFilePathUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFilePathUpdated.to_json()
        createdEvent = JsonConfigFilePathUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonConfigFilePathUpdated.id
        assert createdEvent.metadataField == self.jsonConfigFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonConfigFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFilePathUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFilePathUpdated.to_bytes()
        createdEvent = JsonConfigFilePathUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonConfigFilePathUpdated.id
        assert createdEvent.metadataField == self.jsonConfigFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonConfigFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFilePathUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFilePathUpdated.set_target_from_file, self.jsonConfigFilePathUpdated.set_target_from_instance):
            self.jsonConfigFilePathUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFilePathUpdated.targetId == 55
            assert self.jsonConfigFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFilePathUpdated.targetClassName == "CustomFile"
            assert self.jsonConfigFilePathUpdated.targetClassId == 12
            assert self.jsonConfigFilePathUpdated.targetClassCode == 0x120
            assert self.jsonConfigFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFilePathUpdated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFilePathUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFilePathUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFilePathUpdated.targetId == 55
            assert self.jsonConfigFilePathUpdated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFilePathUpdated.lock()
        assert self.jsonConfigFilePathUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFilePathUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFilePathUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFilePathUpdated.update({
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
        assert self.jsonConfigFilePathUpdated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFilePathUpdated.targetFileName == "updated.json"
        assert self.jsonConfigFilePathUpdated.targetFileSize == 88
        assert self.jsonConfigFilePathUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFilePathUpdated.targetId == 43
        assert self.jsonConfigFilePathUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFilePathUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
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
            eventType="fileMetadataEvent_identity",
            event="json config file path updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of json config file path updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file path updated event_identity",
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
                JsonConfigFilePathUpdated.__init_from_dict__(instance.to_dict()),
                JsonConfigFilePathUpdated.__init_from_json__(instance.to_json()),
                JsonConfigFilePathUpdated.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonConfigFilePathUpdated, FileEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, FilePathUpdated)
        assert isinstance(self.jsonConfigFilePathUpdated, JsonFileEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, JsonFileMetadataEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, JsonFilePathUpdated)
        assert isinstance(self.jsonConfigFilePathUpdated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, ConfigFileMetadataEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, ConfigFilePathUpdated)
        assert isinstance(self.jsonConfigFilePathUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFilePathUpdated, JsonConfigFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFilePathUpdated.set_target_from_file, self.jsonConfigFilePathUpdated.set_target_from_instance):
            self.jsonConfigFilePathUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFilePathUpdated.targetJsonIsValid == True
            assert self.jsonConfigFilePathUpdated.targetJsonRootType == "object"
            assert self.jsonConfigFilePathUpdated.targetJsonLength == 2

            checksum = self.jsonConfigFilePathUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFilePathUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFilePathUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFilePathUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFilePathUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFilePathUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFilePathUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFilePathUpdated, attrName)
            assert getattr(self.jsonConfigFilePathUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFilePathUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFilePathUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFilePathUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFilePathUpdated.to_dict() == {}
            assert str(self.jsonConfigFilePathUpdated) == "class not conform"

            setattr(self.jsonConfigFilePathUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFilePathUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFilePathUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFilePathUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFilePathUpdated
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

        for setTarget in (self.jsonConfigFilePathUpdated.set_target_from_file, self.jsonConfigFilePathUpdated.set_target_from_instance):
            self.jsonConfigFilePathUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFilePathUpdated.targetConfigIsValid == True
            assert self.jsonConfigFilePathUpdated.targetConfigFormat == "json"
            assert self.jsonConfigFilePathUpdated.targetConfigIsComplete == True

            checksum = self.jsonConfigFilePathUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFilePathUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFilePathUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFilePathUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFilePathUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFilePathUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFilePathUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFilePathUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFilePathUpdated, attrName)
            assert getattr(self.jsonConfigFilePathUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFilePathUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFilePathUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFilePathUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFilePathUpdated.to_dict() == {}
            assert str(self.jsonConfigFilePathUpdated) == "class not conform"

            setattr(self.jsonConfigFilePathUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFilePathUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFilePathUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFilePathUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFilePathUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFilePathUpdated.to_dict()
        checksum = self.jsonConfigFilePathUpdated.checksum

        assert self.jsonConfigFilePathUpdated.update("not_a_dict") == False
        assert self.jsonConfigFilePathUpdated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFilePathUpdated.from_dict("not_a_dict") == False
        assert self.jsonConfigFilePathUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFilePathUpdated.checksum == checksum

        with mock.patch.object(JsonFilePathUpdated, "to_dict", return_value=False):
            assert self.jsonConfigFilePathUpdated.to_dict() == {}
        with mock.patch.object(JsonFilePathUpdated, "from_dict", return_value=False):
            assert self.jsonConfigFilePathUpdated.from_dict(data) == False
        with mock.patch.object(JsonFilePathUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFilePathUpdated.check_attributes_conformity() == False

        self.jsonConfigFilePathUpdated.lock()
        assert self.jsonConfigFilePathUpdated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFilePathUpdated.from_dict(data) == False
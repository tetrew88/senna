"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileExtraDataUpdated import *

class Test_jsonConfigFileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileExtraDataUpdated

            attribute:
                jsonConfigFileExtraDataUpdated: class to test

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
        self.jsonConfigFileExtraDataUpdated = JsonConfigFileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="json config file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonConfigFileExtraDataUpdated)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, ClassEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, Event)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, MainClass)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, Exception)

        assert self.jsonConfigFileExtraDataUpdated.id == 1
        assert self.jsonConfigFileExtraDataUpdated.metadataField == "extraData"
        assert self.jsonConfigFileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.jsonConfigFileExtraDataUpdated.targetFilePath == "data/report.json"
        assert self.jsonConfigFileExtraDataUpdated.targetFileName == "report.json"
        assert self.jsonConfigFileExtraDataUpdated.targetFileSize == 100
        assert self.jsonConfigFileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileExtraDataUpdated.targetId == 42
        assert self.jsonConfigFileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileExtraDataUpdated.targetClassId == 10
        assert self.jsonConfigFileExtraDataUpdated.targetClassCode == 0x100
        assert self.jsonConfigFileExtraDataUpdated.eventType == "jsonConfigFileMetadataEvent"
        assert self.jsonConfigFileExtraDataUpdated.event == "json config file extra data updated"
        assert self.jsonConfigFileExtraDataUpdated.classType == "JsonConfigFileExtraDataUpdated"
        assert self.jsonConfigFileExtraDataUpdated.className == "JsonConfigFileExtraDataUpdated"
        assert self.jsonConfigFileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonConfigFileMetadataEvent"
        assert defaultEvt.event == "json config file extra data updated"
        assert defaultEvt.classType == "JsonConfigFileExtraDataUpdated"
        assert defaultEvt.className == "JsonConfigFileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileExtraDataUpdated):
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
            JsonConfigFileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileExtraDataUpdated.to_dict()
        createdEvent = JsonConfigFileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileExtraDataUpdated)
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
            JsonConfigFileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileExtraDataUpdated.to_json()
        createdEvent = JsonConfigFileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonConfigFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.jsonConfigFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonConfigFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileExtraDataUpdated.to_bytes()
        createdEvent = JsonConfigFileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonConfigFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.jsonConfigFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonConfigFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileExtraDataUpdated.set_target_from_file, self.jsonConfigFileExtraDataUpdated.set_target_from_instance):
            self.jsonConfigFileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileExtraDataUpdated.targetId == 55
            assert self.jsonConfigFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.jsonConfigFileExtraDataUpdated.targetClassId == 12
            assert self.jsonConfigFileExtraDataUpdated.targetClassCode == 0x120
            assert self.jsonConfigFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileExtraDataUpdated.targetId == 55
            assert self.jsonConfigFileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileExtraDataUpdated.lock()
        assert self.jsonConfigFileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileExtraDataUpdated.update({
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
        assert self.jsonConfigFileExtraDataUpdated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileExtraDataUpdated.targetFileName == "updated.json"
        assert self.jsonConfigFileExtraDataUpdated.targetFileSize == 88
        assert self.jsonConfigFileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileExtraDataUpdated.targetId == 43
        assert self.jsonConfigFileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            event="json config file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of json config file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file extra data updated event_identity",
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
                JsonConfigFileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                JsonConfigFileExtraDataUpdated.__init_from_json__(instance.to_json()),
                JsonConfigFileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileExtraDataUpdated, FileEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonFileEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonFileMetadataEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonFileExtraDataUpdated)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, ConfigFileMetadataEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, ConfigFileExtraDataUpdated)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileExtraDataUpdated, JsonConfigFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileExtraDataUpdated.set_target_from_file, self.jsonConfigFileExtraDataUpdated.set_target_from_instance):
            self.jsonConfigFileExtraDataUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileExtraDataUpdated.targetJsonIsValid == True
            assert self.jsonConfigFileExtraDataUpdated.targetJsonRootType == "object"
            assert self.jsonConfigFileExtraDataUpdated.targetJsonLength == 2

            checksum = self.jsonConfigFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileExtraDataUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileExtraDataUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileExtraDataUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileExtraDataUpdated, attrName)
            assert getattr(self.jsonConfigFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileExtraDataUpdated.to_dict() == {}
            assert str(self.jsonConfigFileExtraDataUpdated) == "class not conform"

            setattr(self.jsonConfigFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileExtraDataUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileExtraDataUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileExtraDataUpdated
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

        for setTarget in (self.jsonConfigFileExtraDataUpdated.set_target_from_file, self.jsonConfigFileExtraDataUpdated.set_target_from_instance):
            self.jsonConfigFileExtraDataUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileExtraDataUpdated.targetConfigIsValid == True
            assert self.jsonConfigFileExtraDataUpdated.targetConfigFormat == "json"
            assert self.jsonConfigFileExtraDataUpdated.targetConfigIsComplete == True

            checksum = self.jsonConfigFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileExtraDataUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileExtraDataUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileExtraDataUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileExtraDataUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileExtraDataUpdated, attrName)
            assert getattr(self.jsonConfigFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileExtraDataUpdated.to_dict() == {}
            assert str(self.jsonConfigFileExtraDataUpdated) == "class not conform"

            setattr(self.jsonConfigFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileExtraDataUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileExtraDataUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileExtraDataUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileExtraDataUpdated.to_dict()
        checksum = self.jsonConfigFileExtraDataUpdated.checksum

        assert self.jsonConfigFileExtraDataUpdated.update("not_a_dict") == False
        assert self.jsonConfigFileExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileExtraDataUpdated.from_dict("not_a_dict") == False
        assert self.jsonConfigFileExtraDataUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileExtraDataUpdated.checksum == checksum

        with mock.patch.object(JsonFileExtraDataUpdated, "to_dict", return_value=False):
            assert self.jsonConfigFileExtraDataUpdated.to_dict() == {}
        with mock.patch.object(JsonFileExtraDataUpdated, "from_dict", return_value=False):
            assert self.jsonConfigFileExtraDataUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileExtraDataUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileExtraDataUpdated.check_attributes_conformity() == False

        self.jsonConfigFileExtraDataUpdated.lock()
        assert self.jsonConfigFileExtraDataUpdated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileExtraDataUpdated.from_dict(data) == False
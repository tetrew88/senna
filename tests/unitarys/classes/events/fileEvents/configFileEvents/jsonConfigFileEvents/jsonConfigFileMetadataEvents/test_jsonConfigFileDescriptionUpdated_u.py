"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileDescriptionUpdated import *

class Test_jsonConfigFileDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileDescriptionUpdated

            attribute:
                jsonConfigFileDescriptionUpdated: class to test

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
        self.jsonConfigFileDescriptionUpdated = JsonConfigFileDescriptionUpdated(
            id=1,
            metadataField="description",
            modifiedKeys=[],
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
            event="json config file description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonConfigFileDescriptionUpdated)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, ClassEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, Event)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, MainClass)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, Exception)

        assert self.jsonConfigFileDescriptionUpdated.id == 1
        assert self.jsonConfigFileDescriptionUpdated.metadataField == "description"
        assert self.jsonConfigFileDescriptionUpdated.modifiedKeys == []
        assert self.jsonConfigFileDescriptionUpdated.targetFilePath == "data/report.json"
        assert self.jsonConfigFileDescriptionUpdated.targetFileName == "report.json"
        assert self.jsonConfigFileDescriptionUpdated.targetFileSize == 100
        assert self.jsonConfigFileDescriptionUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileDescriptionUpdated.targetId == 42
        assert self.jsonConfigFileDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileDescriptionUpdated.eventType == "jsonConfigFileMetadataEvent"
        assert self.jsonConfigFileDescriptionUpdated.event == "json config file description updated"
        assert self.jsonConfigFileDescriptionUpdated.classType == "JsonConfigFileDescriptionUpdated"
        assert self.jsonConfigFileDescriptionUpdated.className == "JsonConfigFileDescriptionUpdated"
        assert self.jsonConfigFileDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileMetadataEvent"
        assert defaultEvt.event == "json config file description updated"
        assert defaultEvt.classType == "JsonConfigFileDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileDescriptionUpdated):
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
            JsonConfigFileDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileDescriptionUpdated.to_dict()
        createdEvent = JsonConfigFileDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileDescriptionUpdated.to_json()
        createdEvent = JsonConfigFileDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileDescriptionUpdated.to_bytes()
        createdEvent = JsonConfigFileDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileDescriptionUpdated.set_target_from_file, self.jsonConfigFileDescriptionUpdated.set_target_from_instance):
            self.jsonConfigFileDescriptionUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDescriptionUpdated.targetId == 55
            assert self.jsonConfigFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDescriptionUpdated.targetClassName == "CustomFile"
            assert self.jsonConfigFileDescriptionUpdated.targetClassId == 12
            assert self.jsonConfigFileDescriptionUpdated.targetClassCode == 0x120
            assert self.jsonConfigFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDescriptionUpdated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileDescriptionUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileDescriptionUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileDescriptionUpdated.targetId == 55
            assert self.jsonConfigFileDescriptionUpdated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileDescriptionUpdated.lock()
        assert self.jsonConfigFileDescriptionUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileDescriptionUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileDescriptionUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileDescriptionUpdated.update({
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
        assert self.jsonConfigFileDescriptionUpdated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileDescriptionUpdated.targetFileName == "updated.json"
        assert self.jsonConfigFileDescriptionUpdated.targetFileSize == 88
        assert self.jsonConfigFileDescriptionUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileDescriptionUpdated.targetId == 43
        assert self.jsonConfigFileDescriptionUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            event="json config file description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDescriptionUpdated_identity",
            description="instance of json config file description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file description updated event_identity",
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
                JsonConfigFileDescriptionUpdated.__init_from_dict__(instance.to_dict()),
                JsonConfigFileDescriptionUpdated.__init_from_json__(instance.to_json()),
                JsonConfigFileDescriptionUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileDescriptionUpdated, FileEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, FileDescriptionUpdated)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonFileEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonFileMetadataEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonFileDescriptionUpdated)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, ConfigFileMetadataEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, ConfigFileDescriptionUpdated)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileDescriptionUpdated, JsonConfigFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileDescriptionUpdated.set_target_from_file, self.jsonConfigFileDescriptionUpdated.set_target_from_instance):
            self.jsonConfigFileDescriptionUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDescriptionUpdated.targetJsonIsValid == True
            assert self.jsonConfigFileDescriptionUpdated.targetJsonRootType == "object"
            assert self.jsonConfigFileDescriptionUpdated.targetJsonLength == 2

            checksum = self.jsonConfigFileDescriptionUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileDescriptionUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileDescriptionUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileDescriptionUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileDescriptionUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileDescriptionUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileDescriptionUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileDescriptionUpdated, attrName)
            assert getattr(self.jsonConfigFileDescriptionUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileDescriptionUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileDescriptionUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileDescriptionUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileDescriptionUpdated.to_dict() == {}
            assert str(self.jsonConfigFileDescriptionUpdated) == "class not conform"

            setattr(self.jsonConfigFileDescriptionUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileDescriptionUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileDescriptionUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileDescriptionUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileDescriptionUpdated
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

        for setTarget in (self.jsonConfigFileDescriptionUpdated.set_target_from_file, self.jsonConfigFileDescriptionUpdated.set_target_from_instance):
            self.jsonConfigFileDescriptionUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDescriptionUpdated.targetConfigIsValid == True
            assert self.jsonConfigFileDescriptionUpdated.targetConfigFormat == "json"
            assert self.jsonConfigFileDescriptionUpdated.targetConfigIsComplete == True

            checksum = self.jsonConfigFileDescriptionUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileDescriptionUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileDescriptionUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDescriptionUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileDescriptionUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileDescriptionUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileDescriptionUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileDescriptionUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileDescriptionUpdated, attrName)
            assert getattr(self.jsonConfigFileDescriptionUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileDescriptionUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileDescriptionUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileDescriptionUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileDescriptionUpdated.to_dict() == {}
            assert str(self.jsonConfigFileDescriptionUpdated) == "class not conform"

            setattr(self.jsonConfigFileDescriptionUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileDescriptionUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileDescriptionUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileDescriptionUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileDescriptionUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileDescriptionUpdated.to_dict()
        checksum = self.jsonConfigFileDescriptionUpdated.checksum

        assert self.jsonConfigFileDescriptionUpdated.update("not_a_dict") == False
        assert self.jsonConfigFileDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileDescriptionUpdated.from_dict("not_a_dict") == False
        assert self.jsonConfigFileDescriptionUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileDescriptionUpdated.checksum == checksum

        with mock.patch.object(JsonFileDescriptionUpdated, "to_dict", return_value=False):
            assert self.jsonConfigFileDescriptionUpdated.to_dict() == {}
        with mock.patch.object(JsonFileDescriptionUpdated, "from_dict", return_value=False):
            assert self.jsonConfigFileDescriptionUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileDescriptionUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileDescriptionUpdated.check_attributes_conformity() == False

        self.jsonConfigFileDescriptionUpdated.lock()
        assert self.jsonConfigFileDescriptionUpdated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileDescriptionUpdated.from_dict(data) == False
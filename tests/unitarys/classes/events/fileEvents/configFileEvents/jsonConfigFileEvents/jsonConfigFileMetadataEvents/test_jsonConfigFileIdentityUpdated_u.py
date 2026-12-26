"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileIdentityUpdated import *

class Test_jsonConfigFileIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileIdentityUpdated

            attribute:
                jsonConfigFileIdentityUpdated: class to test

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
        self.jsonConfigFileIdentityUpdated = JsonConfigFileIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="json config file identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonConfigFileIdentityUpdated)
        assert isinstance(self.jsonConfigFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, ClassEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, Event)
        assert isinstance(self.jsonConfigFileIdentityUpdated, MainClass)
        assert isinstance(self.jsonConfigFileIdentityUpdated, Exception)

        assert self.jsonConfigFileIdentityUpdated.id == 1
        assert self.jsonConfigFileIdentityUpdated.metadataField == "identity"
        assert self.jsonConfigFileIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.jsonConfigFileIdentityUpdated.targetFilePath == "data/report.json"
        assert self.jsonConfigFileIdentityUpdated.targetFileName == "report.json"
        assert self.jsonConfigFileIdentityUpdated.targetFileSize == 100
        assert self.jsonConfigFileIdentityUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileIdentityUpdated.targetId == 42
        assert self.jsonConfigFileIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileIdentityUpdated.eventType == "jsonConfigFileMetadataEvent"
        assert self.jsonConfigFileIdentityUpdated.event == "json config file identity updated"
        assert self.jsonConfigFileIdentityUpdated.classType == "JsonConfigFileIdentityUpdated"
        assert self.jsonConfigFileIdentityUpdated.className == "JsonConfigFileIdentityUpdated"
        assert self.jsonConfigFileIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileMetadataEvent"
        assert defaultEvt.event == "json config file identity updated"
        assert defaultEvt.classType == "JsonConfigFileIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileIdentityUpdated):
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
            JsonConfigFileIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileIdentityUpdated.to_dict()
        createdEvent = JsonConfigFileIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileIdentityUpdated.to_json()
        createdEvent = JsonConfigFileIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileIdentityUpdated.to_bytes()
        createdEvent = JsonConfigFileIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileIdentityUpdated.set_target_from_file, self.jsonConfigFileIdentityUpdated.set_target_from_instance):
            self.jsonConfigFileIdentityUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileIdentityUpdated.targetId == 55
            assert self.jsonConfigFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileIdentityUpdated.targetClassName == "CustomFile"
            assert self.jsonConfigFileIdentityUpdated.targetClassId == 12
            assert self.jsonConfigFileIdentityUpdated.targetClassCode == 0x120
            assert self.jsonConfigFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileIdentityUpdated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileIdentityUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileIdentityUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileIdentityUpdated.targetId == 55
            assert self.jsonConfigFileIdentityUpdated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileIdentityUpdated.lock()
        assert self.jsonConfigFileIdentityUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileIdentityUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileIdentityUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileIdentityUpdated.update({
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
        assert self.jsonConfigFileIdentityUpdated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileIdentityUpdated.targetFileName == "updated.json"
        assert self.jsonConfigFileIdentityUpdated.targetFileSize == 88
        assert self.jsonConfigFileIdentityUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileIdentityUpdated.targetId == 43
        assert self.jsonConfigFileIdentityUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            event="json config file identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileIdentityUpdated_identity",
            description="instance of json config file identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file identity updated event_identity",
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
                JsonConfigFileIdentityUpdated.__init_from_dict__(instance.to_dict()),
                JsonConfigFileIdentityUpdated.__init_from_json__(instance.to_json()),
                JsonConfigFileIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileIdentityUpdated, FileEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, FileIdentityUpdated)
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonFileEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonFileMetadataEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonFileIdentityUpdated)
        assert isinstance(self.jsonConfigFileIdentityUpdated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, ConfigFileMetadataEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, ConfigFileIdentityUpdated)
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileIdentityUpdated, JsonConfigFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileIdentityUpdated.set_target_from_file, self.jsonConfigFileIdentityUpdated.set_target_from_instance):
            self.jsonConfigFileIdentityUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileIdentityUpdated.targetJsonIsValid == True
            assert self.jsonConfigFileIdentityUpdated.targetJsonRootType == "object"
            assert self.jsonConfigFileIdentityUpdated.targetJsonLength == 2

            checksum = self.jsonConfigFileIdentityUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileIdentityUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileIdentityUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileIdentityUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileIdentityUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileIdentityUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileIdentityUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileIdentityUpdated, attrName)
            assert getattr(self.jsonConfigFileIdentityUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileIdentityUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileIdentityUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileIdentityUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileIdentityUpdated.to_dict() == {}
            assert str(self.jsonConfigFileIdentityUpdated) == "class not conform"

            setattr(self.jsonConfigFileIdentityUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileIdentityUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileIdentityUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileIdentityUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileIdentityUpdated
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

        for setTarget in (self.jsonConfigFileIdentityUpdated.set_target_from_file, self.jsonConfigFileIdentityUpdated.set_target_from_instance):
            self.jsonConfigFileIdentityUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileIdentityUpdated.targetConfigIsValid == True
            assert self.jsonConfigFileIdentityUpdated.targetConfigFormat == "json"
            assert self.jsonConfigFileIdentityUpdated.targetConfigIsComplete == True

            checksum = self.jsonConfigFileIdentityUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileIdentityUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileIdentityUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileIdentityUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileIdentityUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileIdentityUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileIdentityUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileIdentityUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileIdentityUpdated, attrName)
            assert getattr(self.jsonConfigFileIdentityUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileIdentityUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileIdentityUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileIdentityUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileIdentityUpdated.to_dict() == {}
            assert str(self.jsonConfigFileIdentityUpdated) == "class not conform"

            setattr(self.jsonConfigFileIdentityUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileIdentityUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileIdentityUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileIdentityUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileIdentityUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileIdentityUpdated.to_dict()
        checksum = self.jsonConfigFileIdentityUpdated.checksum

        assert self.jsonConfigFileIdentityUpdated.update("not_a_dict") == False
        assert self.jsonConfigFileIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileIdentityUpdated.from_dict("not_a_dict") == False
        assert self.jsonConfigFileIdentityUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileIdentityUpdated.checksum == checksum

        with mock.patch.object(JsonFileIdentityUpdated, "to_dict", return_value=False):
            assert self.jsonConfigFileIdentityUpdated.to_dict() == {}
        with mock.patch.object(JsonFileIdentityUpdated, "from_dict", return_value=False):
            assert self.jsonConfigFileIdentityUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileIdentityUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileIdentityUpdated.check_attributes_conformity() == False

        self.jsonConfigFileIdentityUpdated.lock()
        assert self.jsonConfigFileIdentityUpdated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileIdentityUpdated.from_dict(data) == False
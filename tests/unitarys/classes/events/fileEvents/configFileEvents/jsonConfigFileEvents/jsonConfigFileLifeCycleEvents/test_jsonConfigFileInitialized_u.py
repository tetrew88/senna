"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileInitialized import *

class Test_jsonConfigFileInitialized_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileInitialized

            attribute:
                jsonConfigFileInitialized: class to test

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
        self.jsonConfigFileInitialized = JsonConfigFileInitialized(
            id=1,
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
            eventType="jsonConfigFileLifeCycleEvent",
            event="json config file initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileInitialized, JsonConfigFileInitialized)
        assert isinstance(self.jsonConfigFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileInitialized, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileInitialized, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileInitialized, ClassEvent)
        assert isinstance(self.jsonConfigFileInitialized, Event)
        assert isinstance(self.jsonConfigFileInitialized, MainClass)
        assert isinstance(self.jsonConfigFileInitialized, Exception)

        assert self.jsonConfigFileInitialized.id == 1
        assert self.jsonConfigFileInitialized.targetFilePath == "data/report.json"
        assert self.jsonConfigFileInitialized.targetFileName == "report.json"
        assert self.jsonConfigFileInitialized.targetFileSize == 100
        assert self.jsonConfigFileInitialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileInitialized.targetId == 42
        assert self.jsonConfigFileInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileInitialized.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileInitialized.targetClassId == 10
        assert self.jsonConfigFileInitialized.targetClassCode == 0x100
        assert self.jsonConfigFileInitialized.eventType == "jsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileInitialized.event == "json config file initialized"
        assert self.jsonConfigFileInitialized.classType == "JsonConfigFileInitialized"
        assert self.jsonConfigFileInitialized.className == "JsonConfigFileInitialized"
        assert self.jsonConfigFileInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileInitialized = JsonConfigFileInitialized(readOnly=False)
        assert defaultFileInitialized.id == 0
        assert defaultFileInitialized.targetId == 0
        assert defaultFileInitialized.targetClassUuid == ""
        assert defaultFileInitialized.eventType == "jsonConfigFileLifeCycleEvent"
        assert defaultFileInitialized.event == "json config file initialized"
        assert defaultFileInitialized.classType == "JsonConfigFileInitialized"
        assert defaultFileInitialized.className == "JsonConfigFileInitialized"
        assert defaultFileInitialized.isConform == True

        with self.assertRaises(JsonConfigFileInitialized):
            raise defaultFileInitialized
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFileInitialized
        with self.assertRaises(Event):
            raise defaultFileInitialized

        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileInitialized.to_dict()
        createdEvent = JsonConfigFileInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonConfigFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileInitialized.to_json()
        createdEvent = JsonConfigFileInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonConfigFileInitialized.id
        assert createdEvent.targetId == self.jsonConfigFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileInitialized.to_bytes()
        createdEvent = JsonConfigFileInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonConfigFileInitialized.id
        assert createdEvent.targetId == self.jsonConfigFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileInitialized.set_target_from_file, self.jsonConfigFileInitialized.set_target_from_instance):
            self.jsonConfigFileInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileInitialized.targetId == 55
            assert self.jsonConfigFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileInitialized.targetClassName == "CustomFile"
            assert self.jsonConfigFileInitialized.targetClassId == 12
            assert self.jsonConfigFileInitialized.targetClassCode == 0x120
            assert self.jsonConfigFileInitialized.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileInitialized.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileInitialized.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileInitialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileInitialized.targetId == 55
            assert self.jsonConfigFileInitialized.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileInitialized.lock()
        assert self.jsonConfigFileInitialized.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileInitialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileInitialized.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileInitialized.update({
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
        assert self.jsonConfigFileInitialized.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileInitialized.targetFileName == "updated.json"
        assert self.jsonConfigFileInitialized.targetFileSize == 88
        assert self.jsonConfigFileInitialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileInitialized.targetId == 43
        assert self.jsonConfigFileInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileInitialized(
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
            eventType="fileLifeCycleEvent_identity",
            event="json config file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of json config file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file initialized event_identity",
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
                JsonConfigFileInitialized.__init_from_dict__(instance.to_dict()),
                JsonConfigFileInitialized.__init_from_json__(instance.to_json()),
                JsonConfigFileInitialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileInitialized, FileEvent)
        assert isinstance(self.jsonConfigFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileInitialized, FileInitialized)
        assert isinstance(self.jsonConfigFileInitialized, JsonFileEvent)
        assert isinstance(self.jsonConfigFileInitialized, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileInitialized, JsonFileInitialized)
        assert isinstance(self.jsonConfigFileInitialized, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileInitialized, ConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileInitialized, ConfigFileInitialized)
        assert isinstance(self.jsonConfigFileInitialized, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileInitialized, JsonConfigFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileInitialized.set_target_from_file, self.jsonConfigFileInitialized.set_target_from_instance):
            self.jsonConfigFileInitialized.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileInitialized.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileInitialized.targetJsonIsValid == True
            assert self.jsonConfigFileInitialized.targetJsonRootType == "object"
            assert self.jsonConfigFileInitialized.targetJsonLength == 2

            checksum = self.jsonConfigFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileInitialized.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileInitialized()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileInitialized, attrName, newValue)
            assert getattr(self.jsonConfigFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileInitialized, attrName, badValue)

            assert getattr(self.jsonConfigFileInitialized, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileInitialized, attrName)
            assert getattr(self.jsonConfigFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileInitialized.check_attributes_conformity() == False
            assert self.jsonConfigFileInitialized.to_dict() == {}
            assert str(self.jsonConfigFileInitialized) == "class not conform"

            setattr(self.jsonConfigFileInitialized, f"_{attrName}", goodValue)
            assert self.jsonConfigFileInitialized.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileInitialized.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileInitialized.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileInitialized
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

        for setTarget in (self.jsonConfigFileInitialized.set_target_from_file, self.jsonConfigFileInitialized.set_target_from_instance):
            self.jsonConfigFileInitialized.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileInitialized.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileInitialized.targetConfigIsValid == True
            assert self.jsonConfigFileInitialized.targetConfigFormat == "json"
            assert self.jsonConfigFileInitialized.targetConfigIsComplete == True

            checksum = self.jsonConfigFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileInitialized.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileInitialized()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileInitialized(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileInitialized, attrName, newValue)
            assert getattr(self.jsonConfigFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileInitialized, attrName, badValue)

            assert getattr(self.jsonConfigFileInitialized, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileInitialized, attrName)
            assert getattr(self.jsonConfigFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileInitialized.check_attributes_conformity() == False
            assert self.jsonConfigFileInitialized.to_dict() == {}
            assert str(self.jsonConfigFileInitialized) == "class not conform"

            setattr(self.jsonConfigFileInitialized, f"_{attrName}", goodValue)
            assert self.jsonConfigFileInitialized.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileInitialized.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileInitialized.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileInitialized
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileInitialized.to_dict()
        checksum = self.jsonConfigFileInitialized.checksum

        assert self.jsonConfigFileInitialized.update("not_a_dict") == False
        assert self.jsonConfigFileInitialized.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileInitialized.from_dict("not_a_dict") == False
        assert self.jsonConfigFileInitialized.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileInitialized.checksum == checksum

        with mock.patch.object(JsonFileInitialized, "to_dict", return_value=False):
            assert self.jsonConfigFileInitialized.to_dict() == {}
        with mock.patch.object(JsonFileInitialized, "from_dict", return_value=False):
            assert self.jsonConfigFileInitialized.from_dict(data) == False
        with mock.patch.object(JsonFileInitialized, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileInitialized.check_attributes_conformity() == False

        self.jsonConfigFileInitialized.lock()
        assert self.jsonConfigFileInitialized.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileInitialized.from_dict(data) == False
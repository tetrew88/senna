"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileCopied import *

class Test_jsonConfigFileCopied_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileCopied

            attribute:
                jsonConfigFileCopied: class to test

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
        self.jsonConfigFileCopied = JsonConfigFileCopied(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="copy",
            destinationPath="data/archive/report.json",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileManipulationEvent",
            event="json config file copied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileCopied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileCopied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCopiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileCopied, JsonConfigFileCopied)
        assert isinstance(self.jsonConfigFileCopied, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileCopied, FileOperationEvent)
        assert isinstance(self.jsonConfigFileCopied, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileCopied, ClassEvent)
        assert isinstance(self.jsonConfigFileCopied, Event)
        assert isinstance(self.jsonConfigFileCopied, MainClass)
        assert isinstance(self.jsonConfigFileCopied, Exception)

        assert self.jsonConfigFileCopied.id == 1
        assert self.jsonConfigFileCopied.targetFilePath == "data/report.json"
        assert self.jsonConfigFileCopied.fileAction == "copy"
        assert self.jsonConfigFileCopied.destinationPath == "data/archive/report.json"
        assert self.jsonConfigFileCopied.targetFileSize == 100
        assert self.jsonConfigFileCopied.targetFileName == "report.json"
        assert self.jsonConfigFileCopied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileCopied.targetId == 42
        assert self.jsonConfigFileCopied.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileCopied.eventType == "jsonConfigFileManipulationEvent"
        assert self.jsonConfigFileCopied.event == "json config file copied"
        assert self.jsonConfigFileCopied.classType == "JsonConfigFileCopied"
        assert self.jsonConfigFileCopied.className == "JsonConfigFileCopied"
        assert self.jsonConfigFileCopied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileCopied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "copy"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileManipulationEvent"
        assert defaultEvt.event == "json config file copied"
        assert defaultEvt.classType == "JsonConfigFileCopied"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileCopied):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileCopied.to_dict()
        createdEvent = JsonConfigFileCopied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCopied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCopied.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileCopied.to_json()
        createdEvent = JsonConfigFileCopied.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCopied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCopied.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileCopied.to_bytes()
        createdEvent = JsonConfigFileCopied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCopied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCopied.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileCopied.set_target_from_file, self.jsonConfigFileCopied.set_target_from_instance):
            self.jsonConfigFileCopied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCopied.targetId == 55
            assert self.jsonConfigFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCopied.targetClassName == "CustomFile"
            assert self.jsonConfigFileCopied.targetClassId == 12
            assert self.jsonConfigFileCopied.targetClassCode == 0x120
            assert self.jsonConfigFileCopied.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCopied.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileCopied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileCopied.lock()
        assert self.jsonConfigFileCopied.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileCopied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileCopied.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileCopied.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileCopied.targetFileSize == 88
        assert self.jsonConfigFileCopied.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileCopied.targetFileName == "updated.json"
        assert self.jsonConfigFileCopied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileCopied.targetId == 43
        assert self.jsonConfigFileCopied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileCopied(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="json config file copied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCopied_identity",
            description="instance of json config file copied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCopied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file copied event_identity",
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
                JsonConfigFileCopied.__init_from_dict__(instance.to_dict()),
                JsonConfigFileCopied.__init_from_json__(instance.to_json()),
                JsonConfigFileCopied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileCopied, FileEvent)
        assert isinstance(self.jsonConfigFileCopied, FileOperationEvent)
        assert isinstance(self.jsonConfigFileCopied, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileCopied, FileCopied)
        assert isinstance(self.jsonConfigFileCopied, JsonFileEvent)
        assert isinstance(self.jsonConfigFileCopied, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileCopied, JsonFileManipulationEvent)
        assert isinstance(self.jsonConfigFileCopied, JsonFileCopied)
        assert isinstance(self.jsonConfigFileCopied, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileCopied, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileCopied, ConfigFileManipulationEvent)
        assert isinstance(self.jsonConfigFileCopied, ConfigFileCopied)
        assert isinstance(self.jsonConfigFileCopied, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileCopied, JsonConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileCopied, JsonConfigFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileCopied.set_target_from_file, self.jsonConfigFileCopied.set_target_from_instance):
            self.jsonConfigFileCopied.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCopied.targetJsonIsValid == True
            assert self.jsonConfigFileCopied.targetJsonRootType == "object"
            assert self.jsonConfigFileCopied.targetJsonLength == 2

            checksum = self.jsonConfigFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileCopied.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileCopied()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileCopied, attrName, newValue)
            assert getattr(self.jsonConfigFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileCopied, attrName, badValue)

            assert getattr(self.jsonConfigFileCopied, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileCopied, attrName)
            assert getattr(self.jsonConfigFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileCopied, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileCopied, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileCopied.check_attributes_conformity() == False
            assert self.jsonConfigFileCopied.to_dict() == {}
            assert str(self.jsonConfigFileCopied) == "class not conform"

            setattr(self.jsonConfigFileCopied, f"_{attrName}", goodValue)
            assert self.jsonConfigFileCopied.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileCopied.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileCopied.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileCopied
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

        for setTarget in (self.jsonConfigFileCopied.set_target_from_file, self.jsonConfigFileCopied.set_target_from_instance):
            self.jsonConfigFileCopied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCopied.targetConfigIsValid == True
            assert self.jsonConfigFileCopied.targetConfigFormat == "json"
            assert self.jsonConfigFileCopied.targetConfigIsComplete == True

            checksum = self.jsonConfigFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileCopied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileCopied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCopied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileCopied, attrName, newValue)
            assert getattr(self.jsonConfigFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileCopied, attrName, badValue)

            assert getattr(self.jsonConfigFileCopied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileCopied, attrName)
            assert getattr(self.jsonConfigFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileCopied, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileCopied, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileCopied.check_attributes_conformity() == False
            assert self.jsonConfigFileCopied.to_dict() == {}
            assert str(self.jsonConfigFileCopied) == "class not conform"

            setattr(self.jsonConfigFileCopied, f"_{attrName}", goodValue)
            assert self.jsonConfigFileCopied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileCopied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileCopied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileCopied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileCopied.to_dict()
        checksum = self.jsonConfigFileCopied.checksum

        assert self.jsonConfigFileCopied.update("not_a_dict") == False
        assert self.jsonConfigFileCopied.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileCopied.from_dict("not_a_dict") == False
        assert self.jsonConfigFileCopied.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileCopied.checksum == checksum

        with mock.patch.object(JsonFileCopied, "to_dict", return_value=False):
            assert self.jsonConfigFileCopied.to_dict() == {}
        with mock.patch.object(JsonFileCopied, "from_dict", return_value=False):
            assert self.jsonConfigFileCopied.from_dict(data) == False
        with mock.patch.object(JsonFileCopied, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileCopied.check_attributes_conformity() == False

        self.jsonConfigFileCopied.lock()
        assert self.jsonConfigFileCopied.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileCopied.from_dict(data) == False
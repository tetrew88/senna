"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileAppended import *

class Test_jsonConfigFileAppended_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileAppended

            attribute:
                jsonConfigFileAppended: class to test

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
        self.jsonConfigFileAppended = JsonConfigFileAppended(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="append",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileWriteEvent",
            event="json config file appended",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileAppended",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileAppended",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAppendedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileAppended, JsonConfigFileAppended)
        assert isinstance(self.jsonConfigFileAppended, FileWriteEvent)
        assert isinstance(self.jsonConfigFileAppended, FileOperationEvent)
        assert isinstance(self.jsonConfigFileAppended, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAppended, ClassEvent)
        assert isinstance(self.jsonConfigFileAppended, Event)
        assert isinstance(self.jsonConfigFileAppended, MainClass)
        assert isinstance(self.jsonConfigFileAppended, Exception)

        assert self.jsonConfigFileAppended.id == 1
        assert self.jsonConfigFileAppended.targetFilePath == "data/report.json"
        assert self.jsonConfigFileAppended.fileAction == "append"
        assert self.jsonConfigFileAppended.targetFileSize == 100
        assert self.jsonConfigFileAppended.targetFileName == "report.json"
        assert self.jsonConfigFileAppended.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileAppended.targetId == 42
        assert self.jsonConfigFileAppended.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileAppended.eventType == "jsonConfigFileWriteEvent"
        assert self.jsonConfigFileAppended.event == "json config file appended"
        assert self.jsonConfigFileAppended.classType == "JsonConfigFileAppended"
        assert self.jsonConfigFileAppended.className == "JsonConfigFileAppended"
        assert self.jsonConfigFileAppended.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileAppended(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "append"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileWriteEvent"
        assert defaultEvt.event == "json config file appended"
        assert defaultEvt.classType == "JsonConfigFileAppended"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileAppended):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            JsonConfigFileAppended(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAppended(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileAppended.to_dict()
        createdEvent = JsonConfigFileAppended.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "append"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAppended.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAppended.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileAppended.to_json()
        createdEvent = JsonConfigFileAppended.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAppended.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAppended.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileAppended.to_bytes()
        createdEvent = JsonConfigFileAppended.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAppended.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAppended.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileAppended.set_target_from_file, self.jsonConfigFileAppended.set_target_from_instance):
            self.jsonConfigFileAppended.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAppended.targetId == 55
            assert self.jsonConfigFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAppended.targetClassName == "CustomFile"
            assert self.jsonConfigFileAppended.targetClassId == 12
            assert self.jsonConfigFileAppended.targetClassCode == 0x120
            assert self.jsonConfigFileAppended.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAppended.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileAppended.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileAppended.lock()
        assert self.jsonConfigFileAppended.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileAppended.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileAppended.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileAppended.update({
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
        assert self.jsonConfigFileAppended.targetFileSize == 88
        assert self.jsonConfigFileAppended.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileAppended.targetFileName == "updated.json"
        assert self.jsonConfigFileAppended.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileAppended.targetId == 43
        assert self.jsonConfigFileAppended.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileAppended(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="json config file appended_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAppended_identity",
            description="instance of json config file appended event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAppended_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file appended event_identity",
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
                JsonConfigFileAppended.__init_from_dict__(instance.to_dict()),
                JsonConfigFileAppended.__init_from_json__(instance.to_json()),
                JsonConfigFileAppended.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileAppended, FileEvent)
        assert isinstance(self.jsonConfigFileAppended, FileOperationEvent)
        assert isinstance(self.jsonConfigFileAppended, FileWriteEvent)
        assert isinstance(self.jsonConfigFileAppended, FileAppended)
        assert isinstance(self.jsonConfigFileAppended, JsonFileEvent)
        assert isinstance(self.jsonConfigFileAppended, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileAppended, JsonFileWriteEvent)
        assert isinstance(self.jsonConfigFileAppended, JsonFileAppended)
        assert isinstance(self.jsonConfigFileAppended, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileAppended, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileAppended, ConfigFileWriteEvent)
        assert isinstance(self.jsonConfigFileAppended, ConfigFileAppended)
        assert isinstance(self.jsonConfigFileAppended, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAppended, JsonConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileAppended, JsonConfigFileWriteEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileAppended.set_target_from_file, self.jsonConfigFileAppended.set_target_from_instance):
            self.jsonConfigFileAppended.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAppended.targetJsonIsValid == True
            assert self.jsonConfigFileAppended.targetJsonRootType == "object"
            assert self.jsonConfigFileAppended.targetJsonLength == 2

            checksum = self.jsonConfigFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAppended.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileAppended()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileAppended, attrName, newValue)
            assert getattr(self.jsonConfigFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAppended, attrName, badValue)

            assert getattr(self.jsonConfigFileAppended, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileAppended, attrName)
            assert getattr(self.jsonConfigFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAppended, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAppended, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAppended.check_attributes_conformity() == False
            assert self.jsonConfigFileAppended.to_dict() == {}
            assert str(self.jsonConfigFileAppended) == "class not conform"

            setattr(self.jsonConfigFileAppended, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAppended.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileAppended.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileAppended.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAppended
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

        for setTarget in (self.jsonConfigFileAppended.set_target_from_file, self.jsonConfigFileAppended.set_target_from_instance):
            self.jsonConfigFileAppended.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAppended.targetConfigIsValid == True
            assert self.jsonConfigFileAppended.targetConfigFormat == "json"
            assert self.jsonConfigFileAppended.targetConfigIsComplete == True

            checksum = self.jsonConfigFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAppended.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileAppended()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAppended(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileAppended, attrName, newValue)
            assert getattr(self.jsonConfigFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAppended, attrName, badValue)

            assert getattr(self.jsonConfigFileAppended, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileAppended, attrName)
            assert getattr(self.jsonConfigFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAppended, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAppended, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAppended.check_attributes_conformity() == False
            assert self.jsonConfigFileAppended.to_dict() == {}
            assert str(self.jsonConfigFileAppended) == "class not conform"

            setattr(self.jsonConfigFileAppended, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAppended.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileAppended.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileAppended.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAppended
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileAppended.to_dict()
        checksum = self.jsonConfigFileAppended.checksum

        assert self.jsonConfigFileAppended.update("not_a_dict") == False
        assert self.jsonConfigFileAppended.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileAppended.from_dict("not_a_dict") == False
        assert self.jsonConfigFileAppended.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAppended.checksum == checksum

        with mock.patch.object(JsonFileAppended, "to_dict", return_value=False):
            assert self.jsonConfigFileAppended.to_dict() == {}
        with mock.patch.object(JsonFileAppended, "from_dict", return_value=False):
            assert self.jsonConfigFileAppended.from_dict(data) == False
        with mock.patch.object(JsonFileAppended, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileAppended.check_attributes_conformity() == False

        self.jsonConfigFileAppended.lock()
        assert self.jsonConfigFileAppended.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAppended.from_dict(data) == False
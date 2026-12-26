"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileActivated import *

class Test_jsonConfigFileActivated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileActivated

            attribute:
                jsonConfigFileActivated: class to test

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
        self.jsonConfigFileActivated = JsonConfigFileActivated(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="jsonConfigFileActivated",
            event="json config file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileActivated, JsonConfigFileActivated)
        assert isinstance(self.jsonConfigFileActivated, FileStateChanged)
        assert isinstance(self.jsonConfigFileActivated, FileStateEvent)
        assert isinstance(self.jsonConfigFileActivated, ClassStateEvent)
        assert isinstance(self.jsonConfigFileActivated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileActivated, ClassEvent)
        assert isinstance(self.jsonConfigFileActivated, Event)
        assert isinstance(self.jsonConfigFileActivated, MainClass)
        assert isinstance(self.jsonConfigFileActivated, Exception)

        assert self.jsonConfigFileActivated.id == 1
        assert self.jsonConfigFileActivated.stateName == "isActive"
        assert self.jsonConfigFileActivated.oldState == "False"
        assert self.jsonConfigFileActivated.newState == "True"
        assert self.jsonConfigFileActivated.targetFilePath == "data/report.json"
        assert self.jsonConfigFileActivated.targetFileName == "report.json"
        assert self.jsonConfigFileActivated.targetFileSize == 100
        assert self.jsonConfigFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileActivated.targetId == 42
        assert self.jsonConfigFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileActivated.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileActivated.targetClassId == 10
        assert self.jsonConfigFileActivated.targetClassCode == 0x100
        assert self.jsonConfigFileActivated.eventType == "jsonConfigFileActivated"
        assert self.jsonConfigFileActivated.event == "json config file activated"
        assert self.jsonConfigFileActivated.classType == "JsonConfigFileActivated"
        assert self.jsonConfigFileActivated.className == "JsonConfigFileActivated"
        assert self.jsonConfigFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = JsonConfigFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "jsonConfigFileStateEvent"
        assert defaultFileActivated.event == "json config file activated"
        assert defaultFileActivated.classType == "JsonConfigFileActivated"
        assert defaultFileActivated.className == "JsonConfigFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(JsonConfigFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            JsonConfigFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileActivated.to_dict()
        createdEvent = JsonConfigFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileActivated)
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
        assert createdEvent.eventType == "jsonConfigFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileActivated.to_json()
        createdEvent = JsonConfigFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonConfigFileActivated.id
        assert createdEvent.stateName == self.jsonConfigFileActivated.stateName
        assert createdEvent.oldState == self.jsonConfigFileActivated.oldState
        assert createdEvent.newState == self.jsonConfigFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileActivated.to_bytes()
        createdEvent = JsonConfigFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonConfigFileActivated.id
        assert createdEvent.stateName == self.jsonConfigFileActivated.stateName
        assert createdEvent.oldState == self.jsonConfigFileActivated.oldState
        assert createdEvent.newState == self.jsonConfigFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileActivated.set_target_from_file, self.jsonConfigFileActivated.set_target_from_instance):
            self.jsonConfigFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileActivated.targetId == 55
            assert self.jsonConfigFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileActivated.targetClassName == "CustomFile"
            assert self.jsonConfigFileActivated.targetClassId == 12
            assert self.jsonConfigFileActivated.targetClassCode == 0x120
            assert self.jsonConfigFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileActivated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileActivated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileActivated.targetId == 55
            assert self.jsonConfigFileActivated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileActivated.lock()
        assert self.jsonConfigFileActivated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileActivated.update({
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
        assert self.jsonConfigFileActivated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileActivated.targetFileName == "updated.json"
        assert self.jsonConfigFileActivated.targetFileSize == 88
        assert self.jsonConfigFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileActivated.targetId == 43
        assert self.jsonConfigFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="json config file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of json config file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file activated event_identity",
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
                JsonConfigFileActivated.__init_from_dict__(instance.to_dict()),
                JsonConfigFileActivated.__init_from_json__(instance.to_json()),
                JsonConfigFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileActivated, FileEvent)
        assert isinstance(self.jsonConfigFileActivated, FileStateEvent)
        assert isinstance(self.jsonConfigFileActivated, FileStateChanged)
        assert isinstance(self.jsonConfigFileActivated, FileActivated)
        assert isinstance(self.jsonConfigFileActivated, JsonFileEvent)
        assert isinstance(self.jsonConfigFileActivated, JsonFileStateEvent)
        assert isinstance(self.jsonConfigFileActivated, JsonFileStateChanged)
        assert isinstance(self.jsonConfigFileActivated, JsonFileActivated)
        assert isinstance(self.jsonConfigFileActivated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileActivated, ConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileActivated, ConfigFileStateChanged)
        assert isinstance(self.jsonConfigFileActivated, ConfigFileActivated)
        assert isinstance(self.jsonConfigFileActivated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileActivated, JsonConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileActivated, JsonConfigFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileActivated.set_target_from_file, self.jsonConfigFileActivated.set_target_from_instance):
            self.jsonConfigFileActivated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileActivated.targetJsonIsValid == True
            assert self.jsonConfigFileActivated.targetJsonRootType == "object"
            assert self.jsonConfigFileActivated.targetJsonLength == 2

            checksum = self.jsonConfigFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileActivated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileActivated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileActivated, attrName, newValue)
            assert getattr(self.jsonConfigFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileActivated, attrName, badValue)

            assert getattr(self.jsonConfigFileActivated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileActivated, attrName)
            assert getattr(self.jsonConfigFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileActivated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileActivated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileActivated.check_attributes_conformity() == False
            assert self.jsonConfigFileActivated.to_dict() == {}
            assert str(self.jsonConfigFileActivated) == "class not conform"

            setattr(self.jsonConfigFileActivated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileActivated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileActivated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileActivated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileActivated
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

        for setTarget in (self.jsonConfigFileActivated.set_target_from_file, self.jsonConfigFileActivated.set_target_from_instance):
            self.jsonConfigFileActivated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileActivated.targetConfigIsValid == True
            assert self.jsonConfigFileActivated.targetConfigFormat == "json"
            assert self.jsonConfigFileActivated.targetConfigIsComplete == True

            checksum = self.jsonConfigFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileActivated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileActivated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileActivated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileActivated, attrName, newValue)
            assert getattr(self.jsonConfigFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileActivated, attrName, badValue)

            assert getattr(self.jsonConfigFileActivated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileActivated, attrName)
            assert getattr(self.jsonConfigFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileActivated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileActivated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileActivated.check_attributes_conformity() == False
            assert self.jsonConfigFileActivated.to_dict() == {}
            assert str(self.jsonConfigFileActivated) == "class not conform"

            setattr(self.jsonConfigFileActivated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileActivated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileActivated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileActivated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileActivated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileActivated.to_dict()
        checksum = self.jsonConfigFileActivated.checksum

        assert self.jsonConfigFileActivated.update("not_a_dict") == False
        assert self.jsonConfigFileActivated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileActivated.from_dict("not_a_dict") == False
        assert self.jsonConfigFileActivated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileActivated.checksum == checksum

        with mock.patch.object(JsonFileActivated, "to_dict", return_value=False):
            assert self.jsonConfigFileActivated.to_dict() == {}
        with mock.patch.object(JsonFileActivated, "from_dict", return_value=False):
            assert self.jsonConfigFileActivated.from_dict(data) == False
        with mock.patch.object(JsonFileActivated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileActivated.check_attributes_conformity() == False

        self.jsonConfigFileActivated.lock()
        assert self.jsonConfigFileActivated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileActivated.from_dict(data) == False
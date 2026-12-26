"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateChanged import *

class Test_jsonConfigFileStateChanged_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileStateChanged

            attribute:
                jsonConfigFileStateChanged: class to test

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
        self.jsonConfigFileStateChanged = JsonConfigFileStateChanged(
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
            eventType="jsonConfigFileStateChanged",
            event="json config file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileStateChanged, JsonConfigFileStateChanged)
        assert isinstance(self.jsonConfigFileStateChanged, FileStateEvent)
        assert isinstance(self.jsonConfigFileStateChanged, ClassStateEvent)
        assert isinstance(self.jsonConfigFileStateChanged, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileStateChanged, ClassEvent)
        assert isinstance(self.jsonConfigFileStateChanged, Event)
        assert isinstance(self.jsonConfigFileStateChanged, MainClass)
        assert isinstance(self.jsonConfigFileStateChanged, Exception)

        assert self.jsonConfigFileStateChanged.id == 1
        assert self.jsonConfigFileStateChanged.stateName == "isActive"
        assert self.jsonConfigFileStateChanged.oldState == "False"
        assert self.jsonConfigFileStateChanged.newState == "True"
        assert self.jsonConfigFileStateChanged.targetFilePath == "data/report.json"
        assert self.jsonConfigFileStateChanged.targetFileName == "report.json"
        assert self.jsonConfigFileStateChanged.targetFileSize == 100
        assert self.jsonConfigFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileStateChanged.targetId == 42
        assert self.jsonConfigFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileStateChanged.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileStateChanged.targetClassId == 10
        assert self.jsonConfigFileStateChanged.targetClassCode == 0x100
        assert self.jsonConfigFileStateChanged.eventType == "jsonConfigFileStateChanged"
        assert self.jsonConfigFileStateChanged.event == "json config file state changed"
        assert self.jsonConfigFileStateChanged.classType == "JsonConfigFileStateChanged"
        assert self.jsonConfigFileStateChanged.className == "JsonConfigFileStateChanged"
        assert self.jsonConfigFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = JsonConfigFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "jsonConfigFileStateEvent"
        assert defaultFileStateChanged.event == "json config file state changed"
        assert defaultFileStateChanged.classType == "JsonConfigFileStateChanged"
        assert defaultFileStateChanged.className == "JsonConfigFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(JsonConfigFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileStateChanged.to_dict()
        createdEvent = JsonConfigFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileStateChanged)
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
        assert createdEvent.eventType == "jsonConfigFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileStateChanged.to_json()
        createdEvent = JsonConfigFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonConfigFileStateChanged.id
        assert createdEvent.stateName == self.jsonConfigFileStateChanged.stateName
        assert createdEvent.oldState == self.jsonConfigFileStateChanged.oldState
        assert createdEvent.newState == self.jsonConfigFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileStateChanged.to_bytes()
        createdEvent = JsonConfigFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonConfigFileStateChanged.id
        assert createdEvent.stateName == self.jsonConfigFileStateChanged.stateName
        assert createdEvent.oldState == self.jsonConfigFileStateChanged.oldState
        assert createdEvent.newState == self.jsonConfigFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileStateChanged.set_target_from_file, self.jsonConfigFileStateChanged.set_target_from_instance):
            self.jsonConfigFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStateChanged.targetId == 55
            assert self.jsonConfigFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStateChanged.targetClassName == "CustomFile"
            assert self.jsonConfigFileStateChanged.targetClassId == 12
            assert self.jsonConfigFileStateChanged.targetClassCode == 0x120
            assert self.jsonConfigFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStateChanged.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileStateChanged.targetId == 55
            assert self.jsonConfigFileStateChanged.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileStateChanged.lock()
        assert self.jsonConfigFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileStateChanged.update({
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
        assert self.jsonConfigFileStateChanged.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileStateChanged.targetFileName == "updated.json"
        assert self.jsonConfigFileStateChanged.targetFileSize == 88
        assert self.jsonConfigFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileStateChanged.targetId == 43
        assert self.jsonConfigFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="json config file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of json config file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file state changed event_identity",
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
                JsonConfigFileStateChanged.__init_from_dict__(instance.to_dict()),
                JsonConfigFileStateChanged.__init_from_json__(instance.to_json()),
                JsonConfigFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileStateChanged, FileEvent)
        assert isinstance(self.jsonConfigFileStateChanged, FileStateEvent)
        assert isinstance(self.jsonConfigFileStateChanged, FileStateChanged)
        assert isinstance(self.jsonConfigFileStateChanged, JsonFileEvent)
        assert isinstance(self.jsonConfigFileStateChanged, JsonFileStateEvent)
        assert isinstance(self.jsonConfigFileStateChanged, JsonFileStateChanged)
        assert isinstance(self.jsonConfigFileStateChanged, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileStateChanged, ConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileStateChanged, ConfigFileStateChanged)
        assert isinstance(self.jsonConfigFileStateChanged, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileStateChanged, JsonConfigFileStateEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileStateChanged.set_target_from_file, self.jsonConfigFileStateChanged.set_target_from_instance):
            self.jsonConfigFileStateChanged.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStateChanged.targetJsonIsValid == True
            assert self.jsonConfigFileStateChanged.targetJsonRootType == "object"
            assert self.jsonConfigFileStateChanged.targetJsonLength == 2

            checksum = self.jsonConfigFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileStateChanged.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileStateChanged()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileStateChanged, attrName, newValue)
            assert getattr(self.jsonConfigFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileStateChanged, attrName, badValue)

            assert getattr(self.jsonConfigFileStateChanged, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileStateChanged, attrName)
            assert getattr(self.jsonConfigFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileStateChanged.check_attributes_conformity() == False
            assert self.jsonConfigFileStateChanged.to_dict() == {}
            assert str(self.jsonConfigFileStateChanged) == "class not conform"

            setattr(self.jsonConfigFileStateChanged, f"_{attrName}", goodValue)
            assert self.jsonConfigFileStateChanged.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileStateChanged.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileStateChanged.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileStateChanged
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

        for setTarget in (self.jsonConfigFileStateChanged.set_target_from_file, self.jsonConfigFileStateChanged.set_target_from_instance):
            self.jsonConfigFileStateChanged.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStateChanged.targetConfigIsValid == True
            assert self.jsonConfigFileStateChanged.targetConfigFormat == "json"
            assert self.jsonConfigFileStateChanged.targetConfigIsComplete == True

            checksum = self.jsonConfigFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileStateChanged.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileStateChanged()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStateChanged(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileStateChanged, attrName, newValue)
            assert getattr(self.jsonConfigFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileStateChanged, attrName, badValue)

            assert getattr(self.jsonConfigFileStateChanged, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileStateChanged, attrName)
            assert getattr(self.jsonConfigFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileStateChanged.check_attributes_conformity() == False
            assert self.jsonConfigFileStateChanged.to_dict() == {}
            assert str(self.jsonConfigFileStateChanged) == "class not conform"

            setattr(self.jsonConfigFileStateChanged, f"_{attrName}", goodValue)
            assert self.jsonConfigFileStateChanged.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileStateChanged.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileStateChanged.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileStateChanged
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileStateChanged.to_dict()
        checksum = self.jsonConfigFileStateChanged.checksum

        assert self.jsonConfigFileStateChanged.update("not_a_dict") == False
        assert self.jsonConfigFileStateChanged.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileStateChanged.from_dict("not_a_dict") == False
        assert self.jsonConfigFileStateChanged.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileStateChanged.checksum == checksum

        with mock.patch.object(JsonFileStateChanged, "to_dict", return_value=False):
            assert self.jsonConfigFileStateChanged.to_dict() == {}
        with mock.patch.object(JsonFileStateChanged, "from_dict", return_value=False):
            assert self.jsonConfigFileStateChanged.from_dict(data) == False
        with mock.patch.object(JsonFileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileStateChanged.check_attributes_conformity() == False

        self.jsonConfigFileStateChanged.lock()
        assert self.jsonConfigFileStateChanged.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileStateChanged.from_dict(data) == False
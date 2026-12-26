"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileConformityChecked import *

class Test_jsonConfigFileConformityChecked_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileConformityChecked

            attribute:
                jsonConfigFileConformityChecked: class to test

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
        self.jsonConfigFileConformityChecked = JsonConfigFileConformityChecked(
            id=1,
            stateName="isConform",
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
            eventType="jsonConfigFileStateEvent",
            event="json config file conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileConformityChecked, JsonConfigFileConformityChecked)
        assert isinstance(self.jsonConfigFileConformityChecked, FileStateChanged)
        assert isinstance(self.jsonConfigFileConformityChecked, FileStateEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, ClassStateEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, ClassEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, Event)
        assert isinstance(self.jsonConfigFileConformityChecked, MainClass)
        assert isinstance(self.jsonConfigFileConformityChecked, Exception)

        assert self.jsonConfigFileConformityChecked.id == 1
        assert self.jsonConfigFileConformityChecked.stateName == "isConform"
        assert self.jsonConfigFileConformityChecked.oldState == "False"
        assert self.jsonConfigFileConformityChecked.newState == "True"
        assert self.jsonConfigFileConformityChecked.targetFilePath == "data/report.json"
        assert self.jsonConfigFileConformityChecked.targetFileName == "report.json"
        assert self.jsonConfigFileConformityChecked.targetFileSize == 100
        assert self.jsonConfigFileConformityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileConformityChecked.targetId == 42
        assert self.jsonConfigFileConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileConformityChecked.eventType == "jsonConfigFileStateEvent"
        assert self.jsonConfigFileConformityChecked.event == "json config file conformity checked"
        assert self.jsonConfigFileConformityChecked.classType == "JsonConfigFileConformityChecked"
        assert self.jsonConfigFileConformityChecked.className == "JsonConfigFileConformityChecked"
        assert self.jsonConfigFileConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileStateEvent"
        assert defaultEvt.event == "json config file conformity checked"
        assert defaultEvt.classType == "JsonConfigFileConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileConformityChecked):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileConformityChecked.to_dict()
        createdEvent = JsonConfigFileConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileConformityChecked.to_json()
        createdEvent = JsonConfigFileConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileConformityChecked.to_bytes()
        createdEvent = JsonConfigFileConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileConformityChecked.set_target_from_file, self.jsonConfigFileConformityChecked.set_target_from_instance):
            self.jsonConfigFileConformityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileConformityChecked.targetId == 55
            assert self.jsonConfigFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileConformityChecked.targetClassName == "CustomFile"
            assert self.jsonConfigFileConformityChecked.targetClassId == 12
            assert self.jsonConfigFileConformityChecked.targetClassCode == 0x120
            assert self.jsonConfigFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileConformityChecked.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileConformityChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileConformityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileConformityChecked.targetId == 55
            assert self.jsonConfigFileConformityChecked.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileConformityChecked.lock()
        assert self.jsonConfigFileConformityChecked.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileConformityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileConformityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileConformityChecked.update({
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
        assert self.jsonConfigFileConformityChecked.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileConformityChecked.targetFileName == "updated.json"
        assert self.jsonConfigFileConformityChecked.targetFileSize == 88
        assert self.jsonConfigFileConformityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileConformityChecked.targetId == 43
        assert self.jsonConfigFileConformityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileConformityChecked(
            stateName="isConform_identity",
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
            event="json config file conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileConformityChecked_identity",
            description="instance of json config file conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file conformity checked event_identity",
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
                JsonConfigFileConformityChecked.__init_from_dict__(instance.to_dict()),
                JsonConfigFileConformityChecked.__init_from_json__(instance.to_json()),
                JsonConfigFileConformityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileConformityChecked, FileEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, FileStateEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, FileStateChanged)
        assert isinstance(self.jsonConfigFileConformityChecked, FileConformityChecked)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonFileEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonFileStateEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonFileStateChanged)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonFileConformityChecked)
        assert isinstance(self.jsonConfigFileConformityChecked, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, ConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, ConfigFileStateChanged)
        assert isinstance(self.jsonConfigFileConformityChecked, ConfigFileConformityChecked)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileConformityChecked, JsonConfigFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileConformityChecked.set_target_from_file, self.jsonConfigFileConformityChecked.set_target_from_instance):
            self.jsonConfigFileConformityChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileConformityChecked.targetJsonIsValid == True
            assert self.jsonConfigFileConformityChecked.targetJsonRootType == "object"
            assert self.jsonConfigFileConformityChecked.targetJsonLength == 2

            checksum = self.jsonConfigFileConformityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileConformityChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileConformityChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileConformityChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileConformityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileConformityChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileConformityChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileConformityChecked, attrName)
            assert getattr(self.jsonConfigFileConformityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileConformityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileConformityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileConformityChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileConformityChecked.to_dict() == {}
            assert str(self.jsonConfigFileConformityChecked) == "class not conform"

            setattr(self.jsonConfigFileConformityChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileConformityChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileConformityChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileConformityChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileConformityChecked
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

        for setTarget in (self.jsonConfigFileConformityChecked.set_target_from_file, self.jsonConfigFileConformityChecked.set_target_from_instance):
            self.jsonConfigFileConformityChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileConformityChecked.targetConfigIsValid == True
            assert self.jsonConfigFileConformityChecked.targetConfigFormat == "json"
            assert self.jsonConfigFileConformityChecked.targetConfigIsComplete == True

            checksum = self.jsonConfigFileConformityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileConformityChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileConformityChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileConformityChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileConformityChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileConformityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileConformityChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileConformityChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileConformityChecked, attrName)
            assert getattr(self.jsonConfigFileConformityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileConformityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileConformityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileConformityChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileConformityChecked.to_dict() == {}
            assert str(self.jsonConfigFileConformityChecked) == "class not conform"

            setattr(self.jsonConfigFileConformityChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileConformityChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileConformityChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileConformityChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileConformityChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileConformityChecked.to_dict()
        checksum = self.jsonConfigFileConformityChecked.checksum

        assert self.jsonConfigFileConformityChecked.update("not_a_dict") == False
        assert self.jsonConfigFileConformityChecked.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileConformityChecked.from_dict("not_a_dict") == False
        assert self.jsonConfigFileConformityChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileConformityChecked.checksum == checksum

        with mock.patch.object(JsonFileConformityChecked, "to_dict", return_value=False):
            assert self.jsonConfigFileConformityChecked.to_dict() == {}
        with mock.patch.object(JsonFileConformityChecked, "from_dict", return_value=False):
            assert self.jsonConfigFileConformityChecked.from_dict(data) == False
        with mock.patch.object(JsonFileConformityChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileConformityChecked.check_attributes_conformity() == False

        self.jsonConfigFileConformityChecked.lock()
        assert self.jsonConfigFileConformityChecked.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileConformityChecked.from_dict(data) == False
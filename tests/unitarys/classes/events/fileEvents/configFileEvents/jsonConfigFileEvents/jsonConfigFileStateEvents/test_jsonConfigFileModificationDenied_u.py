"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileModificationDenied import *

class Test_jsonConfigFileModificationDenied_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileModificationDenied

            attribute:
                jsonConfigFileModificationDenied: class to test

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
        self.jsonConfigFileModificationDenied = JsonConfigFileModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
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
            event="json config file modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileModificationDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileModificationDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileModificationDenied, JsonConfigFileModificationDenied)
        assert isinstance(self.jsonConfigFileModificationDenied, FileStateEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, ClassStateEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, ClassEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, Event)
        assert isinstance(self.jsonConfigFileModificationDenied, MainClass)
        assert isinstance(self.jsonConfigFileModificationDenied, Exception)

        assert self.jsonConfigFileModificationDenied.id == 1
        assert self.jsonConfigFileModificationDenied.stateName == "readOnly"
        assert self.jsonConfigFileModificationDenied.oldState == "True"
        assert self.jsonConfigFileModificationDenied.newState == "True"
        assert self.jsonConfigFileModificationDenied.targetFilePath == "data/report.json"
        assert self.jsonConfigFileModificationDenied.targetFileName == "report.json"
        assert self.jsonConfigFileModificationDenied.targetFileSize == 100
        assert self.jsonConfigFileModificationDenied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileModificationDenied.targetId == 42
        assert self.jsonConfigFileModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileModificationDenied.eventType == "jsonConfigFileStateEvent"
        assert self.jsonConfigFileModificationDenied.event == "json config file modification denied"
        assert self.jsonConfigFileModificationDenied.classType == "JsonConfigFileModificationDenied"
        assert self.jsonConfigFileModificationDenied.className == "JsonConfigFileModificationDenied"
        assert self.jsonConfigFileModificationDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileModificationDenied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileStateEvent"
        assert defaultEvt.event == "json config file modification denied"
        assert defaultEvt.eventLevel == 2
        assert defaultEvt.classType == "JsonConfigFileModificationDenied"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileModificationDenied):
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
            JsonConfigFileModificationDenied(stateName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(oldState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(newState=123)
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileModificationDenied.to_dict()
        createdEvent = JsonConfigFileModificationDenied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.oldState == "True"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileModificationDenied.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileModificationDenied.to_json()
        createdEvent = JsonConfigFileModificationDenied.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileModificationDenied.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileModificationDenied.to_bytes()
        createdEvent = JsonConfigFileModificationDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileModificationDenied.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileModificationDenied.set_target_from_file, self.jsonConfigFileModificationDenied.set_target_from_instance):
            self.jsonConfigFileModificationDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileModificationDenied.targetId == 55
            assert self.jsonConfigFileModificationDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileModificationDenied.targetClassName == "CustomFile"
            assert self.jsonConfigFileModificationDenied.targetClassId == 12
            assert self.jsonConfigFileModificationDenied.targetClassCode == 0x120
            assert self.jsonConfigFileModificationDenied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileModificationDenied.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileModificationDenied.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileModificationDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileModificationDenied.targetId == 55
            assert self.jsonConfigFileModificationDenied.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileModificationDenied.lock()
        assert self.jsonConfigFileModificationDenied.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileModificationDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileModificationDenied.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileModificationDenied.update({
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
        assert self.jsonConfigFileModificationDenied.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileModificationDenied.targetFileName == "updated.json"
        assert self.jsonConfigFileModificationDenied.targetFileSize == 88
        assert self.jsonConfigFileModificationDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileModificationDenied.targetId == 43
        assert self.jsonConfigFileModificationDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileModificationDenied(
            stateName="readOnly_identity",
            oldState="True_identity",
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
            event="json config file modification denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileModificationDenied_identity",
            description="instance of json config file modification denied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileModificationDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file modification denied event_identity",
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
                JsonConfigFileModificationDenied.__init_from_dict__(instance.to_dict()),
                JsonConfigFileModificationDenied.__init_from_json__(instance.to_json()),
                JsonConfigFileModificationDenied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileModificationDenied, FileEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, FileStateEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, FileModificationDenied)
        assert isinstance(self.jsonConfigFileModificationDenied, JsonFileEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, JsonFileStateEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, JsonFileModificationDenied)
        assert isinstance(self.jsonConfigFileModificationDenied, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, ConfigFileStateEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, ConfigFileModificationDenied)
        assert isinstance(self.jsonConfigFileModificationDenied, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileModificationDenied, JsonConfigFileStateEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileModificationDenied.set_target_from_file, self.jsonConfigFileModificationDenied.set_target_from_instance):
            self.jsonConfigFileModificationDenied.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileModificationDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileModificationDenied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileModificationDenied.targetJsonIsValid == True
            assert self.jsonConfigFileModificationDenied.targetJsonRootType == "object"
            assert self.jsonConfigFileModificationDenied.targetJsonLength == 2

            checksum = self.jsonConfigFileModificationDenied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileModificationDenied.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileModificationDenied()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileModificationDenied, attrName, newValue)
            assert getattr(self.jsonConfigFileModificationDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileModificationDenied, attrName, badValue)

            assert getattr(self.jsonConfigFileModificationDenied, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileModificationDenied, attrName)
            assert getattr(self.jsonConfigFileModificationDenied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileModificationDenied, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileModificationDenied, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileModificationDenied.check_attributes_conformity() == False
            assert self.jsonConfigFileModificationDenied.to_dict() == {}
            assert str(self.jsonConfigFileModificationDenied) == "class not conform"

            setattr(self.jsonConfigFileModificationDenied, f"_{attrName}", goodValue)
            assert self.jsonConfigFileModificationDenied.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileModificationDenied.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileModificationDenied.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileModificationDenied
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

        for setTarget in (self.jsonConfigFileModificationDenied.set_target_from_file, self.jsonConfigFileModificationDenied.set_target_from_instance):
            self.jsonConfigFileModificationDenied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileModificationDenied.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileModificationDenied.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileModificationDenied.targetConfigIsValid == True
            assert self.jsonConfigFileModificationDenied.targetConfigFormat == "json"
            assert self.jsonConfigFileModificationDenied.targetConfigIsComplete == True

            checksum = self.jsonConfigFileModificationDenied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileModificationDenied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileModificationDenied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileModificationDenied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileModificationDenied, attrName, newValue)
            assert getattr(self.jsonConfigFileModificationDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileModificationDenied, attrName, badValue)

            assert getattr(self.jsonConfigFileModificationDenied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileModificationDenied, attrName)
            assert getattr(self.jsonConfigFileModificationDenied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileModificationDenied, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileModificationDenied, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileModificationDenied.check_attributes_conformity() == False
            assert self.jsonConfigFileModificationDenied.to_dict() == {}
            assert str(self.jsonConfigFileModificationDenied) == "class not conform"

            setattr(self.jsonConfigFileModificationDenied, f"_{attrName}", goodValue)
            assert self.jsonConfigFileModificationDenied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileModificationDenied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileModificationDenied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileModificationDenied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileModificationDenied.to_dict()
        checksum = self.jsonConfigFileModificationDenied.checksum

        assert self.jsonConfigFileModificationDenied.update("not_a_dict") == False
        assert self.jsonConfigFileModificationDenied.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileModificationDenied.from_dict("not_a_dict") == False
        assert self.jsonConfigFileModificationDenied.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileModificationDenied.checksum == checksum

        with mock.patch.object(JsonFileModificationDenied, "to_dict", return_value=False):
            assert self.jsonConfigFileModificationDenied.to_dict() == {}
        with mock.patch.object(JsonFileModificationDenied, "from_dict", return_value=False):
            assert self.jsonConfigFileModificationDenied.from_dict(data) == False
        with mock.patch.object(JsonFileModificationDenied, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileModificationDenied.check_attributes_conformity() == False

        self.jsonConfigFileModificationDenied.lock()
        assert self.jsonConfigFileModificationDenied.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileModificationDenied.from_dict(data) == False
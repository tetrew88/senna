"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileCompletenessChecked import *

class Test_jsonConfigFileCompletenessChecked_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileCompletenessChecked

            attribute:
                jsonConfigFileCompletenessChecked: class to test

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
        self.jsonConfigFileCompletenessChecked = JsonConfigFileCompletenessChecked(
            id=1,
            accessorName="debug_console",
            accessType="check",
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
            eventType="jsonConfigFileAccessEvent",
            event="json config file completeness checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileCompletenessChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileCompletenessChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonConfigFileCompletenessChecked)
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, ClassAccessEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, ClassEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, Event)
        assert isinstance(self.jsonConfigFileCompletenessChecked, MainClass)
        assert isinstance(self.jsonConfigFileCompletenessChecked, Exception)

        assert self.jsonConfigFileCompletenessChecked.id == 1
        assert self.jsonConfigFileCompletenessChecked.accessorName == "debug_console"
        assert self.jsonConfigFileCompletenessChecked.accessType == "check"
        assert self.jsonConfigFileCompletenessChecked.targetFilePath == "data/report.json"
        assert self.jsonConfigFileCompletenessChecked.targetFileName == "report.json"
        assert self.jsonConfigFileCompletenessChecked.targetFileSize == 100
        assert self.jsonConfigFileCompletenessChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileCompletenessChecked.targetId == 42
        assert self.jsonConfigFileCompletenessChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileCompletenessChecked.eventType == "jsonConfigFileAccessEvent"
        assert self.jsonConfigFileCompletenessChecked.event == "json config file completeness checked"
        assert self.jsonConfigFileCompletenessChecked.classType == "JsonConfigFileCompletenessChecked"
        assert self.jsonConfigFileCompletenessChecked.className == "JsonConfigFileCompletenessChecked"
        assert self.jsonConfigFileCompletenessChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileCompletenessChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "check"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileAccessEvent"
        assert defaultEvt.event == "json config file completeness checked"
        assert defaultEvt.classType == "JsonConfigFileCompletenessChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileCompletenessChecked):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(accessorName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(accessType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileCompletenessChecked.to_dict()
        createdEvent = JsonConfigFileCompletenessChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileCompletenessChecked)
        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCompletenessChecked.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileCompletenessChecked.to_json()
        createdEvent = JsonConfigFileCompletenessChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileCompletenessChecked)
        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCompletenessChecked.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileCompletenessChecked.to_bytes()
        createdEvent = JsonConfigFileCompletenessChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileCompletenessChecked)
        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCompletenessChecked.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileCompletenessChecked.set_target_from_file, self.jsonConfigFileCompletenessChecked.set_target_from_instance):
            self.jsonConfigFileCompletenessChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCompletenessChecked.targetId == 55
            assert self.jsonConfigFileCompletenessChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCompletenessChecked.targetClassName == "CustomFile"
            assert self.jsonConfigFileCompletenessChecked.targetClassId == 12
            assert self.jsonConfigFileCompletenessChecked.targetClassCode == 0x120
            assert self.jsonConfigFileCompletenessChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCompletenessChecked.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileCompletenessChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileCompletenessChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileCompletenessChecked.targetId == 55
            assert self.jsonConfigFileCompletenessChecked.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileCompletenessChecked.lock()
        assert self.jsonConfigFileCompletenessChecked.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileCompletenessChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileCompletenessChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileCompletenessChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileCompletenessChecked.update({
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
        assert self.jsonConfigFileCompletenessChecked.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileCompletenessChecked.targetFileName == "updated.json"
        assert self.jsonConfigFileCompletenessChecked.targetFileSize == 88
        assert self.jsonConfigFileCompletenessChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileCompletenessChecked.targetId == 43
        assert self.jsonConfigFileCompletenessChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileCompletenessChecked(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="fileAccessEvent_identity",
            event="json config file completeness checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of json config file completeness checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file completeness checked event_identity",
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
                JsonConfigFileCompletenessChecked.__init_from_dict__(instance.to_dict()),
                JsonConfigFileCompletenessChecked.__init_from_json__(instance.to_json()),
                JsonConfigFileCompletenessChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileCompletenessChecked, FileEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, FileAccessEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, ConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, ConfigFileCompletenessChecked)
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonFileEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonFileAccessEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileCompletenessChecked, JsonConfigFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileCompletenessChecked.set_target_from_file, self.jsonConfigFileCompletenessChecked.set_target_from_instance):
            self.jsonConfigFileCompletenessChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCompletenessChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCompletenessChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCompletenessChecked.targetJsonIsValid == True
            assert self.jsonConfigFileCompletenessChecked.targetJsonRootType == "object"
            assert self.jsonConfigFileCompletenessChecked.targetJsonLength == 2

            checksum = self.jsonConfigFileCompletenessChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileCompletenessChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileCompletenessChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileCompletenessChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileCompletenessChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileCompletenessChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileCompletenessChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileCompletenessChecked, attrName)
            assert getattr(self.jsonConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileCompletenessChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileCompletenessChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileCompletenessChecked.to_dict() == {}
            assert str(self.jsonConfigFileCompletenessChecked) == "class not conform"

            setattr(self.jsonConfigFileCompletenessChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileCompletenessChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileCompletenessChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileCompletenessChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileCompletenessChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileCompletenessChecked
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

        for setTarget in (self.jsonConfigFileCompletenessChecked.set_target_from_file, self.jsonConfigFileCompletenessChecked.set_target_from_instance):
            self.jsonConfigFileCompletenessChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCompletenessChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCompletenessChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCompletenessChecked.targetConfigIsValid == True
            assert self.jsonConfigFileCompletenessChecked.targetConfigFormat == "json"
            assert self.jsonConfigFileCompletenessChecked.targetConfigIsComplete == True

            checksum = self.jsonConfigFileCompletenessChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileCompletenessChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileCompletenessChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCompletenessChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileCompletenessChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileCompletenessChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileCompletenessChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileCompletenessChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileCompletenessChecked, attrName)
            assert getattr(self.jsonConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileCompletenessChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileCompletenessChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileCompletenessChecked.to_dict() == {}
            assert str(self.jsonConfigFileCompletenessChecked) == "class not conform"

            setattr(self.jsonConfigFileCompletenessChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileCompletenessChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileCompletenessChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileCompletenessChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileCompletenessChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileCompletenessChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonConfigFileCompletenessChecked.to_dict()
        checksum = self.jsonConfigFileCompletenessChecked.checksum

        assert self.jsonConfigFileCompletenessChecked.update("not_a_dict") == False
        assert self.jsonConfigFileCompletenessChecked.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileCompletenessChecked.from_dict("not_a_dict") == False
        assert self.jsonConfigFileCompletenessChecked.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonConfigFileCompletenessChecked.checksum == checksum

        with mock.patch.object(ConfigFileCompletenessChecked, "to_dict", return_value=False):
            assert self.jsonConfigFileCompletenessChecked.to_dict() == {}
        with mock.patch.object(ConfigFileCompletenessChecked, "from_dict", return_value=False):
            assert self.jsonConfigFileCompletenessChecked.from_dict(data) == False
        with mock.patch.object(ConfigFileCompletenessChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileCompletenessChecked.check_attributes_conformity() == False

        self.jsonConfigFileCompletenessChecked.lock()
        assert self.jsonConfigFileCompletenessChecked.update({"targetJsonIsValid": False}) == False
        assert self.jsonConfigFileCompletenessChecked.from_dict(data) == False
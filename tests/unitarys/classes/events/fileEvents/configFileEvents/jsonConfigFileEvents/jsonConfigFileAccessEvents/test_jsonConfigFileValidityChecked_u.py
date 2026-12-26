"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileValidityChecked import *

class Test_jsonConfigFileValidityChecked_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileValidityChecked

            attribute:
                jsonConfigFileValidityChecked: class to test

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
        self.jsonConfigFileValidityChecked = JsonConfigFileValidityChecked(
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
            event="json config file validity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileValidityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileValidityChecked",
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
        assert isinstance(self.jsonConfigFileValidityChecked, JsonConfigFileValidityChecked)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, ClassAccessEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, ClassEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, Event)
        assert isinstance(self.jsonConfigFileValidityChecked, MainClass)
        assert isinstance(self.jsonConfigFileValidityChecked, Exception)

        assert self.jsonConfigFileValidityChecked.id == 1
        assert self.jsonConfigFileValidityChecked.accessorName == "debug_console"
        assert self.jsonConfigFileValidityChecked.accessType == "check"
        assert self.jsonConfigFileValidityChecked.targetFilePath == "data/report.json"
        assert self.jsonConfigFileValidityChecked.targetFileName == "report.json"
        assert self.jsonConfigFileValidityChecked.targetFileSize == 100
        assert self.jsonConfigFileValidityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileValidityChecked.targetId == 42
        assert self.jsonConfigFileValidityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileValidityChecked.eventType == "jsonConfigFileAccessEvent"
        assert self.jsonConfigFileValidityChecked.event == "json config file validity checked"
        assert self.jsonConfigFileValidityChecked.classType == "JsonConfigFileValidityChecked"
        assert self.jsonConfigFileValidityChecked.className == "JsonConfigFileValidityChecked"
        assert self.jsonConfigFileValidityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileValidityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "check"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileAccessEvent"
        assert defaultEvt.event == "json config file validity checked"
        assert defaultEvt.classType == "JsonConfigFileValidityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileValidityChecked):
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
            JsonConfigFileValidityChecked(accessorName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(accessType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileValidityChecked.to_dict()
        createdEvent = JsonConfigFileValidityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileValidityChecked)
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
            JsonConfigFileValidityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileValidityChecked.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileValidityChecked.to_json()
        createdEvent = JsonConfigFileValidityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileValidityChecked)
        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileValidityChecked.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileValidityChecked.to_bytes()
        createdEvent = JsonConfigFileValidityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileValidityChecked)
        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileValidityChecked.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileValidityChecked.set_target_from_file, self.jsonConfigFileValidityChecked.set_target_from_instance):
            self.jsonConfigFileValidityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileValidityChecked.targetId == 55
            assert self.jsonConfigFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileValidityChecked.targetClassName == "CustomFile"
            assert self.jsonConfigFileValidityChecked.targetClassId == 12
            assert self.jsonConfigFileValidityChecked.targetClassCode == 0x120
            assert self.jsonConfigFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileValidityChecked.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileValidityChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileValidityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileValidityChecked.targetId == 55
            assert self.jsonConfigFileValidityChecked.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileValidityChecked.lock()
        assert self.jsonConfigFileValidityChecked.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileValidityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileValidityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileValidityChecked.update({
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
        assert self.jsonConfigFileValidityChecked.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileValidityChecked.targetFileName == "updated.json"
        assert self.jsonConfigFileValidityChecked.targetFileSize == 88
        assert self.jsonConfigFileValidityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileValidityChecked.targetId == 43
        assert self.jsonConfigFileValidityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileValidityChecked(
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
            event="json config file validity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of json config file validity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file validity checked event_identity",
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
                JsonConfigFileValidityChecked.__init_from_dict__(instance.to_dict()),
                JsonConfigFileValidityChecked.__init_from_json__(instance.to_json()),
                JsonConfigFileValidityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileValidityChecked, FileEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, FileAccessEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonFileEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonFileAccessEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonFileValidityChecked)
        assert isinstance(self.jsonConfigFileValidityChecked, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, ConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, ConfigFileValidityChecked)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileValidityChecked, JsonConfigFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileValidityChecked.set_target_from_file, self.jsonConfigFileValidityChecked.set_target_from_instance):
            self.jsonConfigFileValidityChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileValidityChecked.targetJsonIsValid == True
            assert self.jsonConfigFileValidityChecked.targetJsonRootType == "object"
            assert self.jsonConfigFileValidityChecked.targetJsonLength == 2

            checksum = self.jsonConfigFileValidityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileValidityChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileValidityChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileValidityChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileValidityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileValidityChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileValidityChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileValidityChecked, attrName)
            assert getattr(self.jsonConfigFileValidityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileValidityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileValidityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileValidityChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileValidityChecked.to_dict() == {}
            assert str(self.jsonConfigFileValidityChecked) == "class not conform"

            setattr(self.jsonConfigFileValidityChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileValidityChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileValidityChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileValidityChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileValidityChecked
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

        for setTarget in (self.jsonConfigFileValidityChecked.set_target_from_file, self.jsonConfigFileValidityChecked.set_target_from_instance):
            self.jsonConfigFileValidityChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileValidityChecked.targetConfigIsValid == True
            assert self.jsonConfigFileValidityChecked.targetConfigFormat == "json"
            assert self.jsonConfigFileValidityChecked.targetConfigIsComplete == True

            checksum = self.jsonConfigFileValidityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileValidityChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileValidityChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileValidityChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileValidityChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileValidityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileValidityChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileValidityChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileValidityChecked, attrName)
            assert getattr(self.jsonConfigFileValidityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileValidityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileValidityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileValidityChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileValidityChecked.to_dict() == {}
            assert str(self.jsonConfigFileValidityChecked) == "class not conform"

            setattr(self.jsonConfigFileValidityChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileValidityChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileValidityChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileValidityChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileValidityChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileValidityChecked.to_dict()
        checksum = self.jsonConfigFileValidityChecked.checksum

        assert self.jsonConfigFileValidityChecked.update("not_a_dict") == False
        assert self.jsonConfigFileValidityChecked.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileValidityChecked.from_dict("not_a_dict") == False
        assert self.jsonConfigFileValidityChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileValidityChecked.checksum == checksum

        with mock.patch.object(JsonFileValidityChecked, "to_dict", return_value=False):
            assert self.jsonConfigFileValidityChecked.to_dict() == {}
        with mock.patch.object(JsonFileValidityChecked, "from_dict", return_value=False):
            assert self.jsonConfigFileValidityChecked.from_dict(data) == False
        with mock.patch.object(JsonFileValidityChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileValidityChecked.check_attributes_conformity() == False

        self.jsonConfigFileValidityChecked.lock()
        assert self.jsonConfigFileValidityChecked.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileValidityChecked.from_dict(data) == False
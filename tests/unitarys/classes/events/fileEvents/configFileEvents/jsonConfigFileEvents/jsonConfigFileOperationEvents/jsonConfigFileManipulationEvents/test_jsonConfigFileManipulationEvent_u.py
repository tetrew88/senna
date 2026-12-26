"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileManipulationEvent import *

class Test_jsonConfigFileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileManipulationEvent

            attribute:
                jsonConfigFileManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonConfigFileManipulationEvent = JsonConfigFileManipulationEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="move",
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
            event="json config file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonConfigFileManipulationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, Event)
        assert isinstance(self.jsonConfigFileManipulationEvent, MainClass)
        assert isinstance(self.jsonConfigFileManipulationEvent, Exception)

        assert self.jsonConfigFileManipulationEvent.id == 1
        assert self.jsonConfigFileManipulationEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileManipulationEvent.fileAction == "move"
        assert self.jsonConfigFileManipulationEvent.destinationPath == "data/archive/report.json"
        assert self.jsonConfigFileManipulationEvent.targetFileSize == 100
        assert self.jsonConfigFileManipulationEvent.targetFileName == "report.json"
        assert self.jsonConfigFileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileManipulationEvent.targetId == 42
        assert self.jsonConfigFileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileManipulationEvent.eventType == "jsonConfigFileManipulationEvent"
        assert self.jsonConfigFileManipulationEvent.event == "json config file manipulation event"
        assert self.jsonConfigFileManipulationEvent.classType == "JsonConfigFileManipulationEvent"
        assert self.jsonConfigFileManipulationEvent.className == "JsonConfigFileManipulationEvent"
        assert self.jsonConfigFileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileManipulationEvent"
        assert defaultEvt.event == "json config file manipulation event"
        assert defaultEvt.classType == "JsonConfigFileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileManipulationEvent):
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
            JsonConfigFileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileManipulationEvent.to_dict()
        createdEvent = JsonConfigFileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileManipulationEvent.to_json()
        createdEvent = JsonConfigFileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileManipulationEvent.to_bytes()
        createdEvent = JsonConfigFileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.jsonConfigFileManipulationEvent.destinationPath == "data/archive/report.json"

    def test_destinationPath_setter(self):
        self.jsonConfigFileManipulationEvent.destinationPath = "updated"
        assert self.jsonConfigFileManipulationEvent.destinationPath == "updated"

        self.jsonConfigFileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileManipulationEvent.destinationPath = "blocked"
        self.jsonConfigFileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.jsonConfigFileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.jsonConfigFileManipulationEvent, "_destinationPath", new=123):
            assert self.jsonConfigFileManipulationEvent.check_destinationPath_conformity() == False
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileManipulationEvent.to_dict() == {}
            assert str(self.jsonConfigFileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileManipulationEvent.update(updateData) == True
        assert self.jsonConfigFileManipulationEvent.id == 99
        assert self.jsonConfigFileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.jsonConfigFileManipulationEvent.targetId == 88

        assert self.jsonConfigFileManipulationEvent.update(False) == False
        assert self.jsonConfigFileManipulationEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileManipulationEvent._readOnly = True
        assert self.jsonConfigFileManipulationEvent.update(updateData) == False
        self.jsonConfigFileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.json"
        assert "checksum" in data
        assert "checksum" not in self.jsonConfigFileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.jsonConfigFileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.jsonConfigFileManipulationEvent.from_dict(data) == True
        assert self.jsonConfigFileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.jsonConfigFileManipulationEvent.from_dict(False) == False
        assert self.jsonConfigFileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileManipulationEvent._readOnly = True
        assert self.jsonConfigFileManipulationEvent.from_dict(data) == False
        self.jsonConfigFileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.json" in strOutput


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

        for setTarget in (self.jsonConfigFileManipulationEvent.set_target_from_file, self.jsonConfigFileManipulationEvent.set_target_from_instance):
            self.jsonConfigFileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileManipulationEvent.targetId == 55
            assert self.jsonConfigFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileManipulationEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileManipulationEvent.targetClassId == 12
            assert self.jsonConfigFileManipulationEvent.targetClassCode == 0x120
            assert self.jsonConfigFileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileManipulationEvent.lock()
        assert self.jsonConfigFileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileManipulationEvent.update({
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
        assert self.jsonConfigFileManipulationEvent.targetFileSize == 88
        assert self.jsonConfigFileManipulationEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileManipulationEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileManipulationEvent.targetId == 43
        assert self.jsonConfigFileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileManipulationEvent(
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
            event="json config file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of json config file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file manipulation event_identity",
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
                JsonConfigFileManipulationEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileManipulationEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileManipulationEvent, FileEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonFileManipulationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, ConfigFileManipulationEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileManipulationEvent, JsonConfigFileOperationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileManipulationEvent.set_target_from_file, self.jsonConfigFileManipulationEvent.set_target_from_instance):
            self.jsonConfigFileManipulationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileManipulationEvent.targetJsonIsValid == True
            assert self.jsonConfigFileManipulationEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileManipulationEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileManipulationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileManipulationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileManipulationEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileManipulationEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileManipulationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileManipulationEvent, attrName)
            assert getattr(self.jsonConfigFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileManipulationEvent.to_dict() == {}
            assert str(self.jsonConfigFileManipulationEvent) == "class not conform"

            setattr(self.jsonConfigFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileManipulationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileManipulationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileManipulationEvent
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

        for setTarget in (self.jsonConfigFileManipulationEvent.set_target_from_file, self.jsonConfigFileManipulationEvent.set_target_from_instance):
            self.jsonConfigFileManipulationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileManipulationEvent.targetConfigIsValid == True
            assert self.jsonConfigFileManipulationEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileManipulationEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileManipulationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileManipulationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileManipulationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileManipulationEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileManipulationEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileManipulationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileManipulationEvent, attrName)
            assert getattr(self.jsonConfigFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileManipulationEvent.to_dict() == {}
            assert str(self.jsonConfigFileManipulationEvent) == "class not conform"

            setattr(self.jsonConfigFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileManipulationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileManipulationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileManipulationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileManipulationEvent.to_dict()
        checksum = self.jsonConfigFileManipulationEvent.checksum

        assert self.jsonConfigFileManipulationEvent.update("not_a_dict") == False
        assert self.jsonConfigFileManipulationEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileManipulationEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileManipulationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileManipulationEvent.checksum == checksum

        with mock.patch.object(JsonFileManipulationEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileManipulationEvent.to_dict() == {}
        with mock.patch.object(JsonFileManipulationEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileManipulationEvent.from_dict(data) == False
        with mock.patch.object(JsonFileManipulationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileManipulationEvent.check_attributes_conformity() == False

        self.jsonConfigFileManipulationEvent.lock()
        assert self.jsonConfigFileManipulationEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileManipulationEvent.from_dict(data) == False
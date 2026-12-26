"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileAccessEvent import *

class Test_jsonConfigFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileAccessEvent

            attribute:
                jsonConfigFileAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonConfigFileAccessEvent = JsonConfigFileAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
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
            event="json config file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileAccessEvent, JsonConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, Event)
        assert isinstance(self.jsonConfigFileAccessEvent, MainClass)
        assert isinstance(self.jsonConfigFileAccessEvent, Exception)

        assert self.jsonConfigFileAccessEvent.id == 1
        assert self.jsonConfigFileAccessEvent.accessorName == "audit_service"
        assert self.jsonConfigFileAccessEvent.accessType == "inspect"
        assert self.jsonConfigFileAccessEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileAccessEvent.targetFileName == "report.json"
        assert self.jsonConfigFileAccessEvent.targetFileSize == 100
        assert self.jsonConfigFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileAccessEvent.targetId == 42
        assert self.jsonConfigFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileAccessEvent.eventType == "jsonConfigFileAccessEvent"
        assert self.jsonConfigFileAccessEvent.classType == "JsonConfigFileAccessEvent"
        assert self.jsonConfigFileAccessEvent.className == "JsonConfigFileAccessEvent"
        assert self.jsonConfigFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonConfigFileAccessEvent"
        assert defaultEvent.event == "json config file access event"
        assert defaultEvent.classType == "JsonConfigFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileAccessEvent.to_dict()
        createdEvent = JsonConfigFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileAccessEvent.to_json()
        createdEvent = JsonConfigFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert createdEvent.accessorName == self.jsonConfigFileAccessEvent.accessorName
        assert createdEvent.accessType == self.jsonConfigFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileAccessEvent.to_bytes()
        createdEvent = JsonConfigFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileAccessEvent)
        assert createdEvent.accessorName == self.jsonConfigFileAccessEvent.accessorName
        assert createdEvent.accessType == self.jsonConfigFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.jsonConfigFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.jsonConfigFileAccessEvent.accessorName = "monitor_node"
        assert self.jsonConfigFileAccessEvent.accessorName == "monitor_node"

        self.jsonConfigFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileAccessEvent.accessorName = "blocked"
        self.jsonConfigFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.jsonConfigFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.jsonConfigFileAccessEvent.accessType = "verify"
        assert self.jsonConfigFileAccessEvent.accessType == "verify"

        self.jsonConfigFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileAccessEvent.accessType = "blocked"
        self.jsonConfigFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.jsonConfigFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.jsonConfigFileAccessEvent, "_accessorName", new=123):
            assert self.jsonConfigFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.jsonConfigFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.jsonConfigFileAccessEvent, "_accessType", new=123):
            assert self.jsonConfigFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileAccessEvent.update(updateData) == True
        assert self.jsonConfigFileAccessEvent.id == 99
        assert self.jsonConfigFileAccessEvent.accessorName == "security_daemon"
        assert self.jsonConfigFileAccessEvent.accessType == "verify"
        assert self.jsonConfigFileAccessEvent.targetId == 88

        assert self.jsonConfigFileAccessEvent.update(False) == False
        assert self.jsonConfigFileAccessEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileAccessEvent._readOnly = True
        assert self.jsonConfigFileAccessEvent.update(updateData) == False
        self.jsonConfigFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileAccessEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.jsonConfigFileAccessEvent.from_dict(data) == True
        assert self.jsonConfigFileAccessEvent.accessorName == "cli_inspector"
        assert self.jsonConfigFileAccessEvent.accessType == "read"

        assert self.jsonConfigFileAccessEvent.from_dict(False) == False
        assert self.jsonConfigFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileAccessEvent._readOnly = True
        assert self.jsonConfigFileAccessEvent.from_dict(data) == False
        self.jsonConfigFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileAccessEvent) == "class not conform"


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

        for setTarget in (self.jsonConfigFileAccessEvent.set_target_from_file, self.jsonConfigFileAccessEvent.set_target_from_instance):
            self.jsonConfigFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAccessEvent.targetId == 55
            assert self.jsonConfigFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAccessEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileAccessEvent.targetClassId == 12
            assert self.jsonConfigFileAccessEvent.targetClassCode == 0x120
            assert self.jsonConfigFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileAccessEvent.targetId == 55
            assert self.jsonConfigFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileAccessEvent.lock()
        assert self.jsonConfigFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileAccessEvent.update({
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
        assert self.jsonConfigFileAccessEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileAccessEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileAccessEvent.targetFileSize == 88
        assert self.jsonConfigFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileAccessEvent.targetId == 43
        assert self.jsonConfigFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileAccessEvent, attrName, new=badValue):
                assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileAccessEvent.to_dict() == {}
                assert str(self.jsonConfigFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileAccessEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            event="json config file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of json config file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file access event_identity",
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
                JsonConfigFileAccessEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileAccessEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileAccessEvent, FileEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, FileAccessEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, JsonFileAccessEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, ConfigFileAccessEvent)
        assert isinstance(self.jsonConfigFileAccessEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileAccessEvent.set_target_from_file, self.jsonConfigFileAccessEvent.set_target_from_instance):
            self.jsonConfigFileAccessEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAccessEvent.targetJsonIsValid == True
            assert self.jsonConfigFileAccessEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileAccessEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAccessEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileAccessEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileAccessEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAccessEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileAccessEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileAccessEvent, attrName)
            assert getattr(self.jsonConfigFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileAccessEvent.to_dict() == {}
            assert str(self.jsonConfigFileAccessEvent) == "class not conform"

            setattr(self.jsonConfigFileAccessEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileAccessEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileAccessEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAccessEvent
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

        for setTarget in (self.jsonConfigFileAccessEvent.set_target_from_file, self.jsonConfigFileAccessEvent.set_target_from_instance):
            self.jsonConfigFileAccessEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileAccessEvent.targetConfigIsValid == True
            assert self.jsonConfigFileAccessEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileAccessEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileAccessEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileAccessEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileAccessEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileAccessEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileAccessEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileAccessEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileAccessEvent, attrName)
            assert getattr(self.jsonConfigFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileAccessEvent.to_dict() == {}
            assert str(self.jsonConfigFileAccessEvent) == "class not conform"

            setattr(self.jsonConfigFileAccessEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileAccessEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileAccessEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileAccessEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileAccessEvent.to_dict()
        checksum = self.jsonConfigFileAccessEvent.checksum

        assert self.jsonConfigFileAccessEvent.update("not_a_dict") == False
        assert self.jsonConfigFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileAccessEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileAccessEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAccessEvent.checksum == checksum

        with mock.patch.object(JsonFileAccessEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileAccessEvent.to_dict() == {}
        with mock.patch.object(JsonFileAccessEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileAccessEvent.from_dict(data) == False
        with mock.patch.object(JsonFileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileAccessEvent.check_attributes_conformity() == False

        self.jsonConfigFileAccessEvent.lock()
        assert self.jsonConfigFileAccessEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileAccessEvent.from_dict(data) == False
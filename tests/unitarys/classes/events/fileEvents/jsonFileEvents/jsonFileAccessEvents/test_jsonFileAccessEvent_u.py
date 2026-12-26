"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileAccessEvent import *

class Test_jsonFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileAccessEvent

            attribute:
                jsonFileAccessEvent: class to test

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
        self.jsonFileAccessEvent = JsonFileAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileAccessEvent",
            event="json file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileAccessEvent",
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
        assert isinstance(self.jsonFileAccessEvent, JsonFileAccessEvent)
        assert isinstance(self.jsonFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.jsonFileAccessEvent, JsonFileEvent)
        assert isinstance(self.jsonFileAccessEvent, ClassEvent)
        assert isinstance(self.jsonFileAccessEvent, Event)
        assert isinstance(self.jsonFileAccessEvent, MainClass)
        assert isinstance(self.jsonFileAccessEvent, Exception)

        assert self.jsonFileAccessEvent.id == 1
        assert self.jsonFileAccessEvent.accessorName == "audit_service"
        assert self.jsonFileAccessEvent.accessType == "inspect"
        assert self.jsonFileAccessEvent.targetFilePath == "data/report.json"
        assert self.jsonFileAccessEvent.targetFileName == "report.json"
        assert self.jsonFileAccessEvent.targetFileSize == 100
        assert self.jsonFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileAccessEvent.targetId == 42
        assert self.jsonFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileAccessEvent.eventType == "jsonFileAccessEvent"
        assert self.jsonFileAccessEvent.classType == "JsonFileAccessEvent"
        assert self.jsonFileAccessEvent.className == "JsonFileAccessEvent"
        assert self.jsonFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonFileAccessEvent"
        assert defaultEvent.event == "json file access event"
        assert defaultEvent.classType == "JsonFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileAccessEvent.to_dict()
        createdEvent = JsonFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileAccessEvent.to_json()
        createdEvent = JsonFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileAccessEvent)
        assert createdEvent.accessorName == self.jsonFileAccessEvent.accessorName
        assert createdEvent.accessType == self.jsonFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileAccessEvent.to_bytes()
        createdEvent = JsonFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileAccessEvent)
        assert createdEvent.accessorName == self.jsonFileAccessEvent.accessorName
        assert createdEvent.accessType == self.jsonFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.jsonFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.jsonFileAccessEvent.accessorName = "monitor_node"
        assert self.jsonFileAccessEvent.accessorName == "monitor_node"

        self.jsonFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileAccessEvent.accessorName = "blocked"
        self.jsonFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.jsonFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.jsonFileAccessEvent.accessType = "verify"
        assert self.jsonFileAccessEvent.accessType == "verify"

        self.jsonFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileAccessEvent.accessType = "blocked"
        self.jsonFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.jsonFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.jsonFileAccessEvent, "_accessorName", new=123):
            assert self.jsonFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.jsonFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.jsonFileAccessEvent, "_accessType", new=123):
            assert self.jsonFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.jsonFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileAccessEvent.update(updateData) == True
        assert self.jsonFileAccessEvent.id == 99
        assert self.jsonFileAccessEvent.accessorName == "security_daemon"
        assert self.jsonFileAccessEvent.accessType == "verify"
        assert self.jsonFileAccessEvent.targetId == 88

        assert self.jsonFileAccessEvent.update(False) == False
        assert self.jsonFileAccessEvent.update({"unknownOnly": 123}) == False

        self.jsonFileAccessEvent._readOnly = True
        assert self.jsonFileAccessEvent.update(updateData) == False
        self.jsonFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileAccessEvent, 'check_conformity', return_value=False):
            assert self.jsonFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.jsonFileAccessEvent.from_dict(data) == True
        assert self.jsonFileAccessEvent.accessorName == "cli_inspector"
        assert self.jsonFileAccessEvent.accessType == "read"

        assert self.jsonFileAccessEvent.from_dict(False) == False
        assert self.jsonFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileAccessEvent._readOnly = True
        assert self.jsonFileAccessEvent.from_dict(data) == False
        self.jsonFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileAccessEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileAccessEvent.set_target_from_file, self.jsonFileAccessEvent.set_target_from_instance):
            self.jsonFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAccessEvent.targetId == 55
            assert self.jsonFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAccessEvent.targetClassName == "CustomFile"
            assert self.jsonFileAccessEvent.targetClassId == 12
            assert self.jsonFileAccessEvent.targetClassCode == 0x120
            assert self.jsonFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileAccessEvent.targetId == 55
            assert self.jsonFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileAccessEvent.lock()
        assert self.jsonFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileAccessEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileAccessEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileAccessEvent.targetFileName == "updated.json"
        assert self.jsonFileAccessEvent.targetFileSize == 88
        assert self.jsonFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileAccessEvent.targetId == 43
        assert self.jsonFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileAccessEvent, attrName, new=badValue):
                assert self.jsonFileAccessEvent.check_attributes_conformity() == False
                assert self.jsonFileAccessEvent.to_dict() == {}
                assert str(self.jsonFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileAccessEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of json file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file access event_identity",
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
                JsonFileAccessEvent.__init_from_dict__(instance.to_dict()),
                JsonFileAccessEvent.__init_from_json__(instance.to_json()),
                JsonFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileAccessEvent, FileEvent)
        assert isinstance(self.jsonFileAccessEvent, FileAccessEvent)
        assert isinstance(self.jsonFileAccessEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileAccessEvent.set_target_from_file, self.jsonFileAccessEvent.set_target_from_instance):
            self.jsonFileAccessEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileAccessEvent.targetJsonIsValid == True
            assert self.jsonFileAccessEvent.targetJsonRootType == "object"
            assert self.jsonFileAccessEvent.targetJsonLength == 2

            checksum = self.jsonFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileAccessEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileAccessEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileAccessEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileAccessEvent, attrName, newValue)
            assert getattr(self.jsonFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileAccessEvent, attrName, badValue)

            assert getattr(self.jsonFileAccessEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileAccessEvent, attrName)
            assert getattr(self.jsonFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileAccessEvent.check_attributes_conformity() == False
            assert self.jsonFileAccessEvent.to_dict() == {}
            assert str(self.jsonFileAccessEvent) == "class not conform"

            setattr(self.jsonFileAccessEvent, f"_{attrName}", goodValue)
            assert self.jsonFileAccessEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileAccessEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileAccessEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileAccessEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileAccessEvent.to_dict()
        checksum = self.jsonFileAccessEvent.checksum

        assert self.jsonFileAccessEvent.update("not_a_dict") == False
        assert self.jsonFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileAccessEvent.from_dict("not_a_dict") == False
        assert self.jsonFileAccessEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileAccessEvent.checksum == checksum

        with mock.patch.object(FileAccessEvent, "to_dict", return_value=False):
            assert self.jsonFileAccessEvent.to_dict() == {}
        with mock.patch.object(FileAccessEvent, "from_dict", return_value=False):
            assert self.jsonFileAccessEvent.from_dict(data) == False
        with mock.patch.object(FileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileAccessEvent.check_attributes_conformity() == False

        self.jsonFileAccessEvent.lock()
        assert self.jsonFileAccessEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileAccessEvent.from_dict(data) == False

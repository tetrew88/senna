"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileInspected import *

class Test_jsonFileInspected_u(unittest.TestCase):
    """
        testing class of the JsonFileInspected

            attribute:
                jsonFileInspected: class to test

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
        self.jsonFileInspected = JsonFileInspected(
            id=1,
            accessorName="debug_console",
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
            event="json file inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileInspected",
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
        assert isinstance(self.jsonFileInspected, JsonFileInspected)
        assert isinstance(self.jsonFileInspected, FileAccessEvent)
        assert isinstance(self.jsonFileInspected, ClassAccessEvent)
        assert isinstance(self.jsonFileInspected, JsonFileEvent)
        assert isinstance(self.jsonFileInspected, ClassEvent)
        assert isinstance(self.jsonFileInspected, Event)
        assert isinstance(self.jsonFileInspected, MainClass)
        assert isinstance(self.jsonFileInspected, Exception)

        assert self.jsonFileInspected.id == 1
        assert self.jsonFileInspected.accessorName == "debug_console"
        assert self.jsonFileInspected.accessType == "inspect"
        assert self.jsonFileInspected.targetFilePath == "data/report.json"
        assert self.jsonFileInspected.targetFileName == "report.json"
        assert self.jsonFileInspected.targetFileSize == 100
        assert self.jsonFileInspected.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileInspected.targetId == 42
        assert self.jsonFileInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileInspected.eventType == "jsonFileAccessEvent"
        assert self.jsonFileInspected.event == "json file inspected"
        assert self.jsonFileInspected.classType == "JsonFileInspected"
        assert self.jsonFileInspected.className == "JsonFileInspected"
        assert self.jsonFileInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileAccessEvent"
        assert defaultEvt.event == "json file inspected"
        assert defaultEvt.classType == "JsonFileInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileInspected):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileInspected(accessorName=123)
        with self.assertRaises(TypeError):
            JsonFileInspected(accessType=123)
        with self.assertRaises(TypeError):
            JsonFileInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileInspected.to_dict()
        createdEvent = JsonFileInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileInspected.to_json()
        createdEvent = JsonFileInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileInspected.to_bytes()
        createdEvent = JsonFileInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileInspected.set_target_from_file, self.jsonFileInspected.set_target_from_instance):
            self.jsonFileInspected.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileInspected.targetId == 55
            assert self.jsonFileInspected.targetClassUuid == sourceFile.uuid
            assert self.jsonFileInspected.targetClassName == "CustomFile"
            assert self.jsonFileInspected.targetClassId == 12
            assert self.jsonFileInspected.targetClassCode == 0x120
            assert self.jsonFileInspected.targetFilePath == sourceFile.filePath
            assert self.jsonFileInspected.targetFileName == sourceFile.fileName
            assert self.jsonFileInspected.targetFileSize == sourceFile.fileSize
            assert self.jsonFileInspected.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileInspected.targetId == 55
            assert self.jsonFileInspected.targetFileSize == sourceFile.fileSize

        self.jsonFileInspected.lock()
        assert self.jsonFileInspected.set_target_from_file(sourceFile) == False
        assert self.jsonFileInspected.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileInspected.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileInspected.update({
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
        assert self.jsonFileInspected.targetFilePath == "data/updated.json"
        assert self.jsonFileInspected.targetFileName == "updated.json"
        assert self.jsonFileInspected.targetFileSize == 88
        assert self.jsonFileInspected.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileInspected.targetId == 43
        assert self.jsonFileInspected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileInspected(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="json file inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of json file inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file inspected event_identity",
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
                JsonFileInspected.__init_from_dict__(instance.to_dict()),
                JsonFileInspected.__init_from_json__(instance.to_json()),
                JsonFileInspected.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileInspected, FileEvent)
        assert isinstance(self.jsonFileInspected, FileAccessEvent)
        assert isinstance(self.jsonFileInspected, FileInspected)
        assert isinstance(self.jsonFileInspected, JsonFileEvent)
        assert isinstance(self.jsonFileInspected, JsonFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileInspected.set_target_from_file, self.jsonFileInspected.set_target_from_instance):
            self.jsonFileInspected.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileInspected.targetClassUuid == sourceFile.uuid
            assert self.jsonFileInspected.targetFilePath == sourceFile.filePath
            assert self.jsonFileInspected.targetJsonIsValid == True
            assert self.jsonFileInspected.targetJsonRootType == "object"
            assert self.jsonFileInspected.targetJsonLength == 2

            checksum = self.jsonFileInspected.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileInspected.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileInspected()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileInspected(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileInspected(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileInspected(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileInspected, attrName, newValue)
            assert getattr(self.jsonFileInspected, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileInspected, attrName, badValue)

            assert getattr(self.jsonFileInspected, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileInspected, attrName)
            assert getattr(self.jsonFileInspected, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileInspected, f"_{attrName}", badValue)
            assert getattr(self.jsonFileInspected, f"check_{attrName}_conformity")() == False
            assert self.jsonFileInspected.check_attributes_conformity() == False
            assert self.jsonFileInspected.to_dict() == {}
            assert str(self.jsonFileInspected) == "class not conform"

            setattr(self.jsonFileInspected, f"_{attrName}", goodValue)
            assert self.jsonFileInspected.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileInspected.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileInspected.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileInspected
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileInspected.to_dict()
        checksum = self.jsonFileInspected.checksum

        assert self.jsonFileInspected.update("not_a_dict") == False
        assert self.jsonFileInspected.update({"unknownKey": 1}) == False
        assert self.jsonFileInspected.from_dict("not_a_dict") == False
        assert self.jsonFileInspected.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileInspected.checksum == checksum

        with mock.patch.object(FileInspected, "to_dict", return_value=False):
            assert self.jsonFileInspected.to_dict() == {}
        with mock.patch.object(FileInspected, "from_dict", return_value=False):
            assert self.jsonFileInspected.from_dict(data) == False
        with mock.patch.object(FileInspected, "check_attributes_conformity", return_value=False):
            assert self.jsonFileInspected.check_attributes_conformity() == False

        self.jsonFileInspected.lock()
        assert self.jsonFileInspected.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileInspected.from_dict(data) == False

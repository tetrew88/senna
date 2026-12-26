"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileRead import *

class Test_jsonFileRead_u(unittest.TestCase):
    """
        testing class of the JsonFileRead

            attribute:
                jsonFileRead: class to test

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
        self.jsonFileRead = JsonFileRead(
            id=1,
            accessorName="debug_console",
            accessType="read",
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
            event="json file read",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileRead",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileRead",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileReadTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileRead, JsonFileRead)
        assert isinstance(self.jsonFileRead, FileAccessEvent)
        assert isinstance(self.jsonFileRead, ClassAccessEvent)
        assert isinstance(self.jsonFileRead, JsonFileEvent)
        assert isinstance(self.jsonFileRead, ClassEvent)
        assert isinstance(self.jsonFileRead, Event)
        assert isinstance(self.jsonFileRead, MainClass)
        assert isinstance(self.jsonFileRead, Exception)

        assert self.jsonFileRead.id == 1
        assert self.jsonFileRead.accessorName == "debug_console"
        assert self.jsonFileRead.accessType == "read"
        assert self.jsonFileRead.targetFilePath == "data/report.json"
        assert self.jsonFileRead.targetFileName == "report.json"
        assert self.jsonFileRead.targetFileSize == 100
        assert self.jsonFileRead.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileRead.targetId == 42
        assert self.jsonFileRead.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileRead.eventType == "jsonFileAccessEvent"
        assert self.jsonFileRead.event == "json file read"
        assert self.jsonFileRead.classType == "JsonFileRead"
        assert self.jsonFileRead.className == "JsonFileRead"
        assert self.jsonFileRead.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileRead(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "read"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileAccessEvent"
        assert defaultEvt.event == "json file read"
        assert defaultEvt.classType == "JsonFileRead"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileRead):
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
            JsonFileRead(accessorName=123)
        with self.assertRaises(TypeError):
            JsonFileRead(accessType=123)
        with self.assertRaises(TypeError):
            JsonFileRead(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileRead.to_dict()
        createdEvent = JsonFileRead.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRead.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileRead.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileRead.to_json()
        createdEvent = JsonFileRead.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRead.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileRead.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileRead.to_bytes()
        createdEvent = JsonFileRead.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRead.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileRead.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileRead.set_target_from_file, self.jsonFileRead.set_target_from_instance):
            self.jsonFileRead.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileRead.targetId == 55
            assert self.jsonFileRead.targetClassUuid == sourceFile.uuid
            assert self.jsonFileRead.targetClassName == "CustomFile"
            assert self.jsonFileRead.targetClassId == 12
            assert self.jsonFileRead.targetClassCode == 0x120
            assert self.jsonFileRead.targetFilePath == sourceFile.filePath
            assert self.jsonFileRead.targetFileName == sourceFile.fileName
            assert self.jsonFileRead.targetFileSize == sourceFile.fileSize
            assert self.jsonFileRead.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileRead.targetId == 55
            assert self.jsonFileRead.targetFileSize == sourceFile.fileSize

        self.jsonFileRead.lock()
        assert self.jsonFileRead.set_target_from_file(sourceFile) == False
        assert self.jsonFileRead.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileRead.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileRead.update({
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
        assert self.jsonFileRead.targetFilePath == "data/updated.json"
        assert self.jsonFileRead.targetFileName == "updated.json"
        assert self.jsonFileRead.targetFileSize == 88
        assert self.jsonFileRead.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileRead.targetId == 43
        assert self.jsonFileRead.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileRead(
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
            event="json file read_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRead_identity",
            description="instance of json file read event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRead_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file read event_identity",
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
                JsonFileRead.__init_from_dict__(instance.to_dict()),
                JsonFileRead.__init_from_json__(instance.to_json()),
                JsonFileRead.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileRead, FileEvent)
        assert isinstance(self.jsonFileRead, FileAccessEvent)
        assert isinstance(self.jsonFileRead, FileRead)
        assert isinstance(self.jsonFileRead, JsonFileEvent)
        assert isinstance(self.jsonFileRead, JsonFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileRead.set_target_from_file, self.jsonFileRead.set_target_from_instance):
            self.jsonFileRead.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileRead.targetClassUuid == sourceFile.uuid
            assert self.jsonFileRead.targetFilePath == sourceFile.filePath
            assert self.jsonFileRead.targetJsonIsValid == True
            assert self.jsonFileRead.targetJsonRootType == "object"
            assert self.jsonFileRead.targetJsonLength == 2

            checksum = self.jsonFileRead.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileRead.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileRead()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileRead(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileRead(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileRead(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileRead, attrName, newValue)
            assert getattr(self.jsonFileRead, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileRead, attrName, badValue)

            assert getattr(self.jsonFileRead, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileRead, attrName)
            assert getattr(self.jsonFileRead, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileRead, f"_{attrName}", badValue)
            assert getattr(self.jsonFileRead, f"check_{attrName}_conformity")() == False
            assert self.jsonFileRead.check_attributes_conformity() == False
            assert self.jsonFileRead.to_dict() == {}
            assert str(self.jsonFileRead) == "class not conform"

            setattr(self.jsonFileRead, f"_{attrName}", goodValue)
            assert self.jsonFileRead.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileRead.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileRead.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileRead
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileRead.to_dict()
        checksum = self.jsonFileRead.checksum

        assert self.jsonFileRead.update("not_a_dict") == False
        assert self.jsonFileRead.update({"unknownKey": 1}) == False
        assert self.jsonFileRead.from_dict("not_a_dict") == False
        assert self.jsonFileRead.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileRead.checksum == checksum

        with mock.patch.object(FileRead, "to_dict", return_value=False):
            assert self.jsonFileRead.to_dict() == {}
        with mock.patch.object(FileRead, "from_dict", return_value=False):
            assert self.jsonFileRead.from_dict(data) == False
        with mock.patch.object(FileRead, "check_attributes_conformity", return_value=False):
            assert self.jsonFileRead.check_attributes_conformity() == False

        self.jsonFileRead.lock()
        assert self.jsonFileRead.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileRead.from_dict(data) == False

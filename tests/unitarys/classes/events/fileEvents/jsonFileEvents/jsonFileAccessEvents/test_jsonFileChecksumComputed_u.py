"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumComputed import *

class Test_jsonFileChecksumComputed_u(unittest.TestCase):
    """
        testing class of the JsonFileChecksumComputed

            attribute:
                jsonFileChecksumComputed: class to test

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
        self.jsonFileChecksumComputed = JsonFileChecksumComputed(
            id=1,
            accessorName="debug_console",
            accessType="checksum",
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
            event="json file checksum computed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileChecksumComputed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileChecksumComputed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumComputedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileChecksumComputed, JsonFileChecksumComputed)
        assert isinstance(self.jsonFileChecksumComputed, FileAccessEvent)
        assert isinstance(self.jsonFileChecksumComputed, ClassAccessEvent)
        assert isinstance(self.jsonFileChecksumComputed, JsonFileEvent)
        assert isinstance(self.jsonFileChecksumComputed, ClassEvent)
        assert isinstance(self.jsonFileChecksumComputed, Event)
        assert isinstance(self.jsonFileChecksumComputed, MainClass)
        assert isinstance(self.jsonFileChecksumComputed, Exception)

        assert self.jsonFileChecksumComputed.id == 1
        assert self.jsonFileChecksumComputed.accessorName == "debug_console"
        assert self.jsonFileChecksumComputed.accessType == "checksum"
        assert self.jsonFileChecksumComputed.targetFilePath == "data/report.json"
        assert self.jsonFileChecksumComputed.targetFileName == "report.json"
        assert self.jsonFileChecksumComputed.targetFileSize == 100
        assert self.jsonFileChecksumComputed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileChecksumComputed.targetId == 42
        assert self.jsonFileChecksumComputed.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileChecksumComputed.eventType == "jsonFileAccessEvent"
        assert self.jsonFileChecksumComputed.event == "json file checksum computed"
        assert self.jsonFileChecksumComputed.classType == "JsonFileChecksumComputed"
        assert self.jsonFileChecksumComputed.className == "JsonFileChecksumComputed"
        assert self.jsonFileChecksumComputed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileChecksumComputed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "checksum"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileAccessEvent"
        assert defaultEvt.event == "json file checksum computed"
        assert defaultEvt.classType == "JsonFileChecksumComputed"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileChecksumComputed):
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
            JsonFileChecksumComputed(accessorName=123)
        with self.assertRaises(TypeError):
            JsonFileChecksumComputed(accessType=123)
        with self.assertRaises(TypeError):
            JsonFileChecksumComputed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileChecksumComputed.to_dict()
        createdEvent = JsonFileChecksumComputed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileChecksumComputed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileChecksumComputed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileChecksumComputed.to_json()
        createdEvent = JsonFileChecksumComputed.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileChecksumComputed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileChecksumComputed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileChecksumComputed.to_bytes()
        createdEvent = JsonFileChecksumComputed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileChecksumComputed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileChecksumComputed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileChecksumComputed.set_target_from_file, self.jsonFileChecksumComputed.set_target_from_instance):
            self.jsonFileChecksumComputed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileChecksumComputed.targetId == 55
            assert self.jsonFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.jsonFileChecksumComputed.targetClassName == "CustomFile"
            assert self.jsonFileChecksumComputed.targetClassId == 12
            assert self.jsonFileChecksumComputed.targetClassCode == 0x120
            assert self.jsonFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.jsonFileChecksumComputed.targetFileName == sourceFile.fileName
            assert self.jsonFileChecksumComputed.targetFileSize == sourceFile.fileSize
            assert self.jsonFileChecksumComputed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileChecksumComputed.targetId == 55
            assert self.jsonFileChecksumComputed.targetFileSize == sourceFile.fileSize

        self.jsonFileChecksumComputed.lock()
        assert self.jsonFileChecksumComputed.set_target_from_file(sourceFile) == False
        assert self.jsonFileChecksumComputed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileChecksumComputed.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileChecksumComputed.update({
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
        assert self.jsonFileChecksumComputed.targetFilePath == "data/updated.json"
        assert self.jsonFileChecksumComputed.targetFileName == "updated.json"
        assert self.jsonFileChecksumComputed.targetFileSize == 88
        assert self.jsonFileChecksumComputed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileChecksumComputed.targetId == 43
        assert self.jsonFileChecksumComputed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileChecksumComputed(
            accessorName="_identity",
            accessType="checksum_identity",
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
            event="json file checksum computed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumComputed_identity",
            description="instance of json file checksum computed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumComputed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file checksum computed event_identity",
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
                JsonFileChecksumComputed.__init_from_dict__(instance.to_dict()),
                JsonFileChecksumComputed.__init_from_json__(instance.to_json()),
                JsonFileChecksumComputed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileChecksumComputed, FileEvent)
        assert isinstance(self.jsonFileChecksumComputed, FileAccessEvent)
        assert isinstance(self.jsonFileChecksumComputed, FileChecksumComputed)
        assert isinstance(self.jsonFileChecksumComputed, JsonFileEvent)
        assert isinstance(self.jsonFileChecksumComputed, JsonFileAccessEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileChecksumComputed.set_target_from_file, self.jsonFileChecksumComputed.set_target_from_instance):
            self.jsonFileChecksumComputed.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.jsonFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.jsonFileChecksumComputed.targetJsonIsValid == True
            assert self.jsonFileChecksumComputed.targetJsonRootType == "object"
            assert self.jsonFileChecksumComputed.targetJsonLength == 2

            checksum = self.jsonFileChecksumComputed.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileChecksumComputed.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileChecksumComputed()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileChecksumComputed(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileChecksumComputed(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileChecksumComputed(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileChecksumComputed, attrName, newValue)
            assert getattr(self.jsonFileChecksumComputed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileChecksumComputed, attrName, badValue)

            assert getattr(self.jsonFileChecksumComputed, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileChecksumComputed, attrName)
            assert getattr(self.jsonFileChecksumComputed, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileChecksumComputed, f"_{attrName}", badValue)
            assert getattr(self.jsonFileChecksumComputed, f"check_{attrName}_conformity")() == False
            assert self.jsonFileChecksumComputed.check_attributes_conformity() == False
            assert self.jsonFileChecksumComputed.to_dict() == {}
            assert str(self.jsonFileChecksumComputed) == "class not conform"

            setattr(self.jsonFileChecksumComputed, f"_{attrName}", goodValue)
            assert self.jsonFileChecksumComputed.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileChecksumComputed.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileChecksumComputed.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileChecksumComputed
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileChecksumComputed.to_dict()
        checksum = self.jsonFileChecksumComputed.checksum

        assert self.jsonFileChecksumComputed.update("not_a_dict") == False
        assert self.jsonFileChecksumComputed.update({"unknownKey": 1}) == False
        assert self.jsonFileChecksumComputed.from_dict("not_a_dict") == False
        assert self.jsonFileChecksumComputed.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileChecksumComputed.checksum == checksum

        with mock.patch.object(FileChecksumComputed, "to_dict", return_value=False):
            assert self.jsonFileChecksumComputed.to_dict() == {}
        with mock.patch.object(FileChecksumComputed, "from_dict", return_value=False):
            assert self.jsonFileChecksumComputed.from_dict(data) == False
        with mock.patch.object(FileChecksumComputed, "check_attributes_conformity", return_value=False):
            assert self.jsonFileChecksumComputed.check_attributes_conformity() == False

        self.jsonFileChecksumComputed.lock()
        assert self.jsonFileChecksumComputed.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileChecksumComputed.from_dict(data) == False

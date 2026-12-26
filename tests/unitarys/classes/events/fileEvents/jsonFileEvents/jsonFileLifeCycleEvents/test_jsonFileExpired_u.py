"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileExpired import *

class Test_jsonFileExpired_u(unittest.TestCase):
    """
        testing class of the JsonFileExpired

            attribute:
                jsonFileExpired: class to test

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
        self.jsonFileExpired = JsonFileExpired(
            id=1,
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
            eventType="jsonFileExpired",
            event="json file expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileExpired, JsonFileExpired)
        assert isinstance(self.jsonFileExpired, FileLifeCycleEvent)
        assert isinstance(self.jsonFileExpired, ClassLifeCycleEvent)
        assert isinstance(self.jsonFileExpired, JsonFileEvent)
        assert isinstance(self.jsonFileExpired, ClassEvent)
        assert isinstance(self.jsonFileExpired, Event)
        assert isinstance(self.jsonFileExpired, MainClass)
        assert isinstance(self.jsonFileExpired, Exception)

        assert self.jsonFileExpired.id == 1
        assert self.jsonFileExpired.targetFilePath == "data/report.json"
        assert self.jsonFileExpired.targetFileName == "report.json"
        assert self.jsonFileExpired.targetFileSize == 100
        assert self.jsonFileExpired.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileExpired.targetId == 42
        assert self.jsonFileExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileExpired.targetClassName == "TestTargetFile"
        assert self.jsonFileExpired.targetClassId == 10
        assert self.jsonFileExpired.targetClassCode == 0x100
        assert self.jsonFileExpired.eventType == "jsonFileExpired"
        assert self.jsonFileExpired.event == "json file expired"
        assert self.jsonFileExpired.classType == "JsonFileExpired"
        assert self.jsonFileExpired.className == "JsonFileExpired"
        assert self.jsonFileExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileExpired = JsonFileExpired(readOnly=False)
        assert defaultFileExpired.id == 0
        assert defaultFileExpired.targetId == 0
        assert defaultFileExpired.targetClassUuid == ""
        assert defaultFileExpired.eventType == "jsonFileLifeCycleEvent"
        assert defaultFileExpired.event == "json file expired"
        assert defaultFileExpired.classType == "JsonFileExpired"
        assert defaultFileExpired.className == "JsonFileExpired"
        assert defaultFileExpired.isConform == True

        with self.assertRaises(JsonFileExpired):
            raise defaultFileExpired
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(JsonFileEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassEvent):
            raise defaultFileExpired
        with self.assertRaises(Event):
            raise defaultFileExpired

        with self.assertRaises(TypeError):
            JsonFileExpired(id="bad_int")
        with self.assertRaises(TypeError):
            JsonFileExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileExpired.to_dict()
        createdEvent = JsonFileExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonFileExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileExpired.to_json()
        createdEvent = JsonFileExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonFileExpired.id
        assert createdEvent.targetId == self.jsonFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileExpired.to_bytes()
        createdEvent = JsonFileExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonFileExpired.id
        assert createdEvent.targetId == self.jsonFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileExpired.set_target_from_file, self.jsonFileExpired.set_target_from_instance):
            self.jsonFileExpired.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileExpired.targetId == 55
            assert self.jsonFileExpired.targetClassUuid == sourceFile.uuid
            assert self.jsonFileExpired.targetClassName == "CustomFile"
            assert self.jsonFileExpired.targetClassId == 12
            assert self.jsonFileExpired.targetClassCode == 0x120
            assert self.jsonFileExpired.targetFilePath == sourceFile.filePath
            assert self.jsonFileExpired.targetFileName == sourceFile.fileName
            assert self.jsonFileExpired.targetFileSize == sourceFile.fileSize
            assert self.jsonFileExpired.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileExpired.targetId == 55
            assert self.jsonFileExpired.targetFileSize == sourceFile.fileSize

        self.jsonFileExpired.lock()
        assert self.jsonFileExpired.set_target_from_file(sourceFile) == False
        assert self.jsonFileExpired.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileExpired.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileExpired.update({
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
        assert self.jsonFileExpired.targetFilePath == "data/updated.json"
        assert self.jsonFileExpired.targetFileName == "updated.json"
        assert self.jsonFileExpired.targetFileSize == 88
        assert self.jsonFileExpired.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileExpired.targetId == 43
        assert self.jsonFileExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileExpired(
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
            eventType="fileLifeCycleEvent_identity",
            event="json file expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExpired_identity",
            description="instance of json file expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file expired event_identity",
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
                JsonFileExpired.__init_from_dict__(instance.to_dict()),
                JsonFileExpired.__init_from_json__(instance.to_json()),
                JsonFileExpired.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileExpired, FileEvent)
        assert isinstance(self.jsonFileExpired, FileLifeCycleEvent)
        assert isinstance(self.jsonFileExpired, FileExpired)
        assert isinstance(self.jsonFileExpired, JsonFileEvent)
        assert isinstance(self.jsonFileExpired, JsonFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileExpired.set_target_from_file, self.jsonFileExpired.set_target_from_instance):
            self.jsonFileExpired.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileExpired.targetClassUuid == sourceFile.uuid
            assert self.jsonFileExpired.targetFilePath == sourceFile.filePath
            assert self.jsonFileExpired.targetJsonIsValid == True
            assert self.jsonFileExpired.targetJsonRootType == "object"
            assert self.jsonFileExpired.targetJsonLength == 2

            checksum = self.jsonFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileExpired.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileExpired()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileExpired(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileExpired(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileExpired(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileExpired, attrName, newValue)
            assert getattr(self.jsonFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileExpired, attrName, badValue)

            assert getattr(self.jsonFileExpired, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileExpired, attrName)
            assert getattr(self.jsonFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileExpired, f"_{attrName}", badValue)
            assert getattr(self.jsonFileExpired, f"check_{attrName}_conformity")() == False
            assert self.jsonFileExpired.check_attributes_conformity() == False
            assert self.jsonFileExpired.to_dict() == {}
            assert str(self.jsonFileExpired) == "class not conform"

            setattr(self.jsonFileExpired, f"_{attrName}", goodValue)
            assert self.jsonFileExpired.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileExpired.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileExpired.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileExpired
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileExpired.to_dict()
        checksum = self.jsonFileExpired.checksum

        assert self.jsonFileExpired.update("not_a_dict") == False
        assert self.jsonFileExpired.update({"unknownKey": 1}) == False
        assert self.jsonFileExpired.from_dict("not_a_dict") == False
        assert self.jsonFileExpired.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileExpired.checksum == checksum

        with mock.patch.object(FileExpired, "to_dict", return_value=False):
            assert self.jsonFileExpired.to_dict() == {}
        with mock.patch.object(FileExpired, "from_dict", return_value=False):
            assert self.jsonFileExpired.from_dict(data) == False
        with mock.patch.object(FileExpired, "check_attributes_conformity", return_value=False):
            assert self.jsonFileExpired.check_attributes_conformity() == False

        self.jsonFileExpired.lock()
        assert self.jsonFileExpired.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileExpired.from_dict(data) == False

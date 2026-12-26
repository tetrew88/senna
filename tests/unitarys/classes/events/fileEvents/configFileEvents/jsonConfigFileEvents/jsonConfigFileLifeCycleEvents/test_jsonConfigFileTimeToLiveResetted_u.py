"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveResetted import *

class Test_jsonConfigFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileTimeToLiveResetted

            attribute:
                jsonConfigFileTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonConfigFileTimeToLiveResetted = JsonConfigFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            eventType="jsonConfigFileLifeCycleEvent",
            event="json config file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonConfigFileTimeToLiveResetted)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, Event)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, MainClass)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, Exception)

        assert self.jsonConfigFileTimeToLiveResetted.id == 1
        assert self.jsonConfigFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.jsonConfigFileTimeToLiveResetted.newTimeToLive == 120
        assert self.jsonConfigFileTimeToLiveResetted.targetFilePath == "data/report.json"
        assert self.jsonConfigFileTimeToLiveResetted.targetFileName == "report.json"
        assert self.jsonConfigFileTimeToLiveResetted.targetFileSize == 100
        assert self.jsonConfigFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileTimeToLiveResetted.targetId == 42
        assert self.jsonConfigFileTimeToLiveResetted.eventType == "jsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileTimeToLiveResetted.event == "json config file time to live resetted"
        assert self.jsonConfigFileTimeToLiveResetted.classType == "JsonConfigFileTimeToLiveResetted"
        assert self.jsonConfigFileTimeToLiveResetted.className == "JsonConfigFileTimeToLiveResetted"
        assert self.jsonConfigFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileLifeCycleEvent"
        assert defaultEvt.event == "json config file time to live resetted"
        assert defaultEvt.classType == "JsonConfigFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileTimeToLiveResetted.to_dict()
        createdEvent = JsonConfigFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileTimeToLiveResetted.to_json()
        createdEvent = JsonConfigFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileTimeToLiveResetted.to_bytes()
        createdEvent = JsonConfigFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = JsonConfigFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.jsonConfigFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.jsonConfigFileTimeToLiveResetted.targetId == 77
        assert self.jsonConfigFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.jsonConfigFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.jsonConfigFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.jsonConfigFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.jsonConfigFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.jsonConfigFileTimeToLiveResetted._readOnly = True
        assert self.jsonConfigFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.jsonConfigFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileTimeToLiveResetted.set_target_from_file, self.jsonConfigFileTimeToLiveResetted.set_target_from_instance):
            self.jsonConfigFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTimeToLiveResetted.targetId == 55
            assert self.jsonConfigFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.jsonConfigFileTimeToLiveResetted.targetClassId == 12
            assert self.jsonConfigFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.jsonConfigFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileTimeToLiveResetted.targetId == 55
            assert self.jsonConfigFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.jsonConfigFileTimeToLiveResetted.newTimeToLive == 3600

        self.jsonConfigFileTimeToLiveResetted.lock()
        assert self.jsonConfigFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileTimeToLiveResetted.update({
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
        assert self.jsonConfigFileTimeToLiveResetted.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileTimeToLiveResetted.targetFileName == "updated.json"
        assert self.jsonConfigFileTimeToLiveResetted.targetFileSize == 88
        assert self.jsonConfigFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileTimeToLiveResetted.targetId == 43
        assert self.jsonConfigFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            eventType="fileLifeCycleEvent_identity",
            event="json config file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of json config file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file time to live resetted event_identity",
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
                JsonConfigFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                JsonConfigFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                JsonConfigFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonFileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonFileTimeToLiveResetted)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, ConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, ConfigFileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, ConfigFileTimeToLiveResetted)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveResetted, JsonConfigFileTimeToLiveUpdated)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileTimeToLiveResetted.set_target_from_file, self.jsonConfigFileTimeToLiveResetted.set_target_from_instance):
            self.jsonConfigFileTimeToLiveResetted.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTimeToLiveResetted.targetJsonIsValid == True
            assert self.jsonConfigFileTimeToLiveResetted.targetJsonRootType == "object"
            assert self.jsonConfigFileTimeToLiveResetted.targetJsonLength == 2

            checksum = self.jsonConfigFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTimeToLiveResetted.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileTimeToLiveResetted()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.jsonConfigFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.jsonConfigFileTimeToLiveResetted, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileTimeToLiveResetted, attrName)
            assert getattr(self.jsonConfigFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.jsonConfigFileTimeToLiveResetted.to_dict() == {}
            assert str(self.jsonConfigFileTimeToLiveResetted) == "class not conform"

            setattr(self.jsonConfigFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileTimeToLiveResetted.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileTimeToLiveResetted.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTimeToLiveResetted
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

        for setTarget in (self.jsonConfigFileTimeToLiveResetted.set_target_from_file, self.jsonConfigFileTimeToLiveResetted.set_target_from_instance):
            self.jsonConfigFileTimeToLiveResetted.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTimeToLiveResetted.targetConfigIsValid == True
            assert self.jsonConfigFileTimeToLiveResetted.targetConfigFormat == "json"
            assert self.jsonConfigFileTimeToLiveResetted.targetConfigIsComplete == True

            checksum = self.jsonConfigFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTimeToLiveResetted.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileTimeToLiveResetted()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveResetted(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.jsonConfigFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.jsonConfigFileTimeToLiveResetted, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileTimeToLiveResetted, attrName)
            assert getattr(self.jsonConfigFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.jsonConfigFileTimeToLiveResetted.to_dict() == {}
            assert str(self.jsonConfigFileTimeToLiveResetted) == "class not conform"

            setattr(self.jsonConfigFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileTimeToLiveResetted.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileTimeToLiveResetted.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTimeToLiveResetted
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileTimeToLiveResetted.to_dict()
        checksum = self.jsonConfigFileTimeToLiveResetted.checksum

        assert self.jsonConfigFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.jsonConfigFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.jsonConfigFileTimeToLiveResetted.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(JsonFileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.jsonConfigFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(JsonFileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.jsonConfigFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(JsonFileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileTimeToLiveResetted.check_attributes_conformity() == False

        self.jsonConfigFileTimeToLiveResetted.lock()
        assert self.jsonConfigFileTimeToLiveResetted.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_json_file_with_timeToLive(self):
        assert self.jsonConfigFileTimeToLiveResetted.set_target_from_file(JsonConfigFile(id=2, timeToLive=120)) == True
        assert self.jsonConfigFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.jsonConfigFileTimeToLiveResetted.newTimeToLive == 120
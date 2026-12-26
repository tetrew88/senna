"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsEvent import *

class Test_jsonConfigFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileTagsEvent

            attribute:
                jsonConfigFileTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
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
        self.jsonConfigFileTagsEvent = JsonConfigFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="jsonConfigFileTagsEvent",
            event="json config file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileTagsEvent, JsonConfigFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, Event)
        assert isinstance(self.jsonConfigFileTagsEvent, MainClass)
        assert isinstance(self.jsonConfigFileTagsEvent, Exception)

        assert self.jsonConfigFileTagsEvent.id == 1
        assert self.jsonConfigFileTagsEvent.tagAction == "added"
        assert self.jsonConfigFileTagsEvent.targetTag == "critical_sensor"
        assert self.jsonConfigFileTagsEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileTagsEvent.targetFileName == "report.json"
        assert self.jsonConfigFileTagsEvent.targetFileSize == 100
        assert self.jsonConfigFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileTagsEvent.targetId == 42
        assert self.jsonConfigFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileTagsEvent.targetClassId == 10
        assert self.jsonConfigFileTagsEvent.targetClassCode == 0x100
        assert self.jsonConfigFileTagsEvent.eventType == "jsonConfigFileTagsEvent"
        assert self.jsonConfigFileTagsEvent.event == "json config file tags event"
        assert self.jsonConfigFileTagsEvent.classType == "JsonConfigFileTagsEvent"
        assert self.jsonConfigFileTagsEvent.className == "JsonConfigFileTagsEvent"
        assert self.jsonConfigFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = JsonConfigFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "jsonConfigFileTagsEvent"
        assert defaultFileTagsEvent.event == "json config file tags event"
        assert defaultFileTagsEvent.classType == "JsonConfigFileTagsEvent"
        assert defaultFileTagsEvent.className == "JsonConfigFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(JsonConfigFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileTagsEvent.to_dict()
        createdEvent = JsonConfigFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileTagsEvent.to_json()
        createdEvent = JsonConfigFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileTagsEvent)
        assert createdEvent.id == self.jsonConfigFileTagsEvent.id
        assert createdEvent.tagAction == self.jsonConfigFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.jsonConfigFileTagsEvent.targetTag
        assert createdEvent.targetId == self.jsonConfigFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileTagsEvent.to_bytes()
        createdEvent = JsonConfigFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileTagsEvent)
        assert createdEvent.id == self.jsonConfigFileTagsEvent.id
        assert createdEvent.tagAction == self.jsonConfigFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.jsonConfigFileTagsEvent.targetTag
        assert createdEvent.targetId == self.jsonConfigFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonConfigFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.jsonConfigFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.jsonConfigFileTagsEvent.tagAction = "removed"
        assert self.jsonConfigFileTagsEvent.tagAction == "removed"

        self.jsonConfigFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileTagsEvent.tagAction = "updated"
        self.jsonConfigFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.jsonConfigFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.jsonConfigFileTagsEvent.targetTag = "maintenance_mode"
        assert self.jsonConfigFileTagsEvent.targetTag == "maintenance_mode"

        self.jsonConfigFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileTagsEvent.targetTag = "blocked"
        self.jsonConfigFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.jsonConfigFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.jsonConfigFileTagsEvent, "_tagAction", new=123):
            assert self.jsonConfigFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.jsonConfigFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.jsonConfigFileTagsEvent, "_targetTag", new=123):
            assert self.jsonConfigFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileTagsEvent.update(updateData) == True
        assert self.jsonConfigFileTagsEvent.id == 99
        assert self.jsonConfigFileTagsEvent.tagAction == "removed"
        assert self.jsonConfigFileTagsEvent.targetTag == "obsolete_tag"
        assert self.jsonConfigFileTagsEvent.targetId == 88

        assert self.jsonConfigFileTagsEvent.update(False) == False
        assert self.jsonConfigFileTagsEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileTagsEvent._readOnly = True
        assert self.jsonConfigFileTagsEvent.update(updateData) == False
        self.jsonConfigFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileTagsEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.jsonConfigFileTagsEvent.from_dict(data) == True
        assert self.jsonConfigFileTagsEvent.tagAction == "updated"
        assert self.jsonConfigFileTagsEvent.targetTag == "new_tag"

        assert self.jsonConfigFileTagsEvent.from_dict(False) == False
        assert self.jsonConfigFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileTagsEvent._readOnly = True
        assert self.jsonConfigFileTagsEvent.from_dict(data) == False
        self.jsonConfigFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileTagsEvent) == "class not conform"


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

        for setTarget in (self.jsonConfigFileTagsEvent.set_target_from_file, self.jsonConfigFileTagsEvent.set_target_from_instance):
            self.jsonConfigFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagsEvent.targetId == 55
            assert self.jsonConfigFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagsEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileTagsEvent.targetClassId == 12
            assert self.jsonConfigFileTagsEvent.targetClassCode == 0x120
            assert self.jsonConfigFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileTagsEvent.targetId == 55
            assert self.jsonConfigFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileTagsEvent.lock()
        assert self.jsonConfigFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileTagsEvent.update({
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
        assert self.jsonConfigFileTagsEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileTagsEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileTagsEvent.targetFileSize == 88
        assert self.jsonConfigFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileTagsEvent.targetId == 43
        assert self.jsonConfigFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileTagsEvent, attrName, new=badValue):
                assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileTagsEvent.to_dict() == {}
                assert str(self.jsonConfigFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileTagsEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsEvent_identity",
            event="json config file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of json config file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file tags event_identity",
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
                JsonConfigFileTagsEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileTagsEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileTagsEvent, FileEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, FileTagsEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, JsonFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, ConfigFileTagsEvent)
        assert isinstance(self.jsonConfigFileTagsEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileTagsEvent.set_target_from_file, self.jsonConfigFileTagsEvent.set_target_from_instance):
            self.jsonConfigFileTagsEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagsEvent.targetJsonIsValid == True
            assert self.jsonConfigFileTagsEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileTagsEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTagsEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileTagsEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileTagsEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTagsEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileTagsEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileTagsEvent, attrName)
            assert getattr(self.jsonConfigFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileTagsEvent.to_dict() == {}
            assert str(self.jsonConfigFileTagsEvent) == "class not conform"

            setattr(self.jsonConfigFileTagsEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileTagsEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileTagsEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTagsEvent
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

        for setTarget in (self.jsonConfigFileTagsEvent.set_target_from_file, self.jsonConfigFileTagsEvent.set_target_from_instance):
            self.jsonConfigFileTagsEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTagsEvent.targetConfigIsValid == True
            assert self.jsonConfigFileTagsEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileTagsEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTagsEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileTagsEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTagsEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileTagsEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTagsEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileTagsEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileTagsEvent, attrName)
            assert getattr(self.jsonConfigFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileTagsEvent.to_dict() == {}
            assert str(self.jsonConfigFileTagsEvent) == "class not conform"

            setattr(self.jsonConfigFileTagsEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileTagsEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileTagsEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTagsEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileTagsEvent.to_dict()
        checksum = self.jsonConfigFileTagsEvent.checksum

        assert self.jsonConfigFileTagsEvent.update("not_a_dict") == False
        assert self.jsonConfigFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileTagsEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileTagsEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTagsEvent.checksum == checksum

        with mock.patch.object(JsonFileTagsEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileTagsEvent.to_dict() == {}
        with mock.patch.object(JsonFileTagsEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileTagsEvent.from_dict(data) == False
        with mock.patch.object(JsonFileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileTagsEvent.check_attributes_conformity() == False

        self.jsonConfigFileTagsEvent.lock()
        assert self.jsonConfigFileTagsEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTagsEvent.from_dict(data) == False
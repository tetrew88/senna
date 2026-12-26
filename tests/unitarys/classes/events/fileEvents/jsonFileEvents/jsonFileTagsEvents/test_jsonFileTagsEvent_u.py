"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsEvent import *

class Test_jsonFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileTagsEvent

            attribute:
                jsonFileTagsEvent: class to test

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
        self.jsonFileTagsEvent = JsonFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="jsonFileTagsEvent",
            event="json file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTagsEvent",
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
        assert isinstance(self.jsonFileTagsEvent, JsonFileTagsEvent)
        assert isinstance(self.jsonFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.jsonFileTagsEvent, JsonFileEvent)
        assert isinstance(self.jsonFileTagsEvent, ClassEvent)
        assert isinstance(self.jsonFileTagsEvent, Event)
        assert isinstance(self.jsonFileTagsEvent, MainClass)
        assert isinstance(self.jsonFileTagsEvent, Exception)

        assert self.jsonFileTagsEvent.id == 1
        assert self.jsonFileTagsEvent.tagAction == "added"
        assert self.jsonFileTagsEvent.targetTag == "critical_sensor"
        assert self.jsonFileTagsEvent.targetFilePath == "data/report.json"
        assert self.jsonFileTagsEvent.targetFileName == "report.json"
        assert self.jsonFileTagsEvent.targetFileSize == 100
        assert self.jsonFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileTagsEvent.targetId == 42
        assert self.jsonFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.jsonFileTagsEvent.targetClassId == 10
        assert self.jsonFileTagsEvent.targetClassCode == 0x100
        assert self.jsonFileTagsEvent.eventType == "jsonFileTagsEvent"
        assert self.jsonFileTagsEvent.event == "json file tags event"
        assert self.jsonFileTagsEvent.classType == "JsonFileTagsEvent"
        assert self.jsonFileTagsEvent.className == "JsonFileTagsEvent"
        assert self.jsonFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = JsonFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "jsonFileTagsEvent"
        assert defaultFileTagsEvent.event == "json file tags event"
        assert defaultFileTagsEvent.classType == "JsonFileTagsEvent"
        assert defaultFileTagsEvent.className == "JsonFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(JsonFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            JsonFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTagsEvent.to_dict()
        createdEvent = JsonFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTagsEvent.to_json()
        createdEvent = JsonFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileTagsEvent)
        assert createdEvent.id == self.jsonFileTagsEvent.id
        assert createdEvent.tagAction == self.jsonFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.jsonFileTagsEvent.targetTag
        assert createdEvent.targetId == self.jsonFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTagsEvent.to_bytes()
        createdEvent = JsonFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileTagsEvent)
        assert createdEvent.id == self.jsonFileTagsEvent.id
        assert createdEvent.tagAction == self.jsonFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.jsonFileTagsEvent.targetTag
        assert createdEvent.targetId == self.jsonFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.jsonFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.jsonFileTagsEvent.tagAction = "removed"
        assert self.jsonFileTagsEvent.tagAction == "removed"

        self.jsonFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileTagsEvent.tagAction = "updated"
        self.jsonFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.jsonFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.jsonFileTagsEvent.targetTag = "maintenance_mode"
        assert self.jsonFileTagsEvent.targetTag == "maintenance_mode"

        self.jsonFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileTagsEvent.targetTag = "blocked"
        self.jsonFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.jsonFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.jsonFileTagsEvent, "_tagAction", new=123):
            assert self.jsonFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.jsonFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.jsonFileTagsEvent, "_targetTag", new=123):
            assert self.jsonFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.jsonFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileTagsEvent.update(updateData) == True
        assert self.jsonFileTagsEvent.id == 99
        assert self.jsonFileTagsEvent.tagAction == "removed"
        assert self.jsonFileTagsEvent.targetTag == "obsolete_tag"
        assert self.jsonFileTagsEvent.targetId == 88

        assert self.jsonFileTagsEvent.update(False) == False
        assert self.jsonFileTagsEvent.update({"unknownOnly": 123}) == False

        self.jsonFileTagsEvent._readOnly = True
        assert self.jsonFileTagsEvent.update(updateData) == False
        self.jsonFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileTagsEvent, 'check_conformity', return_value=False):
            assert self.jsonFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.jsonFileTagsEvent.from_dict(data) == True
        assert self.jsonFileTagsEvent.tagAction == "updated"
        assert self.jsonFileTagsEvent.targetTag == "new_tag"

        assert self.jsonFileTagsEvent.from_dict(False) == False
        assert self.jsonFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileTagsEvent._readOnly = True
        assert self.jsonFileTagsEvent.from_dict(data) == False
        self.jsonFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileTagsEvent) == "class not conform"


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

        for setTarget in (self.jsonFileTagsEvent.set_target_from_file, self.jsonFileTagsEvent.set_target_from_instance):
            self.jsonFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagsEvent.targetId == 55
            assert self.jsonFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagsEvent.targetClassName == "CustomFile"
            assert self.jsonFileTagsEvent.targetClassId == 12
            assert self.jsonFileTagsEvent.targetClassCode == 0x120
            assert self.jsonFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTagsEvent.targetId == 55
            assert self.jsonFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileTagsEvent.lock()
        assert self.jsonFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTagsEvent.update({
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
        assert self.jsonFileTagsEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileTagsEvent.targetFileName == "updated.json"
        assert self.jsonFileTagsEvent.targetFileSize == 88
        assert self.jsonFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTagsEvent.targetId == 43
        assert self.jsonFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileTagsEvent, attrName, new=badValue):
                assert self.jsonFileTagsEvent.check_attributes_conformity() == False
                assert self.jsonFileTagsEvent.to_dict() == {}
                assert str(self.jsonFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileTagsEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsEvent_identity",
            event="json file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of json file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tags event_identity",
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
                JsonFileTagsEvent.__init_from_dict__(instance.to_dict()),
                JsonFileTagsEvent.__init_from_json__(instance.to_json()),
                JsonFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTagsEvent, FileEvent)
        assert isinstance(self.jsonFileTagsEvent, FileTagsEvent)
        assert isinstance(self.jsonFileTagsEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTagsEvent.set_target_from_file, self.jsonFileTagsEvent.set_target_from_instance):
            self.jsonFileTagsEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagsEvent.targetJsonIsValid == True
            assert self.jsonFileTagsEvent.targetJsonRootType == "object"
            assert self.jsonFileTagsEvent.targetJsonLength == 2

            checksum = self.jsonFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTagsEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTagsEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTagsEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTagsEvent, attrName, newValue)
            assert getattr(self.jsonFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTagsEvent, attrName, badValue)

            assert getattr(self.jsonFileTagsEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTagsEvent, attrName)
            assert getattr(self.jsonFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTagsEvent.check_attributes_conformity() == False
            assert self.jsonFileTagsEvent.to_dict() == {}
            assert str(self.jsonFileTagsEvent) == "class not conform"

            setattr(self.jsonFileTagsEvent, f"_{attrName}", goodValue)
            assert self.jsonFileTagsEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTagsEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTagsEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTagsEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTagsEvent.to_dict()
        checksum = self.jsonFileTagsEvent.checksum

        assert self.jsonFileTagsEvent.update("not_a_dict") == False
        assert self.jsonFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileTagsEvent.from_dict("not_a_dict") == False
        assert self.jsonFileTagsEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagsEvent.checksum == checksum

        with mock.patch.object(FileTagsEvent, "to_dict", return_value=False):
            assert self.jsonFileTagsEvent.to_dict() == {}
        with mock.patch.object(FileTagsEvent, "from_dict", return_value=False):
            assert self.jsonFileTagsEvent.from_dict(data) == False
        with mock.patch.object(FileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTagsEvent.check_attributes_conformity() == False

        self.jsonFileTagsEvent.lock()
        assert self.jsonFileTagsEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagsEvent.from_dict(data) == False

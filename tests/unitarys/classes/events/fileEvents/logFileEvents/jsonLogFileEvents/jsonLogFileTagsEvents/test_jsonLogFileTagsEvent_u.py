"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsEvent import *

class Test_jsonLogFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileTagsEvent

            attribute:
                jsonLogFileTagsEvent: class to test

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
        self.jsonLogFileTagsEvent = JsonLogFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileTagsEvent",
            event="json log file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileTagsEvent",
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
        assert isinstance(self.jsonLogFileTagsEvent, JsonLogFileTagsEvent)
        assert isinstance(self.jsonLogFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.jsonLogFileTagsEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTagsEvent, ClassEvent)
        assert isinstance(self.jsonLogFileTagsEvent, Event)
        assert isinstance(self.jsonLogFileTagsEvent, MainClass)
        assert isinstance(self.jsonLogFileTagsEvent, Exception)

        assert self.jsonLogFileTagsEvent.id == 1
        assert self.jsonLogFileTagsEvent.tagAction == "added"
        assert self.jsonLogFileTagsEvent.targetTag == "critical_sensor"
        assert self.jsonLogFileTagsEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileTagsEvent.targetFileName == "report.log"
        assert self.jsonLogFileTagsEvent.targetFileSize == 100
        assert self.jsonLogFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileTagsEvent.targetId == 42
        assert self.jsonLogFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.jsonLogFileTagsEvent.targetClassId == 10
        assert self.jsonLogFileTagsEvent.targetClassCode == 0x100
        assert self.jsonLogFileTagsEvent.eventType == "jsonLogFileTagsEvent"
        assert self.jsonLogFileTagsEvent.event == "json log file tags event"
        assert self.jsonLogFileTagsEvent.classType == "JsonLogFileTagsEvent"
        assert self.jsonLogFileTagsEvent.className == "JsonLogFileTagsEvent"
        assert self.jsonLogFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = JsonLogFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "jsonLogFileTagsEvent"
        assert defaultFileTagsEvent.event == "json log file tags event"
        assert defaultFileTagsEvent.classType == "JsonLogFileTagsEvent"
        assert defaultFileTagsEvent.className == "JsonLogFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(JsonLogFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileTagsEvent.to_dict()
        createdEvent = JsonLogFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonLogFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileTagsEvent.to_json()
        createdEvent = JsonLogFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileTagsEvent)
        assert createdEvent.id == self.jsonLogFileTagsEvent.id
        assert createdEvent.tagAction == self.jsonLogFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.jsonLogFileTagsEvent.targetTag
        assert createdEvent.targetId == self.jsonLogFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonLogFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileTagsEvent.to_bytes()
        createdEvent = JsonLogFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileTagsEvent)
        assert createdEvent.id == self.jsonLogFileTagsEvent.id
        assert createdEvent.tagAction == self.jsonLogFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.jsonLogFileTagsEvent.targetTag
        assert createdEvent.targetId == self.jsonLogFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonLogFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.jsonLogFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.jsonLogFileTagsEvent.tagAction = "removed"
        assert self.jsonLogFileTagsEvent.tagAction == "removed"

        self.jsonLogFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileTagsEvent.tagAction = "updated"
        self.jsonLogFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.jsonLogFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.jsonLogFileTagsEvent.targetTag = "maintenance_mode"
        assert self.jsonLogFileTagsEvent.targetTag == "maintenance_mode"

        self.jsonLogFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileTagsEvent.targetTag = "blocked"
        self.jsonLogFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.jsonLogFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.jsonLogFileTagsEvent, "_tagAction", new=123):
            assert self.jsonLogFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.jsonLogFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.jsonLogFileTagsEvent, "_targetTag", new=123):
            assert self.jsonLogFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileTagsEvent.update(updateData) == True
        assert self.jsonLogFileTagsEvent.id == 99
        assert self.jsonLogFileTagsEvent.tagAction == "removed"
        assert self.jsonLogFileTagsEvent.targetTag == "obsolete_tag"
        assert self.jsonLogFileTagsEvent.targetId == 88

        assert self.jsonLogFileTagsEvent.update(False) == False
        assert self.jsonLogFileTagsEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileTagsEvent._readOnly = True
        assert self.jsonLogFileTagsEvent.update(updateData) == False
        self.jsonLogFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileTagsEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.jsonLogFileTagsEvent.from_dict(data) == True
        assert self.jsonLogFileTagsEvent.tagAction == "updated"
        assert self.jsonLogFileTagsEvent.targetTag == "new_tag"

        assert self.jsonLogFileTagsEvent.from_dict(False) == False
        assert self.jsonLogFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileTagsEvent._readOnly = True
        assert self.jsonLogFileTagsEvent.from_dict(data) == False
        self.jsonLogFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileTagsEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonLogFileTagsEvent.set_target_from_file, self.jsonLogFileTagsEvent.set_target_from_instance):
            self.jsonLogFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagsEvent.targetId == 55
            assert self.jsonLogFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagsEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileTagsEvent.targetClassId == 12
            assert self.jsonLogFileTagsEvent.targetClassCode == 0x120
            assert self.jsonLogFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileTagsEvent.targetId == 55
            assert self.jsonLogFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileTagsEvent.lock()
        assert self.jsonLogFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileTagsEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonLogFileTagsEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileTagsEvent.targetFileName == "updated.log"
        assert self.jsonLogFileTagsEvent.targetFileSize == 88
        assert self.jsonLogFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileTagsEvent.targetId == 43
        assert self.jsonLogFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileTagsEvent, attrName, new=badValue):
                assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False
                assert self.jsonLogFileTagsEvent.to_dict() == {}
                assert str(self.jsonLogFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileTagsEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="json log file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of json log file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file tags event_identity",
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
                JsonLogFileTagsEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileTagsEvent.__init_from_json__(instance.to_json()),
                JsonLogFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileTagsEvent, FileEvent)
        assert isinstance(self.jsonLogFileTagsEvent, FileTagsEvent)
        assert isinstance(self.jsonLogFileTagsEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileTagsEvent, JsonFileTagsEvent)
        assert isinstance(self.jsonLogFileTagsEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileTagsEvent, LogFileTagsEvent)
        assert isinstance(self.jsonLogFileTagsEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTagsEvent.set_target_from_file, self.jsonLogFileTagsEvent.set_target_from_instance):
            self.jsonLogFileTagsEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagsEvent.targetJsonIsValid == True
            assert self.jsonLogFileTagsEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileTagsEvent.targetJsonLength == 2

            checksum = self.jsonLogFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTagsEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileTagsEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileTagsEvent, attrName, newValue)
            assert getattr(self.jsonLogFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTagsEvent, attrName, badValue)

            assert getattr(self.jsonLogFileTagsEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTagsEvent, attrName)
            assert getattr(self.jsonLogFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False
            assert self.jsonLogFileTagsEvent.to_dict() == {}
            assert str(self.jsonLogFileTagsEvent) == "class not conform"

            setattr(self.jsonLogFileTagsEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileTagsEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileTagsEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTagsEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTagsEvent.set_target_from_file, self.jsonLogFileTagsEvent.set_target_from_instance):
            self.jsonLogFileTagsEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagsEvent.targetLogIsValid == True
            assert self.jsonLogFileTagsEvent.targetLogEntryCount == 2
            assert self.jsonLogFileTagsEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileTagsEvent.targetLogIsValid == False
            assert self.jsonLogFileTagsEvent.targetLogEntryCount == 2
            assert self.jsonLogFileTagsEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTagsEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileTagsEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTagsEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileTagsEvent, attrName, newValue)
            assert getattr(self.jsonLogFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTagsEvent, attrName, badValue)

            assert getattr(self.jsonLogFileTagsEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTagsEvent, attrName)
            assert getattr(self.jsonLogFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False
            assert self.jsonLogFileTagsEvent.to_dict() == {}
            assert str(self.jsonLogFileTagsEvent) == "class not conform"

            setattr(self.jsonLogFileTagsEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileTagsEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileTagsEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTagsEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileTagsEvent.to_dict()
        checksum = self.jsonLogFileTagsEvent.checksum

        assert self.jsonLogFileTagsEvent.update("not_a_dict") == False
        assert self.jsonLogFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileTagsEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileTagsEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTagsEvent.checksum == checksum

        with mock.patch.object(JsonFileTagsEvent, "to_dict", return_value=False):
            assert self.jsonLogFileTagsEvent.to_dict() == {}
        with mock.patch.object(JsonFileTagsEvent, "from_dict", return_value=False):
            assert self.jsonLogFileTagsEvent.from_dict(data) == False
        with mock.patch.object(JsonFileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileTagsEvent.check_attributes_conformity() == False

        self.jsonLogFileTagsEvent.lock()
        assert self.jsonLogFileTagsEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTagsEvent.from_dict(data) == False
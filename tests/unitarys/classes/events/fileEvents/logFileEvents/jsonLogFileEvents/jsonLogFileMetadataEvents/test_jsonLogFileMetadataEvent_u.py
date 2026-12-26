"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileMetadataEvent import *

class Test_jsonLogFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileMetadataEvent

            attribute:
                jsonLogFileMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.jsonLogFileMetadataEvent = JsonLogFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="jsonLogFileMetadataEvent",
            event="json log file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileMetadataEvent, JsonLogFileMetadataEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, ClassEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, Event)
        assert isinstance(self.jsonLogFileMetadataEvent, MainClass)
        assert isinstance(self.jsonLogFileMetadataEvent, Exception)

        assert self.jsonLogFileMetadataEvent.id == 1
        assert self.jsonLogFileMetadataEvent.metadataField == "extraData"
        assert self.jsonLogFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.jsonLogFileMetadataEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileMetadataEvent.targetFileName == "report.log"
        assert self.jsonLogFileMetadataEvent.targetFileSize == 100
        assert self.jsonLogFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileMetadataEvent.targetId == 42
        assert self.jsonLogFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileMetadataEvent.eventType == "jsonLogFileMetadataEvent"
        assert self.jsonLogFileMetadataEvent.classType == "JsonLogFileMetadataEvent"
        assert self.jsonLogFileMetadataEvent.className == "JsonLogFileMetadataEvent"
        assert self.jsonLogFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonLogFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonLogFileMetadataEvent"
        assert defaultEvent.event == "json log file metadata event"
        assert defaultEvent.classType == "JsonLogFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonLogFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileMetadataEvent.to_dict()
        createdEvent = JsonLogFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileMetadataEvent.to_json()
        createdEvent = JsonLogFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileMetadataEvent)
        assert createdEvent.metadataField == self.jsonLogFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.jsonLogFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileMetadataEvent.to_bytes()
        createdEvent = JsonLogFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileMetadataEvent)
        assert createdEvent.metadataField == self.jsonLogFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.jsonLogFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.jsonLogFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.jsonLogFileMetadataEvent.metadataField = "description"
        assert self.jsonLogFileMetadataEvent.metadataField == "description"

        self.jsonLogFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileMetadataEvent.metadataField = "blocked"
        self.jsonLogFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.jsonLogFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.jsonLogFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.jsonLogFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.jsonLogFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileMetadataEvent.modifiedKeys = ["blocked"]
        self.jsonLogFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.jsonLogFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.jsonLogFileMetadataEvent, "_metadataField", new=123):
            assert self.jsonLogFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.jsonLogFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.jsonLogFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.jsonLogFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileMetadataEvent.update(updateData) == True
        assert self.jsonLogFileMetadataEvent.id == 99
        assert self.jsonLogFileMetadataEvent.metadataField == "sourceName"
        assert self.jsonLogFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.jsonLogFileMetadataEvent.targetId == 88

        assert self.jsonLogFileMetadataEvent.update(False) == False
        assert self.jsonLogFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileMetadataEvent._readOnly = True
        assert self.jsonLogFileMetadataEvent.update(updateData) == False
        self.jsonLogFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.jsonLogFileMetadataEvent.from_dict(data) == True
        assert self.jsonLogFileMetadataEvent.metadataField == "description"
        assert self.jsonLogFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.jsonLogFileMetadataEvent.from_dict(False) == False
        assert self.jsonLogFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileMetadataEvent._readOnly = True
        assert self.jsonLogFileMetadataEvent.from_dict(data) == False
        self.jsonLogFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileMetadataEvent) == "class not conform"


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

        for setTarget in (self.jsonLogFileMetadataEvent.set_target_from_file, self.jsonLogFileMetadataEvent.set_target_from_instance):
            self.jsonLogFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileMetadataEvent.targetId == 55
            assert self.jsonLogFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileMetadataEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileMetadataEvent.targetClassId == 12
            assert self.jsonLogFileMetadataEvent.targetClassCode == 0x120
            assert self.jsonLogFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileMetadataEvent.targetId == 55
            assert self.jsonLogFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileMetadataEvent.lock()
        assert self.jsonLogFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileMetadataEvent.update({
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
        assert self.jsonLogFileMetadataEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileMetadataEvent.targetFileName == "updated.log"
        assert self.jsonLogFileMetadataEvent.targetFileSize == 88
        assert self.jsonLogFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileMetadataEvent.targetId == 43
        assert self.jsonLogFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileMetadataEvent, attrName, new=badValue):
                assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False
                assert self.jsonLogFileMetadataEvent.to_dict() == {}
                assert str(self.jsonLogFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileMetadataEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="json log file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of json log file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file metadata event_identity",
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
                JsonLogFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileMetadataEvent.__init_from_json__(instance.to_json()),
                JsonLogFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = JsonLogFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileMetadataEvent, FileEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, JsonFileMetadataEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, LogFileMetadataEvent)
        assert isinstance(self.jsonLogFileMetadataEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileMetadataEvent.set_target_from_file, self.jsonLogFileMetadataEvent.set_target_from_instance):
            self.jsonLogFileMetadataEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileMetadataEvent.targetJsonIsValid == True
            assert self.jsonLogFileMetadataEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileMetadataEvent.targetJsonLength == 2

            checksum = self.jsonLogFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileMetadataEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileMetadataEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileMetadataEvent, attrName, newValue)
            assert getattr(self.jsonLogFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileMetadataEvent, attrName, badValue)

            assert getattr(self.jsonLogFileMetadataEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileMetadataEvent, attrName)
            assert getattr(self.jsonLogFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False
            assert self.jsonLogFileMetadataEvent.to_dict() == {}
            assert str(self.jsonLogFileMetadataEvent) == "class not conform"

            setattr(self.jsonLogFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileMetadataEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileMetadataEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileMetadataEvent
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

        for setTarget in (self.jsonLogFileMetadataEvent.set_target_from_file, self.jsonLogFileMetadataEvent.set_target_from_instance):
            self.jsonLogFileMetadataEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileMetadataEvent.targetLogIsValid == True
            assert self.jsonLogFileMetadataEvent.targetLogEntryCount == 2
            assert self.jsonLogFileMetadataEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileMetadataEvent.targetLogIsValid == False
            assert self.jsonLogFileMetadataEvent.targetLogEntryCount == 2
            assert self.jsonLogFileMetadataEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileMetadataEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileMetadataEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileMetadataEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileMetadataEvent, attrName, newValue)
            assert getattr(self.jsonLogFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileMetadataEvent, attrName, badValue)

            assert getattr(self.jsonLogFileMetadataEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileMetadataEvent, attrName)
            assert getattr(self.jsonLogFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False
            assert self.jsonLogFileMetadataEvent.to_dict() == {}
            assert str(self.jsonLogFileMetadataEvent) == "class not conform"

            setattr(self.jsonLogFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileMetadataEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileMetadataEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileMetadataEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileMetadataEvent.to_dict()
        checksum = self.jsonLogFileMetadataEvent.checksum

        assert self.jsonLogFileMetadataEvent.update("not_a_dict") == False
        assert self.jsonLogFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileMetadataEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileMetadataEvent.checksum == checksum

        with mock.patch.object(JsonFileMetadataEvent, "to_dict", return_value=False):
            assert self.jsonLogFileMetadataEvent.to_dict() == {}
        with mock.patch.object(JsonFileMetadataEvent, "from_dict", return_value=False):
            assert self.jsonLogFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(JsonFileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileMetadataEvent.check_attributes_conformity() == False

        self.jsonLogFileMetadataEvent.lock()
        assert self.jsonLogFileMetadataEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileMetadataEvent.from_dict(data) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileSourceNameUpdated import *

class Test_jsonLogFileSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the JsonLogFileSourceNameUpdated

            attribute:
                jsonLogFileSourceNameUpdated: class to test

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
        self.jsonLogFileSourceNameUpdated = JsonLogFileSourceNameUpdated(
            id=1,
            metadataField="sourceName",
            modifiedKeys=[],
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
            event="json log file source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonLogFileSourceNameUpdated)
        assert isinstance(self.jsonLogFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, ClassEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, Event)
        assert isinstance(self.jsonLogFileSourceNameUpdated, MainClass)
        assert isinstance(self.jsonLogFileSourceNameUpdated, Exception)

        assert self.jsonLogFileSourceNameUpdated.id == 1
        assert self.jsonLogFileSourceNameUpdated.metadataField == "sourceName"
        assert self.jsonLogFileSourceNameUpdated.modifiedKeys == []
        assert self.jsonLogFileSourceNameUpdated.targetFilePath == "data/report.log"
        assert self.jsonLogFileSourceNameUpdated.targetFileName == "report.log"
        assert self.jsonLogFileSourceNameUpdated.targetFileSize == 100
        assert self.jsonLogFileSourceNameUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileSourceNameUpdated.targetId == 42
        assert self.jsonLogFileSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileSourceNameUpdated.eventType == "jsonLogFileMetadataEvent"
        assert self.jsonLogFileSourceNameUpdated.event == "json log file source name updated"
        assert self.jsonLogFileSourceNameUpdated.classType == "JsonLogFileSourceNameUpdated"
        assert self.jsonLogFileSourceNameUpdated.className == "JsonLogFileSourceNameUpdated"
        assert self.jsonLogFileSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileMetadataEvent"
        assert defaultEvt.event == "json log file source name updated"
        assert defaultEvt.classType == "JsonLogFileSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileSourceNameUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileSourceNameUpdated.to_dict()
        createdEvent = JsonLogFileSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileSourceNameUpdated.to_json()
        createdEvent = JsonLogFileSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileSourceNameUpdated.to_bytes()
        createdEvent = JsonLogFileSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileSourceNameUpdated.set_target_from_file, self.jsonLogFileSourceNameUpdated.set_target_from_instance):
            self.jsonLogFileSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSourceNameUpdated.targetId == 55
            assert self.jsonLogFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSourceNameUpdated.targetClassName == "CustomFile"
            assert self.jsonLogFileSourceNameUpdated.targetClassId == 12
            assert self.jsonLogFileSourceNameUpdated.targetClassCode == 0x120
            assert self.jsonLogFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSourceNameUpdated.targetFileName == sourceFile.fileName
            assert self.jsonLogFileSourceNameUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileSourceNameUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileSourceNameUpdated.targetId == 55
            assert self.jsonLogFileSourceNameUpdated.targetFileSize == sourceFile.fileSize

        self.jsonLogFileSourceNameUpdated.lock()
        assert self.jsonLogFileSourceNameUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileSourceNameUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileSourceNameUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileSourceNameUpdated.update({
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
        assert self.jsonLogFileSourceNameUpdated.targetFilePath == "data/updated.log"
        assert self.jsonLogFileSourceNameUpdated.targetFileName == "updated.log"
        assert self.jsonLogFileSourceNameUpdated.targetFileSize == 88
        assert self.jsonLogFileSourceNameUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileSourceNameUpdated.targetId == 43
        assert self.jsonLogFileSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            event="json log file source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSourceNameUpdated_identity",
            description="instance of json log file source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file source name updated event_identity",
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
                JsonLogFileSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                JsonLogFileSourceNameUpdated.__init_from_json__(instance.to_json()),
                JsonLogFileSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileSourceNameUpdated, FileEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, FileSourceNameUpdated)
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonFileEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonFileMetadataEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonFileSourceNameUpdated)
        assert isinstance(self.jsonLogFileSourceNameUpdated, LogFileEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, LogFileMetadataEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, LogFileSourceNameUpdated)
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSourceNameUpdated, JsonLogFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileSourceNameUpdated.set_target_from_file, self.jsonLogFileSourceNameUpdated.set_target_from_instance):
            self.jsonLogFileSourceNameUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSourceNameUpdated.targetJsonIsValid == True
            assert self.jsonLogFileSourceNameUpdated.targetJsonRootType == "lines"
            assert self.jsonLogFileSourceNameUpdated.targetJsonLength == 2

            checksum = self.jsonLogFileSourceNameUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSourceNameUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileSourceNameUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileSourceNameUpdated, attrName, newValue)
            assert getattr(self.jsonLogFileSourceNameUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSourceNameUpdated, attrName, badValue)

            assert getattr(self.jsonLogFileSourceNameUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSourceNameUpdated, attrName)
            assert getattr(self.jsonLogFileSourceNameUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSourceNameUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSourceNameUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSourceNameUpdated.check_attributes_conformity() == False
            assert self.jsonLogFileSourceNameUpdated.to_dict() == {}
            assert str(self.jsonLogFileSourceNameUpdated) == "class not conform"

            setattr(self.jsonLogFileSourceNameUpdated, f"_{attrName}", goodValue)
            assert self.jsonLogFileSourceNameUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileSourceNameUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileSourceNameUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSourceNameUpdated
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

        for setTarget in (self.jsonLogFileSourceNameUpdated.set_target_from_file, self.jsonLogFileSourceNameUpdated.set_target_from_instance):
            self.jsonLogFileSourceNameUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSourceNameUpdated.targetLogIsValid == True
            assert self.jsonLogFileSourceNameUpdated.targetLogEntryCount == 2
            assert self.jsonLogFileSourceNameUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileSourceNameUpdated.targetLogIsValid == False
            assert self.jsonLogFileSourceNameUpdated.targetLogEntryCount == 2
            assert self.jsonLogFileSourceNameUpdated.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileSourceNameUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSourceNameUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileSourceNameUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSourceNameUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileSourceNameUpdated, attrName, newValue)
            assert getattr(self.jsonLogFileSourceNameUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSourceNameUpdated, attrName, badValue)

            assert getattr(self.jsonLogFileSourceNameUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSourceNameUpdated, attrName)
            assert getattr(self.jsonLogFileSourceNameUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSourceNameUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSourceNameUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSourceNameUpdated.check_attributes_conformity() == False
            assert self.jsonLogFileSourceNameUpdated.to_dict() == {}
            assert str(self.jsonLogFileSourceNameUpdated) == "class not conform"

            setattr(self.jsonLogFileSourceNameUpdated, f"_{attrName}", goodValue)
            assert self.jsonLogFileSourceNameUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileSourceNameUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileSourceNameUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSourceNameUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileSourceNameUpdated.to_dict()
        checksum = self.jsonLogFileSourceNameUpdated.checksum

        assert self.jsonLogFileSourceNameUpdated.update("not_a_dict") == False
        assert self.jsonLogFileSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.jsonLogFileSourceNameUpdated.from_dict("not_a_dict") == False
        assert self.jsonLogFileSourceNameUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSourceNameUpdated.checksum == checksum

        with mock.patch.object(JsonFileSourceNameUpdated, "to_dict", return_value=False):
            assert self.jsonLogFileSourceNameUpdated.to_dict() == {}
        with mock.patch.object(JsonFileSourceNameUpdated, "from_dict", return_value=False):
            assert self.jsonLogFileSourceNameUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileSourceNameUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileSourceNameUpdated.check_attributes_conformity() == False

        self.jsonLogFileSourceNameUpdated.lock()
        assert self.jsonLogFileSourceNameUpdated.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSourceNameUpdated.from_dict(data) == False
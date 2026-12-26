"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileSaved import *

class Test_jsonLogFileSaved_u(unittest.TestCase):
    """
        testing class of the JsonLogFileSaved

            attribute:
                jsonLogFileSaved: class to test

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
        self.jsonLogFileSaved = JsonLogFileSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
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
            eventType="jsonLogFileStorageEvent",
            event="json log file saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileSaved, JsonLogFileSaved)
        assert isinstance(self.jsonLogFileSaved, FileStorageEvent)
        assert isinstance(self.jsonLogFileSaved, ClassStorageEvent)
        assert isinstance(self.jsonLogFileSaved, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSaved, ClassEvent)
        assert isinstance(self.jsonLogFileSaved, Event)
        assert isinstance(self.jsonLogFileSaved, MainClass)
        assert isinstance(self.jsonLogFileSaved, Exception)

        assert self.jsonLogFileSaved.id == 1
        assert self.jsonLogFileSaved.storageName == "sqlite_store"
        assert self.jsonLogFileSaved.storageAction == "save"
        assert self.jsonLogFileSaved.targetFilePath == "data/report.log"
        assert self.jsonLogFileSaved.targetFileName == "report.log"
        assert self.jsonLogFileSaved.targetFileSize == 100
        assert self.jsonLogFileSaved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileSaved.targetId == 42
        assert self.jsonLogFileSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileSaved.eventType == "jsonLogFileStorageEvent"
        assert self.jsonLogFileSaved.event == "json log file saved"
        assert self.jsonLogFileSaved.classType == "JsonLogFileSaved"
        assert self.jsonLogFileSaved.className == "JsonLogFileSaved"
        assert self.jsonLogFileSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileStorageEvent"
        assert defaultEvt.event == "json log file saved"
        assert defaultEvt.classType == "JsonLogFileSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileSaved):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileSaved(storageName=123)
        with self.assertRaises(TypeError):
            JsonLogFileSaved(storageAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileSaved.to_dict()
        createdEvent = JsonLogFileSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileSaved.to_json()
        createdEvent = JsonLogFileSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileSaved.to_bytes()
        createdEvent = JsonLogFileSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileSaved.set_target_from_file, self.jsonLogFileSaved.set_target_from_instance):
            self.jsonLogFileSaved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSaved.targetId == 55
            assert self.jsonLogFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSaved.targetClassName == "CustomFile"
            assert self.jsonLogFileSaved.targetClassId == 12
            assert self.jsonLogFileSaved.targetClassCode == 0x120
            assert self.jsonLogFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSaved.targetFileName == sourceFile.fileName
            assert self.jsonLogFileSaved.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileSaved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileSaved.targetId == 55
            assert self.jsonLogFileSaved.targetFileSize == sourceFile.fileSize

        self.jsonLogFileSaved.lock()
        assert self.jsonLogFileSaved.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileSaved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileSaved.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileSaved.update({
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
        assert self.jsonLogFileSaved.targetFilePath == "data/updated.log"
        assert self.jsonLogFileSaved.targetFileName == "updated.log"
        assert self.jsonLogFileSaved.targetFileSize == 88
        assert self.jsonLogFileSaved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileSaved.targetId == 43
        assert self.jsonLogFileSaved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileSaved(
            storageName="_identity",
            storageAction="save_identity",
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
            eventType="fileStorageEvent_identity",
            event="json log file saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSaved_identity",
            description="instance of json log file saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file saved event_identity",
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
                JsonLogFileSaved.__init_from_dict__(instance.to_dict()),
                JsonLogFileSaved.__init_from_json__(instance.to_json()),
                JsonLogFileSaved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileSaved, FileEvent)
        assert isinstance(self.jsonLogFileSaved, FileStorageEvent)
        assert isinstance(self.jsonLogFileSaved, FileSaved)
        assert isinstance(self.jsonLogFileSaved, JsonFileEvent)
        assert isinstance(self.jsonLogFileSaved, JsonFileStorageEvent)
        assert isinstance(self.jsonLogFileSaved, JsonFileSaved)
        assert isinstance(self.jsonLogFileSaved, LogFileEvent)
        assert isinstance(self.jsonLogFileSaved, LogFileStorageEvent)
        assert isinstance(self.jsonLogFileSaved, LogFileSaved)
        assert isinstance(self.jsonLogFileSaved, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileSaved, JsonLogFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileSaved.set_target_from_file, self.jsonLogFileSaved.set_target_from_instance):
            self.jsonLogFileSaved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSaved.targetJsonIsValid == True
            assert self.jsonLogFileSaved.targetJsonRootType == "lines"
            assert self.jsonLogFileSaved.targetJsonLength == 2

            checksum = self.jsonLogFileSaved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSaved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileSaved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileSaved, attrName, newValue)
            assert getattr(self.jsonLogFileSaved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSaved, attrName, badValue)

            assert getattr(self.jsonLogFileSaved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSaved, attrName)
            assert getattr(self.jsonLogFileSaved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSaved, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSaved, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSaved.check_attributes_conformity() == False
            assert self.jsonLogFileSaved.to_dict() == {}
            assert str(self.jsonLogFileSaved) == "class not conform"

            setattr(self.jsonLogFileSaved, f"_{attrName}", goodValue)
            assert self.jsonLogFileSaved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileSaved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileSaved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSaved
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

        for setTarget in (self.jsonLogFileSaved.set_target_from_file, self.jsonLogFileSaved.set_target_from_instance):
            self.jsonLogFileSaved.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileSaved.targetLogIsValid == True
            assert self.jsonLogFileSaved.targetLogEntryCount == 2
            assert self.jsonLogFileSaved.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileSaved.targetLogIsValid == False
            assert self.jsonLogFileSaved.targetLogEntryCount == 2
            assert self.jsonLogFileSaved.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileSaved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileSaved.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileSaved()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileSaved(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileSaved, attrName, newValue)
            assert getattr(self.jsonLogFileSaved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileSaved, attrName, badValue)

            assert getattr(self.jsonLogFileSaved, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileSaved, attrName)
            assert getattr(self.jsonLogFileSaved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileSaved, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileSaved, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileSaved.check_attributes_conformity() == False
            assert self.jsonLogFileSaved.to_dict() == {}
            assert str(self.jsonLogFileSaved) == "class not conform"

            setattr(self.jsonLogFileSaved, f"_{attrName}", goodValue)
            assert self.jsonLogFileSaved.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileSaved.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileSaved.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileSaved
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileSaved.to_dict()
        checksum = self.jsonLogFileSaved.checksum

        assert self.jsonLogFileSaved.update("not_a_dict") == False
        assert self.jsonLogFileSaved.update({"unknownKey": 1}) == False
        assert self.jsonLogFileSaved.from_dict("not_a_dict") == False
        assert self.jsonLogFileSaved.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSaved.checksum == checksum

        with mock.patch.object(JsonFileSaved, "to_dict", return_value=False):
            assert self.jsonLogFileSaved.to_dict() == {}
        with mock.patch.object(JsonFileSaved, "from_dict", return_value=False):
            assert self.jsonLogFileSaved.from_dict(data) == False
        with mock.patch.object(JsonFileSaved, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileSaved.check_attributes_conformity() == False

        self.jsonLogFileSaved.lock()
        assert self.jsonLogFileSaved.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileSaved.from_dict(data) == False
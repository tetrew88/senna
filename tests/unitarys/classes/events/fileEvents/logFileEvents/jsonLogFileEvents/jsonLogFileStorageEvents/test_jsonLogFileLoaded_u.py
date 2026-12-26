"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileLoaded import *

class Test_jsonLogFileLoaded_u(unittest.TestCase):
    """
        testing class of the JsonLogFileLoaded

            attribute:
                jsonLogFileLoaded: class to test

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
        self.jsonLogFileLoaded = JsonLogFileLoaded(
            id=1,
            storageName="sqlite_store",
            storageAction="load",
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
            event="json log file loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileLoaded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileLoaded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLoadedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileLoaded, JsonLogFileLoaded)
        assert isinstance(self.jsonLogFileLoaded, FileStorageEvent)
        assert isinstance(self.jsonLogFileLoaded, ClassStorageEvent)
        assert isinstance(self.jsonLogFileLoaded, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileLoaded, ClassEvent)
        assert isinstance(self.jsonLogFileLoaded, Event)
        assert isinstance(self.jsonLogFileLoaded, MainClass)
        assert isinstance(self.jsonLogFileLoaded, Exception)

        assert self.jsonLogFileLoaded.id == 1
        assert self.jsonLogFileLoaded.storageName == "sqlite_store"
        assert self.jsonLogFileLoaded.storageAction == "load"
        assert self.jsonLogFileLoaded.targetFilePath == "data/report.log"
        assert self.jsonLogFileLoaded.targetFileName == "report.log"
        assert self.jsonLogFileLoaded.targetFileSize == 100
        assert self.jsonLogFileLoaded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileLoaded.targetId == 42
        assert self.jsonLogFileLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileLoaded.eventType == "jsonLogFileStorageEvent"
        assert self.jsonLogFileLoaded.event == "json log file loaded"
        assert self.jsonLogFileLoaded.classType == "JsonLogFileLoaded"
        assert self.jsonLogFileLoaded.className == "JsonLogFileLoaded"
        assert self.jsonLogFileLoaded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileLoaded(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "load"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileStorageEvent"
        assert defaultEvt.event == "json log file loaded"
        assert defaultEvt.classType == "JsonLogFileLoaded"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileLoaded):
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
            JsonLogFileLoaded(storageName=123)
        with self.assertRaises(TypeError):
            JsonLogFileLoaded(storageAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileLoaded.to_dict()
        createdEvent = JsonLogFileLoaded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileLoaded.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileLoaded.to_json()
        createdEvent = JsonLogFileLoaded.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileLoaded.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileLoaded.to_bytes()
        createdEvent = JsonLogFileLoaded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileLoaded.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileLoaded.set_target_from_file, self.jsonLogFileLoaded.set_target_from_instance):
            self.jsonLogFileLoaded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileLoaded.targetId == 55
            assert self.jsonLogFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileLoaded.targetClassName == "CustomFile"
            assert self.jsonLogFileLoaded.targetClassId == 12
            assert self.jsonLogFileLoaded.targetClassCode == 0x120
            assert self.jsonLogFileLoaded.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileLoaded.targetFileName == sourceFile.fileName
            assert self.jsonLogFileLoaded.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileLoaded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileLoaded.targetId == 55
            assert self.jsonLogFileLoaded.targetFileSize == sourceFile.fileSize

        self.jsonLogFileLoaded.lock()
        assert self.jsonLogFileLoaded.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileLoaded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileLoaded.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileLoaded.update({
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
        assert self.jsonLogFileLoaded.targetFilePath == "data/updated.log"
        assert self.jsonLogFileLoaded.targetFileName == "updated.log"
        assert self.jsonLogFileLoaded.targetFileSize == 88
        assert self.jsonLogFileLoaded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileLoaded.targetId == 43
        assert self.jsonLogFileLoaded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileLoaded(
            storageName="_identity",
            storageAction="load_identity",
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
            event="json log file loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLoaded_identity",
            description="instance of json log file loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file loaded event_identity",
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
                JsonLogFileLoaded.__init_from_dict__(instance.to_dict()),
                JsonLogFileLoaded.__init_from_json__(instance.to_json()),
                JsonLogFileLoaded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileLoaded, FileEvent)
        assert isinstance(self.jsonLogFileLoaded, FileStorageEvent)
        assert isinstance(self.jsonLogFileLoaded, FileLoaded)
        assert isinstance(self.jsonLogFileLoaded, JsonFileEvent)
        assert isinstance(self.jsonLogFileLoaded, JsonFileStorageEvent)
        assert isinstance(self.jsonLogFileLoaded, JsonFileLoaded)
        assert isinstance(self.jsonLogFileLoaded, LogFileEvent)
        assert isinstance(self.jsonLogFileLoaded, LogFileStorageEvent)
        assert isinstance(self.jsonLogFileLoaded, LogFileLoaded)
        assert isinstance(self.jsonLogFileLoaded, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileLoaded, JsonLogFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileLoaded.set_target_from_file, self.jsonLogFileLoaded.set_target_from_instance):
            self.jsonLogFileLoaded.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileLoaded.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileLoaded.targetJsonIsValid == True
            assert self.jsonLogFileLoaded.targetJsonRootType == "lines"
            assert self.jsonLogFileLoaded.targetJsonLength == 2

            checksum = self.jsonLogFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileLoaded.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileLoaded()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileLoaded, attrName, newValue)
            assert getattr(self.jsonLogFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileLoaded, attrName, badValue)

            assert getattr(self.jsonLogFileLoaded, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileLoaded, attrName)
            assert getattr(self.jsonLogFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileLoaded.check_attributes_conformity() == False
            assert self.jsonLogFileLoaded.to_dict() == {}
            assert str(self.jsonLogFileLoaded) == "class not conform"

            setattr(self.jsonLogFileLoaded, f"_{attrName}", goodValue)
            assert self.jsonLogFileLoaded.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileLoaded.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileLoaded.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileLoaded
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

        for setTarget in (self.jsonLogFileLoaded.set_target_from_file, self.jsonLogFileLoaded.set_target_from_instance):
            self.jsonLogFileLoaded.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileLoaded.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileLoaded.targetLogIsValid == True
            assert self.jsonLogFileLoaded.targetLogEntryCount == 2
            assert self.jsonLogFileLoaded.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileLoaded.targetLogIsValid == False
            assert self.jsonLogFileLoaded.targetLogEntryCount == 2
            assert self.jsonLogFileLoaded.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileLoaded.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileLoaded()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileLoaded(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileLoaded, attrName, newValue)
            assert getattr(self.jsonLogFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileLoaded, attrName, badValue)

            assert getattr(self.jsonLogFileLoaded, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileLoaded, attrName)
            assert getattr(self.jsonLogFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileLoaded.check_attributes_conformity() == False
            assert self.jsonLogFileLoaded.to_dict() == {}
            assert str(self.jsonLogFileLoaded) == "class not conform"

            setattr(self.jsonLogFileLoaded, f"_{attrName}", goodValue)
            assert self.jsonLogFileLoaded.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileLoaded.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileLoaded.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileLoaded
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileLoaded.to_dict()
        checksum = self.jsonLogFileLoaded.checksum

        assert self.jsonLogFileLoaded.update("not_a_dict") == False
        assert self.jsonLogFileLoaded.update({"unknownKey": 1}) == False
        assert self.jsonLogFileLoaded.from_dict("not_a_dict") == False
        assert self.jsonLogFileLoaded.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileLoaded.checksum == checksum

        with mock.patch.object(JsonFileLoaded, "to_dict", return_value=False):
            assert self.jsonLogFileLoaded.to_dict() == {}
        with mock.patch.object(JsonFileLoaded, "from_dict", return_value=False):
            assert self.jsonLogFileLoaded.from_dict(data) == False
        with mock.patch.object(JsonFileLoaded, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileLoaded.check_attributes_conformity() == False

        self.jsonLogFileLoaded.lock()
        assert self.jsonLogFileLoaded.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileLoaded.from_dict(data) == False
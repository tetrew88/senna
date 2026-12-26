"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileRegistered import *

class Test_jsonLogFileRegistered_u(unittest.TestCase):
    """
        testing class of the JsonLogFileRegistered

            attribute:
                jsonLogFileRegistered: class to test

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
        self.jsonLogFileRegistered = JsonLogFileRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            event="json log file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileRegistered, JsonLogFileRegistered)
        assert isinstance(self.jsonLogFileRegistered, FileStorageEvent)
        assert isinstance(self.jsonLogFileRegistered, ClassStorageEvent)
        assert isinstance(self.jsonLogFileRegistered, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileRegistered, ClassEvent)
        assert isinstance(self.jsonLogFileRegistered, Event)
        assert isinstance(self.jsonLogFileRegistered, MainClass)
        assert isinstance(self.jsonLogFileRegistered, Exception)

        assert self.jsonLogFileRegistered.id == 1
        assert self.jsonLogFileRegistered.storageName == "memory_registry"
        assert self.jsonLogFileRegistered.storageAction == "register"
        assert self.jsonLogFileRegistered.targetFilePath == "data/report.log"
        assert self.jsonLogFileRegistered.targetFileName == "report.log"
        assert self.jsonLogFileRegistered.targetFileSize == 100
        assert self.jsonLogFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileRegistered.targetId == 42
        assert self.jsonLogFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileRegistered.eventType == "jsonLogFileStorageEvent"
        assert self.jsonLogFileRegistered.event == "json log file registered"
        assert self.jsonLogFileRegistered.classType == "JsonLogFileRegistered"
        assert self.jsonLogFileRegistered.className == "JsonLogFileRegistered"
        assert self.jsonLogFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileStorageEvent"
        assert defaultEvt.event == "json log file registered"
        assert defaultEvt.classType == "JsonLogFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileRegistered):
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
            JsonLogFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            JsonLogFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileRegistered.to_dict()
        createdEvent = JsonLogFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileRegistered.to_json()
        createdEvent = JsonLogFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileRegistered.to_bytes()
        createdEvent = JsonLogFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileRegistered.set_target_from_file, self.jsonLogFileRegistered.set_target_from_instance):
            self.jsonLogFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRegistered.targetId == 55
            assert self.jsonLogFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRegistered.targetClassName == "CustomFile"
            assert self.jsonLogFileRegistered.targetClassId == 12
            assert self.jsonLogFileRegistered.targetClassCode == 0x120
            assert self.jsonLogFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRegistered.targetFileName == sourceFile.fileName
            assert self.jsonLogFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileRegistered.targetId == 55
            assert self.jsonLogFileRegistered.targetFileSize == sourceFile.fileSize

        self.jsonLogFileRegistered.lock()
        assert self.jsonLogFileRegistered.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileRegistered.update({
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
        assert self.jsonLogFileRegistered.targetFilePath == "data/updated.log"
        assert self.jsonLogFileRegistered.targetFileName == "updated.log"
        assert self.jsonLogFileRegistered.targetFileSize == 88
        assert self.jsonLogFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileRegistered.targetId == 43
        assert self.jsonLogFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            event="json log file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of json log file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file registered event_identity",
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
                JsonLogFileRegistered.__init_from_dict__(instance.to_dict()),
                JsonLogFileRegistered.__init_from_json__(instance.to_json()),
                JsonLogFileRegistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileRegistered, FileEvent)
        assert isinstance(self.jsonLogFileRegistered, FileStorageEvent)
        assert isinstance(self.jsonLogFileRegistered, FileRegistered)
        assert isinstance(self.jsonLogFileRegistered, JsonFileEvent)
        assert isinstance(self.jsonLogFileRegistered, JsonFileStorageEvent)
        assert isinstance(self.jsonLogFileRegistered, JsonFileRegistered)
        assert isinstance(self.jsonLogFileRegistered, LogFileEvent)
        assert isinstance(self.jsonLogFileRegistered, LogFileStorageEvent)
        assert isinstance(self.jsonLogFileRegistered, LogFileRegistered)
        assert isinstance(self.jsonLogFileRegistered, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileRegistered, JsonLogFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileRegistered.set_target_from_file, self.jsonLogFileRegistered.set_target_from_instance):
            self.jsonLogFileRegistered.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRegistered.targetJsonIsValid == True
            assert self.jsonLogFileRegistered.targetJsonRootType == "lines"
            assert self.jsonLogFileRegistered.targetJsonLength == 2

            checksum = self.jsonLogFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileRegistered.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileRegistered()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileRegistered, attrName, newValue)
            assert getattr(self.jsonLogFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileRegistered, attrName, badValue)

            assert getattr(self.jsonLogFileRegistered, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileRegistered, attrName)
            assert getattr(self.jsonLogFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileRegistered.check_attributes_conformity() == False
            assert self.jsonLogFileRegistered.to_dict() == {}
            assert str(self.jsonLogFileRegistered) == "class not conform"

            setattr(self.jsonLogFileRegistered, f"_{attrName}", goodValue)
            assert self.jsonLogFileRegistered.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileRegistered.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileRegistered.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileRegistered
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

        for setTarget in (self.jsonLogFileRegistered.set_target_from_file, self.jsonLogFileRegistered.set_target_from_instance):
            self.jsonLogFileRegistered.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileRegistered.targetLogIsValid == True
            assert self.jsonLogFileRegistered.targetLogEntryCount == 2
            assert self.jsonLogFileRegistered.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileRegistered.targetLogIsValid == False
            assert self.jsonLogFileRegistered.targetLogEntryCount == 2
            assert self.jsonLogFileRegistered.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileRegistered.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileRegistered()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileRegistered(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileRegistered, attrName, newValue)
            assert getattr(self.jsonLogFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileRegistered, attrName, badValue)

            assert getattr(self.jsonLogFileRegistered, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileRegistered, attrName)
            assert getattr(self.jsonLogFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileRegistered.check_attributes_conformity() == False
            assert self.jsonLogFileRegistered.to_dict() == {}
            assert str(self.jsonLogFileRegistered) == "class not conform"

            setattr(self.jsonLogFileRegistered, f"_{attrName}", goodValue)
            assert self.jsonLogFileRegistered.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileRegistered.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileRegistered.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileRegistered
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileRegistered.to_dict()
        checksum = self.jsonLogFileRegistered.checksum

        assert self.jsonLogFileRegistered.update("not_a_dict") == False
        assert self.jsonLogFileRegistered.update({"unknownKey": 1}) == False
        assert self.jsonLogFileRegistered.from_dict("not_a_dict") == False
        assert self.jsonLogFileRegistered.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileRegistered.checksum == checksum

        with mock.patch.object(JsonFileRegistered, "to_dict", return_value=False):
            assert self.jsonLogFileRegistered.to_dict() == {}
        with mock.patch.object(JsonFileRegistered, "from_dict", return_value=False):
            assert self.jsonLogFileRegistered.from_dict(data) == False
        with mock.patch.object(JsonFileRegistered, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileRegistered.check_attributes_conformity() == False

        self.jsonLogFileRegistered.lock()
        assert self.jsonLogFileRegistered.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileRegistered.from_dict(data) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStorageEvents.jsonLogFileStorageEvent import *

class Test_jsonLogFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileStorageEvent

            attribute:
                jsonLogFileStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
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
        self.jsonLogFileStorageEvent = JsonLogFileStorageEvent(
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
            event="json log file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileStorageEvent, JsonLogFileStorageEvent)
        assert isinstance(self.jsonLogFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.jsonLogFileStorageEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileStorageEvent, ClassEvent)
        assert isinstance(self.jsonLogFileStorageEvent, Event)
        assert isinstance(self.jsonLogFileStorageEvent, MainClass)
        assert isinstance(self.jsonLogFileStorageEvent, Exception)

        assert self.jsonLogFileStorageEvent.id == 1
        assert self.jsonLogFileStorageEvent.storageName == "memory_registry"
        assert self.jsonLogFileStorageEvent.storageAction == "register"
        assert self.jsonLogFileStorageEvent.targetFilePath == "data/report.log"
        assert self.jsonLogFileStorageEvent.targetFileName == "report.log"
        assert self.jsonLogFileStorageEvent.targetFileSize == 100
        assert self.jsonLogFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileStorageEvent.targetId == 42
        assert self.jsonLogFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileStorageEvent.eventType == "jsonLogFileStorageEvent"
        assert self.jsonLogFileStorageEvent.classType == "JsonLogFileStorageEvent"
        assert self.jsonLogFileStorageEvent.className == "JsonLogFileStorageEvent"
        assert self.jsonLogFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonLogFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonLogFileStorageEvent"
        assert defaultEvent.event == "json log file storage event"
        assert defaultEvent.classType == "JsonLogFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonLogFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileStorageEvent.to_dict()
        createdEvent = JsonLogFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileStorageEvent.to_json()
        createdEvent = JsonLogFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileStorageEvent)
        assert createdEvent.storageName == self.jsonLogFileStorageEvent.storageName
        assert createdEvent.storageAction == self.jsonLogFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileStorageEvent.to_bytes()
        createdEvent = JsonLogFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileStorageEvent)
        assert createdEvent.storageName == self.jsonLogFileStorageEvent.storageName
        assert createdEvent.storageAction == self.jsonLogFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.jsonLogFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.jsonLogFileStorageEvent.storageName = "sqlite_db"
        assert self.jsonLogFileStorageEvent.storageName == "sqlite_db"

        self.jsonLogFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileStorageEvent.storageName = "blocked"
        self.jsonLogFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.jsonLogFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.jsonLogFileStorageEvent.storageAction = "save"
        assert self.jsonLogFileStorageEvent.storageAction == "save"

        self.jsonLogFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileStorageEvent.storageAction = "blocked"
        self.jsonLogFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.jsonLogFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.jsonLogFileStorageEvent, "_storageName", new=123):
            assert self.jsonLogFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.jsonLogFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.jsonLogFileStorageEvent, "_storageAction", new=123):
            assert self.jsonLogFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileStorageEvent.update(updateData) == True
        assert self.jsonLogFileStorageEvent.id == 99
        assert self.jsonLogFileStorageEvent.storageName == "redis_cache"
        assert self.jsonLogFileStorageEvent.storageAction == "load"
        assert self.jsonLogFileStorageEvent.targetId == 88

        assert self.jsonLogFileStorageEvent.update(False) == False
        assert self.jsonLogFileStorageEvent.update({"unknownOnly": 123}) == False

        self.jsonLogFileStorageEvent._readOnly = True
        assert self.jsonLogFileStorageEvent.update(updateData) == False
        self.jsonLogFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileStorageEvent, 'check_conformity', return_value=False):
            assert self.jsonLogFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.jsonLogFileStorageEvent.from_dict(data) == True
        assert self.jsonLogFileStorageEvent.storageName == "file_store"
        assert self.jsonLogFileStorageEvent.storageAction == "save"

        assert self.jsonLogFileStorageEvent.from_dict(False) == False
        assert self.jsonLogFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.jsonLogFileStorageEvent._readOnly = True
        assert self.jsonLogFileStorageEvent.from_dict(data) == False
        self.jsonLogFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonLogFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileStorageEvent) == "class not conform"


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

        for setTarget in (self.jsonLogFileStorageEvent.set_target_from_file, self.jsonLogFileStorageEvent.set_target_from_instance):
            self.jsonLogFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStorageEvent.targetId == 55
            assert self.jsonLogFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStorageEvent.targetClassName == "CustomFile"
            assert self.jsonLogFileStorageEvent.targetClassId == 12
            assert self.jsonLogFileStorageEvent.targetClassCode == 0x120
            assert self.jsonLogFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.jsonLogFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileStorageEvent.targetId == 55
            assert self.jsonLogFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileStorageEvent.lock()
        assert self.jsonLogFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileStorageEvent.update({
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
        assert self.jsonLogFileStorageEvent.targetFilePath == "data/updated.log"
        assert self.jsonLogFileStorageEvent.targetFileName == "updated.log"
        assert self.jsonLogFileStorageEvent.targetFileSize == 88
        assert self.jsonLogFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileStorageEvent.targetId == 43
        assert self.jsonLogFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileStorageEvent, attrName, new=badValue):
                assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False
                assert self.jsonLogFileStorageEvent.to_dict() == {}
                assert str(self.jsonLogFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileStorageEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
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
            event="json log file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of json log file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file storage event_identity",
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
                JsonLogFileStorageEvent.__init_from_dict__(instance.to_dict()),
                JsonLogFileStorageEvent.__init_from_json__(instance.to_json()),
                JsonLogFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileStorageEvent, FileEvent)
        assert isinstance(self.jsonLogFileStorageEvent, FileStorageEvent)
        assert isinstance(self.jsonLogFileStorageEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileStorageEvent, JsonFileStorageEvent)
        assert isinstance(self.jsonLogFileStorageEvent, LogFileEvent)
        assert isinstance(self.jsonLogFileStorageEvent, LogFileStorageEvent)
        assert isinstance(self.jsonLogFileStorageEvent, JsonLogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileStorageEvent.set_target_from_file, self.jsonLogFileStorageEvent.set_target_from_instance):
            self.jsonLogFileStorageEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStorageEvent.targetJsonIsValid == True
            assert self.jsonLogFileStorageEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileStorageEvent.targetJsonLength == 2

            checksum = self.jsonLogFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStorageEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileStorageEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileStorageEvent, attrName, newValue)
            assert getattr(self.jsonLogFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStorageEvent, attrName, badValue)

            assert getattr(self.jsonLogFileStorageEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStorageEvent, attrName)
            assert getattr(self.jsonLogFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False
            assert self.jsonLogFileStorageEvent.to_dict() == {}
            assert str(self.jsonLogFileStorageEvent) == "class not conform"

            setattr(self.jsonLogFileStorageEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileStorageEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileStorageEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStorageEvent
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

        for setTarget in (self.jsonLogFileStorageEvent.set_target_from_file, self.jsonLogFileStorageEvent.set_target_from_instance):
            self.jsonLogFileStorageEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStorageEvent.targetLogIsValid == True
            assert self.jsonLogFileStorageEvent.targetLogEntryCount == 2
            assert self.jsonLogFileStorageEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileStorageEvent.targetLogIsValid == False
            assert self.jsonLogFileStorageEvent.targetLogEntryCount == 2
            assert self.jsonLogFileStorageEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStorageEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileStorageEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStorageEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileStorageEvent, attrName, newValue)
            assert getattr(self.jsonLogFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStorageEvent, attrName, badValue)

            assert getattr(self.jsonLogFileStorageEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStorageEvent, attrName)
            assert getattr(self.jsonLogFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False
            assert self.jsonLogFileStorageEvent.to_dict() == {}
            assert str(self.jsonLogFileStorageEvent) == "class not conform"

            setattr(self.jsonLogFileStorageEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileStorageEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileStorageEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStorageEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileStorageEvent.to_dict()
        checksum = self.jsonLogFileStorageEvent.checksum

        assert self.jsonLogFileStorageEvent.update("not_a_dict") == False
        assert self.jsonLogFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileStorageEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileStorageEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStorageEvent.checksum == checksum

        with mock.patch.object(JsonFileStorageEvent, "to_dict", return_value=False):
            assert self.jsonLogFileStorageEvent.to_dict() == {}
        with mock.patch.object(JsonFileStorageEvent, "from_dict", return_value=False):
            assert self.jsonLogFileStorageEvent.from_dict(data) == False
        with mock.patch.object(JsonFileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileStorageEvent.check_attributes_conformity() == False

        self.jsonLogFileStorageEvent.lock()
        assert self.jsonLogFileStorageEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStorageEvent.from_dict(data) == False
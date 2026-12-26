"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileStorageEvent import *

class Test_logFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the LogFileStorageEvent

            attribute:
                logFileStorageEvent: class to test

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
        self.logFileStorageEvent = LogFileStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            eventType="logFileStorageEvent",
            event="log file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileStorageEvent",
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
        assert isinstance(self.logFileStorageEvent, LogFileStorageEvent)
        assert isinstance(self.logFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.logFileStorageEvent, LogFileEvent)
        assert isinstance(self.logFileStorageEvent, ClassEvent)
        assert isinstance(self.logFileStorageEvent, Event)
        assert isinstance(self.logFileStorageEvent, MainClass)
        assert isinstance(self.logFileStorageEvent, Exception)

        assert self.logFileStorageEvent.id == 1
        assert self.logFileStorageEvent.storageName == "memory_registry"
        assert self.logFileStorageEvent.storageAction == "register"
        assert self.logFileStorageEvent.targetFilePath == "data/report.log"
        assert self.logFileStorageEvent.targetFileName == "report.log"
        assert self.logFileStorageEvent.targetFileSize == 100
        assert self.logFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileStorageEvent.targetId == 42
        assert self.logFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileStorageEvent.eventType == "logFileStorageEvent"
        assert self.logFileStorageEvent.classType == "LogFileStorageEvent"
        assert self.logFileStorageEvent.className == "LogFileStorageEvent"
        assert self.logFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = LogFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "logFileStorageEvent"
        assert defaultEvent.event == "log file storage event"
        assert defaultEvent.classType == "LogFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(LogFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(LogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            LogFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            LogFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileStorageEvent.to_dict()
        createdEvent = LogFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileStorageEvent.to_json()
        createdEvent = LogFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileStorageEvent)
        assert createdEvent.storageName == self.logFileStorageEvent.storageName
        assert createdEvent.storageAction == self.logFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileStorageEvent.to_bytes()
        createdEvent = LogFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileStorageEvent)
        assert createdEvent.storageName == self.logFileStorageEvent.storageName
        assert createdEvent.storageAction == self.logFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.logFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.logFileStorageEvent.storageName = "sqlite_db"
        assert self.logFileStorageEvent.storageName == "sqlite_db"

        self.logFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileStorageEvent.storageName = "blocked"
        self.logFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.logFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.logFileStorageEvent.storageAction = "save"
        assert self.logFileStorageEvent.storageAction == "save"

        self.logFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileStorageEvent.storageAction = "blocked"
        self.logFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.logFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.logFileStorageEvent, "_storageName", new=123):
            assert self.logFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.logFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.logFileStorageEvent, "_storageAction", new=123):
            assert self.logFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.logFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.logFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.logFileStorageEvent.update(updateData) == True
        assert self.logFileStorageEvent.id == 99
        assert self.logFileStorageEvent.storageName == "redis_cache"
        assert self.logFileStorageEvent.storageAction == "load"
        assert self.logFileStorageEvent.targetId == 88

        assert self.logFileStorageEvent.update(False) == False
        assert self.logFileStorageEvent.update({"unknownOnly": 123}) == False

        self.logFileStorageEvent._readOnly = True
        assert self.logFileStorageEvent.update(updateData) == False
        self.logFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.logFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileStorageEvent, 'check_conformity', return_value=False):
            assert self.logFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.logFileStorageEvent.from_dict(data) == True
        assert self.logFileStorageEvent.storageName == "file_store"
        assert self.logFileStorageEvent.storageAction == "save"

        assert self.logFileStorageEvent.from_dict(False) == False
        assert self.logFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.logFileStorageEvent._readOnly = True
        assert self.logFileStorageEvent.from_dict(data) == False
        self.logFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.logFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.logFileStorageEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.logFileStorageEvent.set_target_from_file, self.logFileStorageEvent.set_target_from_instance):
            self.logFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileStorageEvent.targetId == 55
            assert self.logFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileStorageEvent.targetClassName == "CustomFile"
            assert self.logFileStorageEvent.targetClassId == 12
            assert self.logFileStorageEvent.targetClassCode == 0x120
            assert self.logFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.logFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.logFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.logFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileStorageEvent.targetId == 55
            assert self.logFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.logFileStorageEvent.lock()
        assert self.logFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.logFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileStorageEvent.update({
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
        assert self.logFileStorageEvent.targetFilePath == "data/updated.log"
        assert self.logFileStorageEvent.targetFileName == "updated.log"
        assert self.logFileStorageEvent.targetFileSize == 88
        assert self.logFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileStorageEvent.targetId == 43
        assert self.logFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileStorageEvent, attrName, new=badValue):
                assert self.logFileStorageEvent.check_attributes_conformity() == False
                assert self.logFileStorageEvent.to_dict() == {}
                assert str(self.logFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileStorageEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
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
            event="log file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of log file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file storage event_identity",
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
                LogFileStorageEvent.__init_from_dict__(instance.to_dict()),
                LogFileStorageEvent.__init_from_json__(instance.to_json()),
                LogFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileStorageEvent, FileEvent)
        assert isinstance(self.logFileStorageEvent, FileStorageEvent)
        assert isinstance(self.logFileStorageEvent, LogFileEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileStorageEvent.set_target_from_file, self.logFileStorageEvent.set_target_from_instance):
            self.logFileStorageEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.logFileStorageEvent.targetLogIsValid == True
            assert self.logFileStorageEvent.targetLogEntryCount == 2
            assert self.logFileStorageEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileStorageEvent.targetLogIsValid == False
            assert self.logFileStorageEvent.targetLogEntryCount == 2
            assert self.logFileStorageEvent.targetLogDamagedLineCount == 1

            checksum = self.logFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.logFileStorageEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileStorageEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileStorageEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileStorageEvent, attrName, newValue)
            assert getattr(self.logFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileStorageEvent, attrName, badValue)

            assert getattr(self.logFileStorageEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileStorageEvent, attrName)
            assert getattr(self.logFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.logFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.logFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.logFileStorageEvent.check_attributes_conformity() == False
            assert self.logFileStorageEvent.to_dict() == {}
            assert str(self.logFileStorageEvent) == "class not conform"

            setattr(self.logFileStorageEvent, f"_{attrName}", goodValue)
            assert self.logFileStorageEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileStorageEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileStorageEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileStorageEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileStorageEvent.to_dict()
        checksum = self.logFileStorageEvent.checksum

        assert self.logFileStorageEvent.update("not_a_dict") == False
        assert self.logFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.logFileStorageEvent.from_dict("not_a_dict") == False
        assert self.logFileStorageEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileStorageEvent.checksum == checksum

        with mock.patch.object(FileStorageEvent, "to_dict", return_value=False):
            assert self.logFileStorageEvent.to_dict() == {}
        with mock.patch.object(FileStorageEvent, "from_dict", return_value=False):
            assert self.logFileStorageEvent.from_dict(data) == False
        with mock.patch.object(FileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.logFileStorageEvent.check_attributes_conformity() == False

        self.logFileStorageEvent.lock()
        assert self.logFileStorageEvent.update({"targetLogIsValid": False}) == False
        assert self.logFileStorageEvent.from_dict(data) == False
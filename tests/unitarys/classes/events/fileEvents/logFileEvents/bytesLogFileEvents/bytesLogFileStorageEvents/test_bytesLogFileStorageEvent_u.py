"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileStorageEvent import *

class Test_bytesLogFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileStorageEvent

            attribute:
                bytesLogFileStorageEvent: class to test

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
        self.bytesLogFileStorageEvent = BytesLogFileStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileStorageEvent",
            event="bytes log file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileStorageEvent",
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
        assert isinstance(self.bytesLogFileStorageEvent, BytesLogFileStorageEvent)
        assert isinstance(self.bytesLogFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.bytesLogFileStorageEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileStorageEvent, ClassEvent)
        assert isinstance(self.bytesLogFileStorageEvent, Event)
        assert isinstance(self.bytesLogFileStorageEvent, MainClass)
        assert isinstance(self.bytesLogFileStorageEvent, Exception)

        assert self.bytesLogFileStorageEvent.id == 1
        assert self.bytesLogFileStorageEvent.storageName == "memory_registry"
        assert self.bytesLogFileStorageEvent.storageAction == "register"
        assert self.bytesLogFileStorageEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileStorageEvent.targetFileName == "report.log"
        assert self.bytesLogFileStorageEvent.targetFileSize == 100
        assert self.bytesLogFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileStorageEvent.targetId == 42
        assert self.bytesLogFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileStorageEvent.eventType == "bytesLogFileStorageEvent"
        assert self.bytesLogFileStorageEvent.classType == "BytesLogFileStorageEvent"
        assert self.bytesLogFileStorageEvent.className == "BytesLogFileStorageEvent"
        assert self.bytesLogFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesLogFileStorageEvent"
        assert defaultEvent.event == "bytes log file storage event"
        assert defaultEvent.classType == "BytesLogFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileStorageEvent.to_dict()
        createdEvent = BytesLogFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileStorageEvent.to_json()
        createdEvent = BytesLogFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileStorageEvent)
        assert createdEvent.storageName == self.bytesLogFileStorageEvent.storageName
        assert createdEvent.storageAction == self.bytesLogFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileStorageEvent.to_bytes()
        createdEvent = BytesLogFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileStorageEvent)
        assert createdEvent.storageName == self.bytesLogFileStorageEvent.storageName
        assert createdEvent.storageAction == self.bytesLogFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.bytesLogFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.bytesLogFileStorageEvent.storageName = "sqlite_db"
        assert self.bytesLogFileStorageEvent.storageName == "sqlite_db"

        self.bytesLogFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileStorageEvent.storageName = "blocked"
        self.bytesLogFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.bytesLogFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.bytesLogFileStorageEvent.storageAction = "save"
        assert self.bytesLogFileStorageEvent.storageAction == "save"

        self.bytesLogFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileStorageEvent.storageAction = "blocked"
        self.bytesLogFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.bytesLogFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.bytesLogFileStorageEvent, "_storageName", new=123):
            assert self.bytesLogFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.bytesLogFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.bytesLogFileStorageEvent, "_storageAction", new=123):
            assert self.bytesLogFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileStorageEvent.update(updateData) == True
        assert self.bytesLogFileStorageEvent.id == 99
        assert self.bytesLogFileStorageEvent.storageName == "redis_cache"
        assert self.bytesLogFileStorageEvent.storageAction == "load"
        assert self.bytesLogFileStorageEvent.targetId == 88

        assert self.bytesLogFileStorageEvent.update(False) == False
        assert self.bytesLogFileStorageEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileStorageEvent._readOnly = True
        assert self.bytesLogFileStorageEvent.update(updateData) == False
        self.bytesLogFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileStorageEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.bytesLogFileStorageEvent.from_dict(data) == True
        assert self.bytesLogFileStorageEvent.storageName == "file_store"
        assert self.bytesLogFileStorageEvent.storageAction == "save"

        assert self.bytesLogFileStorageEvent.from_dict(False) == False
        assert self.bytesLogFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileStorageEvent._readOnly = True
        assert self.bytesLogFileStorageEvent.from_dict(data) == False
        self.bytesLogFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileStorageEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesLogFileStorageEvent.set_target_from_file, self.bytesLogFileStorageEvent.set_target_from_instance):
            self.bytesLogFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileStorageEvent.targetId == 55
            assert self.bytesLogFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileStorageEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileStorageEvent.targetClassId == 12
            assert self.bytesLogFileStorageEvent.targetClassCode == 0x120
            assert self.bytesLogFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileStorageEvent.targetId == 55
            assert self.bytesLogFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileStorageEvent.lock()
        assert self.bytesLogFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileStorageEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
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
        assert self.bytesLogFileStorageEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileStorageEvent.targetFileName == "updated.log"
        assert self.bytesLogFileStorageEvent.targetFileSize == 88
        assert self.bytesLogFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileStorageEvent.targetId == 43
        assert self.bytesLogFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileStorageEvent, attrName, new=badValue):
                assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False
                assert self.bytesLogFileStorageEvent.to_dict() == {}
                assert str(self.bytesLogFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileStorageEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes log file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of bytes log file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file storage event_identity",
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
                BytesLogFileStorageEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileStorageEvent.__init_from_json__(instance.to_json()),
                BytesLogFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileStorageEvent, FileEvent)
        assert isinstance(self.bytesLogFileStorageEvent, FileStorageEvent)
        assert isinstance(self.bytesLogFileStorageEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileStorageEvent, BytesFileStorageEvent)
        assert isinstance(self.bytesLogFileStorageEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileStorageEvent, LogFileStorageEvent)
        assert isinstance(self.bytesLogFileStorageEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileStorageEvent.set_target_from_file, self.bytesLogFileStorageEvent.set_target_from_instance):
            self.bytesLogFileStorageEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileStorageEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileStorageEvent.targetBytesFormat == "png"
            assert self.bytesLogFileStorageEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileStorageEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileStorageEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileStorageEvent, attrName, newValue)
            assert getattr(self.bytesLogFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileStorageEvent, attrName, badValue)

            assert getattr(self.bytesLogFileStorageEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileStorageEvent, attrName)
            assert getattr(self.bytesLogFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False
            assert self.bytesLogFileStorageEvent.to_dict() == {}
            assert str(self.bytesLogFileStorageEvent) == "class not conform"

            setattr(self.bytesLogFileStorageEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileStorageEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileStorageEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileStorageEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileStorageEvent.set_target_from_file, self.bytesLogFileStorageEvent.set_target_from_instance):
            self.bytesLogFileStorageEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileStorageEvent.targetLogIsValid == True
            assert self.bytesLogFileStorageEvent.targetLogEntryCount == 2
            assert self.bytesLogFileStorageEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileStorageEvent.targetLogIsValid == False
            assert self.bytesLogFileStorageEvent.targetLogEntryCount == 2
            assert self.bytesLogFileStorageEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileStorageEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileStorageEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileStorageEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileStorageEvent, attrName, newValue)
            assert getattr(self.bytesLogFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileStorageEvent, attrName, badValue)

            assert getattr(self.bytesLogFileStorageEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileStorageEvent, attrName)
            assert getattr(self.bytesLogFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False
            assert self.bytesLogFileStorageEvent.to_dict() == {}
            assert str(self.bytesLogFileStorageEvent) == "class not conform"

            setattr(self.bytesLogFileStorageEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileStorageEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileStorageEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileStorageEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileStorageEvent.to_dict()
        checksum = self.bytesLogFileStorageEvent.checksum

        assert self.bytesLogFileStorageEvent.update("not_a_dict") == False
        assert self.bytesLogFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileStorageEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileStorageEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileStorageEvent.checksum == checksum

        with mock.patch.object(BytesFileStorageEvent, "to_dict", return_value=False):
            assert self.bytesLogFileStorageEvent.to_dict() == {}
        with mock.patch.object(BytesFileStorageEvent, "from_dict", return_value=False):
            assert self.bytesLogFileStorageEvent.from_dict(data) == False
        with mock.patch.object(BytesFileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileStorageEvent.check_attributes_conformity() == False

        self.bytesLogFileStorageEvent.lock()
        assert self.bytesLogFileStorageEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileStorageEvent.from_dict(data) == False
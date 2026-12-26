"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileUnregistered import *

class Test_bytesLogFileUnregistered_u(unittest.TestCase):
    """
        testing class of the BytesLogFileUnregistered

            attribute:
                bytesLogFileUnregistered: class to test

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
        self.bytesLogFileUnregistered = BytesLogFileUnregistered(
            id=1,
            storageName="memory_registry",
            storageAction="unregister",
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
            event="bytes log file unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileUnregistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileUnregistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnregisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileUnregistered, BytesLogFileUnregistered)
        assert isinstance(self.bytesLogFileUnregistered, FileStorageEvent)
        assert isinstance(self.bytesLogFileUnregistered, ClassStorageEvent)
        assert isinstance(self.bytesLogFileUnregistered, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileUnregistered, ClassEvent)
        assert isinstance(self.bytesLogFileUnregistered, Event)
        assert isinstance(self.bytesLogFileUnregistered, MainClass)
        assert isinstance(self.bytesLogFileUnregistered, Exception)

        assert self.bytesLogFileUnregistered.id == 1
        assert self.bytesLogFileUnregistered.storageName == "memory_registry"
        assert self.bytesLogFileUnregistered.storageAction == "unregister"
        assert self.bytesLogFileUnregistered.targetFilePath == "data/report.log"
        assert self.bytesLogFileUnregistered.targetFileName == "report.log"
        assert self.bytesLogFileUnregistered.targetFileSize == 100
        assert self.bytesLogFileUnregistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileUnregistered.targetId == 42
        assert self.bytesLogFileUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileUnregistered.eventType == "bytesLogFileStorageEvent"
        assert self.bytesLogFileUnregistered.event == "bytes log file unregistered"
        assert self.bytesLogFileUnregistered.classType == "BytesLogFileUnregistered"
        assert self.bytesLogFileUnregistered.className == "BytesLogFileUnregistered"
        assert self.bytesLogFileUnregistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileUnregistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "unregister"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileStorageEvent"
        assert defaultEvt.event == "bytes log file unregistered"
        assert defaultEvt.classType == "BytesLogFileUnregistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileUnregistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(storageName=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(storageAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileUnregistered.to_dict()
        createdEvent = BytesLogFileUnregistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileUnregistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileUnregistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileUnregistered.to_json()
        createdEvent = BytesLogFileUnregistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileUnregistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileUnregistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileUnregistered.to_bytes()
        createdEvent = BytesLogFileUnregistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileUnregistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileUnregistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileUnregistered.set_target_from_file, self.bytesLogFileUnregistered.set_target_from_instance):
            self.bytesLogFileUnregistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileUnregistered.targetId == 55
            assert self.bytesLogFileUnregistered.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileUnregistered.targetClassName == "CustomFile"
            assert self.bytesLogFileUnregistered.targetClassId == 12
            assert self.bytesLogFileUnregistered.targetClassCode == 0x120
            assert self.bytesLogFileUnregistered.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileUnregistered.targetFileName == sourceFile.fileName
            assert self.bytesLogFileUnregistered.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileUnregistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileUnregistered.targetId == 55
            assert self.bytesLogFileUnregistered.targetFileSize == sourceFile.fileSize

        self.bytesLogFileUnregistered.lock()
        assert self.bytesLogFileUnregistered.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileUnregistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileUnregistered.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileUnregistered.update({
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
        assert self.bytesLogFileUnregistered.targetFilePath == "data/updated.log"
        assert self.bytesLogFileUnregistered.targetFileName == "updated.log"
        assert self.bytesLogFileUnregistered.targetFileSize == 88
        assert self.bytesLogFileUnregistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileUnregistered.targetId == 43
        assert self.bytesLogFileUnregistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileUnregistered(
            storageName="_identity",
            storageAction="unregister_identity",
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
            event="bytes log file unregistered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnregistered_identity",
            description="instance of bytes log file unregistered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnregistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file unregistered event_identity",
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
                BytesLogFileUnregistered.__init_from_dict__(instance.to_dict()),
                BytesLogFileUnregistered.__init_from_json__(instance.to_json()),
                BytesLogFileUnregistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileUnregistered, FileEvent)
        assert isinstance(self.bytesLogFileUnregistered, FileStorageEvent)
        assert isinstance(self.bytesLogFileUnregistered, FileUnregistered)
        assert isinstance(self.bytesLogFileUnregistered, BytesFileEvent)
        assert isinstance(self.bytesLogFileUnregistered, BytesFileStorageEvent)
        assert isinstance(self.bytesLogFileUnregistered, BytesFileUnregistered)
        assert isinstance(self.bytesLogFileUnregistered, LogFileEvent)
        assert isinstance(self.bytesLogFileUnregistered, LogFileStorageEvent)
        assert isinstance(self.bytesLogFileUnregistered, LogFileUnregistered)
        assert isinstance(self.bytesLogFileUnregistered, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileUnregistered, BytesLogFileStorageEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileUnregistered.set_target_from_file, self.bytesLogFileUnregistered.set_target_from_instance):
            self.bytesLogFileUnregistered.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileUnregistered.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileUnregistered.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileUnregistered.targetBytesIsAnalyzed == True
            assert self.bytesLogFileUnregistered.targetBytesFormat == "png"
            assert self.bytesLogFileUnregistered.targetBytesIsBinary == True

            checksum = self.bytesLogFileUnregistered.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileUnregistered.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileUnregistered()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileUnregistered, attrName, newValue)
            assert getattr(self.bytesLogFileUnregistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileUnregistered, attrName, badValue)

            assert getattr(self.bytesLogFileUnregistered, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileUnregistered, attrName)
            assert getattr(self.bytesLogFileUnregistered, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileUnregistered, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileUnregistered, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileUnregistered.check_attributes_conformity() == False
            assert self.bytesLogFileUnregistered.to_dict() == {}
            assert str(self.bytesLogFileUnregistered) == "class not conform"

            setattr(self.bytesLogFileUnregistered, f"_{attrName}", goodValue)
            assert self.bytesLogFileUnregistered.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileUnregistered.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileUnregistered.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileUnregistered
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

        for setTarget in (self.bytesLogFileUnregistered.set_target_from_file, self.bytesLogFileUnregistered.set_target_from_instance):
            self.bytesLogFileUnregistered.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileUnregistered.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileUnregistered.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileUnregistered.targetLogIsValid == True
            assert self.bytesLogFileUnregistered.targetLogEntryCount == 2
            assert self.bytesLogFileUnregistered.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileUnregistered.targetLogIsValid == False
            assert self.bytesLogFileUnregistered.targetLogEntryCount == 2
            assert self.bytesLogFileUnregistered.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileUnregistered.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileUnregistered.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileUnregistered()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileUnregistered(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileUnregistered, attrName, newValue)
            assert getattr(self.bytesLogFileUnregistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileUnregistered, attrName, badValue)

            assert getattr(self.bytesLogFileUnregistered, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileUnregistered, attrName)
            assert getattr(self.bytesLogFileUnregistered, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileUnregistered, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileUnregistered, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileUnregistered.check_attributes_conformity() == False
            assert self.bytesLogFileUnregistered.to_dict() == {}
            assert str(self.bytesLogFileUnregistered) == "class not conform"

            setattr(self.bytesLogFileUnregistered, f"_{attrName}", goodValue)
            assert self.bytesLogFileUnregistered.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileUnregistered.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileUnregistered.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileUnregistered
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileUnregistered.to_dict()
        checksum = self.bytesLogFileUnregistered.checksum

        assert self.bytesLogFileUnregistered.update("not_a_dict") == False
        assert self.bytesLogFileUnregistered.update({"unknownKey": 1}) == False
        assert self.bytesLogFileUnregistered.from_dict("not_a_dict") == False
        assert self.bytesLogFileUnregistered.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileUnregistered.checksum == checksum

        with mock.patch.object(BytesFileUnregistered, "to_dict", return_value=False):
            assert self.bytesLogFileUnregistered.to_dict() == {}
        with mock.patch.object(BytesFileUnregistered, "from_dict", return_value=False):
            assert self.bytesLogFileUnregistered.from_dict(data) == False
        with mock.patch.object(BytesFileUnregistered, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileUnregistered.check_attributes_conformity() == False

        self.bytesLogFileUnregistered.lock()
        assert self.bytesLogFileUnregistered.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileUnregistered.from_dict(data) == False
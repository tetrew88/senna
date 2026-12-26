"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileLoaded import *

class Test_bytesLogFileLoaded_u(unittest.TestCase):
    """
        testing class of the BytesLogFileLoaded

            attribute:
                bytesLogFileLoaded: class to test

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
        self.bytesLogFileLoaded = BytesLogFileLoaded(
            id=1,
            storageName="sqlite_store",
            storageAction="load",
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
            event="bytes log file loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileLoaded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileLoaded",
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
        assert isinstance(self.bytesLogFileLoaded, BytesLogFileLoaded)
        assert isinstance(self.bytesLogFileLoaded, FileStorageEvent)
        assert isinstance(self.bytesLogFileLoaded, ClassStorageEvent)
        assert isinstance(self.bytesLogFileLoaded, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLoaded, ClassEvent)
        assert isinstance(self.bytesLogFileLoaded, Event)
        assert isinstance(self.bytesLogFileLoaded, MainClass)
        assert isinstance(self.bytesLogFileLoaded, Exception)

        assert self.bytesLogFileLoaded.id == 1
        assert self.bytesLogFileLoaded.storageName == "sqlite_store"
        assert self.bytesLogFileLoaded.storageAction == "load"
        assert self.bytesLogFileLoaded.targetFilePath == "data/report.log"
        assert self.bytesLogFileLoaded.targetFileName == "report.log"
        assert self.bytesLogFileLoaded.targetFileSize == 100
        assert self.bytesLogFileLoaded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileLoaded.targetId == 42
        assert self.bytesLogFileLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileLoaded.eventType == "bytesLogFileStorageEvent"
        assert self.bytesLogFileLoaded.event == "bytes log file loaded"
        assert self.bytesLogFileLoaded.classType == "BytesLogFileLoaded"
        assert self.bytesLogFileLoaded.className == "BytesLogFileLoaded"
        assert self.bytesLogFileLoaded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileLoaded(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "load"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileStorageEvent"
        assert defaultEvt.event == "bytes log file loaded"
        assert defaultEvt.classType == "BytesLogFileLoaded"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileLoaded):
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
            BytesLogFileLoaded(storageName=123)
        with self.assertRaises(TypeError):
            BytesLogFileLoaded(storageAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileLoaded.to_dict()
        createdEvent = BytesLogFileLoaded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLoaded.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileLoaded.to_json()
        createdEvent = BytesLogFileLoaded.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLoaded.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileLoaded.to_bytes()
        createdEvent = BytesLogFileLoaded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileLoaded.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileLoaded.set_target_from_file, self.bytesLogFileLoaded.set_target_from_instance):
            self.bytesLogFileLoaded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLoaded.targetId == 55
            assert self.bytesLogFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLoaded.targetClassName == "CustomFile"
            assert self.bytesLogFileLoaded.targetClassId == 12
            assert self.bytesLogFileLoaded.targetClassCode == 0x120
            assert self.bytesLogFileLoaded.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLoaded.targetFileName == sourceFile.fileName
            assert self.bytesLogFileLoaded.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileLoaded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileLoaded.targetId == 55
            assert self.bytesLogFileLoaded.targetFileSize == sourceFile.fileSize

        self.bytesLogFileLoaded.lock()
        assert self.bytesLogFileLoaded.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileLoaded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileLoaded.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileLoaded.update({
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
        assert self.bytesLogFileLoaded.targetFilePath == "data/updated.log"
        assert self.bytesLogFileLoaded.targetFileName == "updated.log"
        assert self.bytesLogFileLoaded.targetFileSize == 88
        assert self.bytesLogFileLoaded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileLoaded.targetId == 43
        assert self.bytesLogFileLoaded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileLoaded(
            storageName="_identity",
            storageAction="load_identity",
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
            event="bytes log file loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLoaded_identity",
            description="instance of bytes log file loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file loaded event_identity",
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
                BytesLogFileLoaded.__init_from_dict__(instance.to_dict()),
                BytesLogFileLoaded.__init_from_json__(instance.to_json()),
                BytesLogFileLoaded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileLoaded, FileEvent)
        assert isinstance(self.bytesLogFileLoaded, FileStorageEvent)
        assert isinstance(self.bytesLogFileLoaded, FileLoaded)
        assert isinstance(self.bytesLogFileLoaded, BytesFileEvent)
        assert isinstance(self.bytesLogFileLoaded, BytesFileStorageEvent)
        assert isinstance(self.bytesLogFileLoaded, BytesFileLoaded)
        assert isinstance(self.bytesLogFileLoaded, LogFileEvent)
        assert isinstance(self.bytesLogFileLoaded, LogFileStorageEvent)
        assert isinstance(self.bytesLogFileLoaded, LogFileLoaded)
        assert isinstance(self.bytesLogFileLoaded, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileLoaded, BytesLogFileStorageEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileLoaded.set_target_from_file, self.bytesLogFileLoaded.set_target_from_instance):
            self.bytesLogFileLoaded.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLoaded.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLoaded.targetBytesIsAnalyzed == True
            assert self.bytesLogFileLoaded.targetBytesFormat == "png"
            assert self.bytesLogFileLoaded.targetBytesIsBinary == True

            checksum = self.bytesLogFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLoaded.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileLoaded()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileLoaded, attrName, newValue)
            assert getattr(self.bytesLogFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLoaded, attrName, badValue)

            assert getattr(self.bytesLogFileLoaded, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileLoaded, attrName)
            assert getattr(self.bytesLogFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLoaded.check_attributes_conformity() == False
            assert self.bytesLogFileLoaded.to_dict() == {}
            assert str(self.bytesLogFileLoaded) == "class not conform"

            setattr(self.bytesLogFileLoaded, f"_{attrName}", goodValue)
            assert self.bytesLogFileLoaded.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileLoaded.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileLoaded.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLoaded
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

        for setTarget in (self.bytesLogFileLoaded.set_target_from_file, self.bytesLogFileLoaded.set_target_from_instance):
            self.bytesLogFileLoaded.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileLoaded.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileLoaded.targetLogIsValid == True
            assert self.bytesLogFileLoaded.targetLogEntryCount == 2
            assert self.bytesLogFileLoaded.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileLoaded.targetLogIsValid == False
            assert self.bytesLogFileLoaded.targetLogEntryCount == 2
            assert self.bytesLogFileLoaded.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileLoaded.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileLoaded()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileLoaded(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileLoaded, attrName, newValue)
            assert getattr(self.bytesLogFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileLoaded, attrName, badValue)

            assert getattr(self.bytesLogFileLoaded, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileLoaded, attrName)
            assert getattr(self.bytesLogFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileLoaded.check_attributes_conformity() == False
            assert self.bytesLogFileLoaded.to_dict() == {}
            assert str(self.bytesLogFileLoaded) == "class not conform"

            setattr(self.bytesLogFileLoaded, f"_{attrName}", goodValue)
            assert self.bytesLogFileLoaded.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileLoaded.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileLoaded.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileLoaded
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileLoaded.to_dict()
        checksum = self.bytesLogFileLoaded.checksum

        assert self.bytesLogFileLoaded.update("not_a_dict") == False
        assert self.bytesLogFileLoaded.update({"unknownKey": 1}) == False
        assert self.bytesLogFileLoaded.from_dict("not_a_dict") == False
        assert self.bytesLogFileLoaded.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLoaded.checksum == checksum

        with mock.patch.object(BytesFileLoaded, "to_dict", return_value=False):
            assert self.bytesLogFileLoaded.to_dict() == {}
        with mock.patch.object(BytesFileLoaded, "from_dict", return_value=False):
            assert self.bytesLogFileLoaded.from_dict(data) == False
        with mock.patch.object(BytesFileLoaded, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileLoaded.check_attributes_conformity() == False

        self.bytesLogFileLoaded.lock()
        assert self.bytesLogFileLoaded.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileLoaded.from_dict(data) == False
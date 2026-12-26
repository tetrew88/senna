"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileRead import *

class Test_bytesLogFileRead_u(unittest.TestCase):
    """
        testing class of the BytesLogFileRead

            attribute:
                bytesLogFileRead: class to test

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
        self.bytesLogFileRead = BytesLogFileRead(
            id=1,
            accessorName="debug_console",
            accessType="read",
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
            eventType="bytesLogFileAccessEvent",
            event="bytes log file read",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileRead",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileRead",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileReadTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileRead, BytesLogFileRead)
        assert isinstance(self.bytesLogFileRead, FileAccessEvent)
        assert isinstance(self.bytesLogFileRead, ClassAccessEvent)
        assert isinstance(self.bytesLogFileRead, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileRead, ClassEvent)
        assert isinstance(self.bytesLogFileRead, Event)
        assert isinstance(self.bytesLogFileRead, MainClass)
        assert isinstance(self.bytesLogFileRead, Exception)

        assert self.bytesLogFileRead.id == 1
        assert self.bytesLogFileRead.accessorName == "debug_console"
        assert self.bytesLogFileRead.accessType == "read"
        assert self.bytesLogFileRead.targetFilePath == "data/report.log"
        assert self.bytesLogFileRead.targetFileName == "report.log"
        assert self.bytesLogFileRead.targetFileSize == 100
        assert self.bytesLogFileRead.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileRead.targetId == 42
        assert self.bytesLogFileRead.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileRead.eventType == "bytesLogFileAccessEvent"
        assert self.bytesLogFileRead.event == "bytes log file read"
        assert self.bytesLogFileRead.classType == "BytesLogFileRead"
        assert self.bytesLogFileRead.className == "BytesLogFileRead"
        assert self.bytesLogFileRead.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileRead(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "read"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileAccessEvent"
        assert defaultEvt.event == "bytes log file read"
        assert defaultEvt.classType == "BytesLogFileRead"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileRead):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileRead(accessorName=123)
        with self.assertRaises(TypeError):
            BytesLogFileRead(accessType=123)
        with self.assertRaises(TypeError):
            BytesLogFileRead(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileRead.to_dict()
        createdEvent = BytesLogFileRead.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileRead.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileRead.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileRead.to_json()
        createdEvent = BytesLogFileRead.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileRead.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileRead.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileRead.to_bytes()
        createdEvent = BytesLogFileRead.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileRead.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileRead.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileRead.set_target_from_file, self.bytesLogFileRead.set_target_from_instance):
            self.bytesLogFileRead.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileRead.targetId == 55
            assert self.bytesLogFileRead.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileRead.targetClassName == "CustomFile"
            assert self.bytesLogFileRead.targetClassId == 12
            assert self.bytesLogFileRead.targetClassCode == 0x120
            assert self.bytesLogFileRead.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileRead.targetFileName == sourceFile.fileName
            assert self.bytesLogFileRead.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileRead.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileRead.targetId == 55
            assert self.bytesLogFileRead.targetFileSize == sourceFile.fileSize

        self.bytesLogFileRead.lock()
        assert self.bytesLogFileRead.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileRead.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileRead.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileRead.update({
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
        assert self.bytesLogFileRead.targetFilePath == "data/updated.log"
        assert self.bytesLogFileRead.targetFileName == "updated.log"
        assert self.bytesLogFileRead.targetFileSize == 88
        assert self.bytesLogFileRead.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileRead.targetId == 43
        assert self.bytesLogFileRead.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileRead(
            accessorName="_identity",
            accessType="read_identity",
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
            eventType="fileAccessEvent_identity",
            event="bytes log file read_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRead_identity",
            description="instance of bytes log file read event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRead_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file read event_identity",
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
                BytesLogFileRead.__init_from_dict__(instance.to_dict()),
                BytesLogFileRead.__init_from_json__(instance.to_json()),
                BytesLogFileRead.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileRead, FileEvent)
        assert isinstance(self.bytesLogFileRead, FileAccessEvent)
        assert isinstance(self.bytesLogFileRead, FileRead)
        assert isinstance(self.bytesLogFileRead, BytesFileEvent)
        assert isinstance(self.bytesLogFileRead, BytesFileAccessEvent)
        assert isinstance(self.bytesLogFileRead, BytesFileRead)
        assert isinstance(self.bytesLogFileRead, LogFileEvent)
        assert isinstance(self.bytesLogFileRead, LogFileAccessEvent)
        assert isinstance(self.bytesLogFileRead, LogFileRead)
        assert isinstance(self.bytesLogFileRead, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileRead, BytesLogFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileRead.set_target_from_file, self.bytesLogFileRead.set_target_from_instance):
            self.bytesLogFileRead.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileRead.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileRead.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileRead.targetBytesIsAnalyzed == True
            assert self.bytesLogFileRead.targetBytesFormat == "png"
            assert self.bytesLogFileRead.targetBytesIsBinary == True

            checksum = self.bytesLogFileRead.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileRead.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileRead()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileRead(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileRead(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileRead(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileRead, attrName, newValue)
            assert getattr(self.bytesLogFileRead, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileRead, attrName, badValue)

            assert getattr(self.bytesLogFileRead, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileRead, attrName)
            assert getattr(self.bytesLogFileRead, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileRead, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileRead, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileRead.check_attributes_conformity() == False
            assert self.bytesLogFileRead.to_dict() == {}
            assert str(self.bytesLogFileRead) == "class not conform"

            setattr(self.bytesLogFileRead, f"_{attrName}", goodValue)
            assert self.bytesLogFileRead.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileRead.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileRead.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileRead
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

        for setTarget in (self.bytesLogFileRead.set_target_from_file, self.bytesLogFileRead.set_target_from_instance):
            self.bytesLogFileRead.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileRead.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileRead.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileRead.targetLogIsValid == True
            assert self.bytesLogFileRead.targetLogEntryCount == 2
            assert self.bytesLogFileRead.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileRead.targetLogIsValid == False
            assert self.bytesLogFileRead.targetLogEntryCount == 2
            assert self.bytesLogFileRead.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileRead.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileRead.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileRead()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileRead(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileRead(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileRead(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileRead, attrName, newValue)
            assert getattr(self.bytesLogFileRead, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileRead, attrName, badValue)

            assert getattr(self.bytesLogFileRead, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileRead, attrName)
            assert getattr(self.bytesLogFileRead, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileRead, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileRead, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileRead.check_attributes_conformity() == False
            assert self.bytesLogFileRead.to_dict() == {}
            assert str(self.bytesLogFileRead) == "class not conform"

            setattr(self.bytesLogFileRead, f"_{attrName}", goodValue)
            assert self.bytesLogFileRead.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileRead.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileRead.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileRead
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileRead.to_dict()
        checksum = self.bytesLogFileRead.checksum

        assert self.bytesLogFileRead.update("not_a_dict") == False
        assert self.bytesLogFileRead.update({"unknownKey": 1}) == False
        assert self.bytesLogFileRead.from_dict("not_a_dict") == False
        assert self.bytesLogFileRead.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileRead.checksum == checksum

        with mock.patch.object(BytesFileRead, "to_dict", return_value=False):
            assert self.bytesLogFileRead.to_dict() == {}
        with mock.patch.object(BytesFileRead, "from_dict", return_value=False):
            assert self.bytesLogFileRead.from_dict(data) == False
        with mock.patch.object(BytesFileRead, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileRead.check_attributes_conformity() == False

        self.bytesLogFileRead.lock()
        assert self.bytesLogFileRead.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileRead.from_dict(data) == False
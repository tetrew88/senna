"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileWriteEvents.bytesLogFileAppended import *

class Test_bytesLogFileAppended_u(unittest.TestCase):
    """
        testing class of the BytesLogFileAppended

            attribute:
                bytesLogFileAppended: class to test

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
        self.bytesLogFileAppended = BytesLogFileAppended(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            fileAction="append",
            targetFileSize=100,
            targetFileName="report.log",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileWriteEvent",
            event="bytes log file appended",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileAppended",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileAppended",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAppendedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileAppended, BytesLogFileAppended)
        assert isinstance(self.bytesLogFileAppended, FileWriteEvent)
        assert isinstance(self.bytesLogFileAppended, FileOperationEvent)
        assert isinstance(self.bytesLogFileAppended, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAppended, ClassEvent)
        assert isinstance(self.bytesLogFileAppended, Event)
        assert isinstance(self.bytesLogFileAppended, MainClass)
        assert isinstance(self.bytesLogFileAppended, Exception)

        assert self.bytesLogFileAppended.id == 1
        assert self.bytesLogFileAppended.targetFilePath == "data/report.log"
        assert self.bytesLogFileAppended.fileAction == "append"
        assert self.bytesLogFileAppended.targetFileSize == 100
        assert self.bytesLogFileAppended.targetFileName == "report.log"
        assert self.bytesLogFileAppended.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileAppended.targetId == 42
        assert self.bytesLogFileAppended.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileAppended.eventType == "bytesLogFileWriteEvent"
        assert self.bytesLogFileAppended.event == "bytes log file appended"
        assert self.bytesLogFileAppended.classType == "BytesLogFileAppended"
        assert self.bytesLogFileAppended.className == "BytesLogFileAppended"
        assert self.bytesLogFileAppended.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileAppended(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "append"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileWriteEvent"
        assert defaultEvt.event == "bytes log file appended"
        assert defaultEvt.classType == "BytesLogFileAppended"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileAppended):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileAppended(fileAction=123)
        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileAppended.to_dict()
        createdEvent = BytesLogFileAppended.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "append"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAppended.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAppended.__init_from_dict__({"targetFilePath": "data/report.log"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileAppended.to_json()
        createdEvent = BytesLogFileAppended.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAppended.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAppended.__init_from_json__(json.dumps({"targetFilePath": "data/report.log"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileAppended.to_bytes()
        createdEvent = BytesLogFileAppended.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.log"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAppended.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAppended.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.log"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileAppended.set_target_from_file, self.bytesLogFileAppended.set_target_from_instance):
            self.bytesLogFileAppended.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAppended.targetId == 55
            assert self.bytesLogFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAppended.targetClassName == "CustomFile"
            assert self.bytesLogFileAppended.targetClassId == 12
            assert self.bytesLogFileAppended.targetClassCode == 0x120
            assert self.bytesLogFileAppended.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAppended.targetFileName == sourceFile.fileName
            assert self.bytesLogFileAppended.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesLogFileAppended.lock()
        assert self.bytesLogFileAppended.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileAppended.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileAppended.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileAppended.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesLogFileAppended.targetFileSize == 88
        assert self.bytesLogFileAppended.targetFilePath == "data/updated.log"
        assert self.bytesLogFileAppended.targetFileName == "updated.log"
        assert self.bytesLogFileAppended.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileAppended.targetId == 43
        assert self.bytesLogFileAppended.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileAppended(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="bytes log file appended_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAppended_identity",
            description="instance of bytes log file appended event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAppended_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file appended event_identity",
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
                BytesLogFileAppended.__init_from_dict__(instance.to_dict()),
                BytesLogFileAppended.__init_from_json__(instance.to_json()),
                BytesLogFileAppended.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileAppended, FileEvent)
        assert isinstance(self.bytesLogFileAppended, FileOperationEvent)
        assert isinstance(self.bytesLogFileAppended, FileWriteEvent)
        assert isinstance(self.bytesLogFileAppended, FileAppended)
        assert isinstance(self.bytesLogFileAppended, BytesFileEvent)
        assert isinstance(self.bytesLogFileAppended, BytesFileOperationEvent)
        assert isinstance(self.bytesLogFileAppended, BytesFileWriteEvent)
        assert isinstance(self.bytesLogFileAppended, BytesFileAppended)
        assert isinstance(self.bytesLogFileAppended, LogFileEvent)
        assert isinstance(self.bytesLogFileAppended, LogFileOperationEvent)
        assert isinstance(self.bytesLogFileAppended, LogFileWriteEvent)
        assert isinstance(self.bytesLogFileAppended, LogFileAppended)
        assert isinstance(self.bytesLogFileAppended, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAppended, BytesLogFileOperationEvent)
        assert isinstance(self.bytesLogFileAppended, BytesLogFileWriteEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileAppended.set_target_from_file, self.bytesLogFileAppended.set_target_from_instance):
            self.bytesLogFileAppended.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAppended.targetBytesIsAnalyzed == True
            assert self.bytesLogFileAppended.targetBytesFormat == "png"
            assert self.bytesLogFileAppended.targetBytesIsBinary == True

            checksum = self.bytesLogFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAppended.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileAppended()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileAppended, attrName, newValue)
            assert getattr(self.bytesLogFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAppended, attrName, badValue)

            assert getattr(self.bytesLogFileAppended, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileAppended, attrName)
            assert getattr(self.bytesLogFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAppended, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAppended, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAppended.check_attributes_conformity() == False
            assert self.bytesLogFileAppended.to_dict() == {}
            assert str(self.bytesLogFileAppended) == "class not conform"

            setattr(self.bytesLogFileAppended, f"_{attrName}", goodValue)
            assert self.bytesLogFileAppended.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileAppended.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileAppended.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAppended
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

        for setTarget in (self.bytesLogFileAppended.set_target_from_file, self.bytesLogFileAppended.set_target_from_instance):
            self.bytesLogFileAppended.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAppended.targetLogIsValid == True
            assert self.bytesLogFileAppended.targetLogEntryCount == 2
            assert self.bytesLogFileAppended.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileAppended.targetLogIsValid == False
            assert self.bytesLogFileAppended.targetLogEntryCount == 2
            assert self.bytesLogFileAppended.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAppended.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileAppended()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAppended(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileAppended, attrName, newValue)
            assert getattr(self.bytesLogFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAppended, attrName, badValue)

            assert getattr(self.bytesLogFileAppended, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileAppended, attrName)
            assert getattr(self.bytesLogFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAppended, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAppended, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAppended.check_attributes_conformity() == False
            assert self.bytesLogFileAppended.to_dict() == {}
            assert str(self.bytesLogFileAppended) == "class not conform"

            setattr(self.bytesLogFileAppended, f"_{attrName}", goodValue)
            assert self.bytesLogFileAppended.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileAppended.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileAppended.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAppended
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileAppended.to_dict()
        checksum = self.bytesLogFileAppended.checksum

        assert self.bytesLogFileAppended.update("not_a_dict") == False
        assert self.bytesLogFileAppended.update({"unknownKey": 1}) == False
        assert self.bytesLogFileAppended.from_dict("not_a_dict") == False
        assert self.bytesLogFileAppended.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAppended.checksum == checksum

        with mock.patch.object(BytesFileAppended, "to_dict", return_value=False):
            assert self.bytesLogFileAppended.to_dict() == {}
        with mock.patch.object(BytesFileAppended, "from_dict", return_value=False):
            assert self.bytesLogFileAppended.from_dict(data) == False
        with mock.patch.object(BytesFileAppended, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileAppended.check_attributes_conformity() == False

        self.bytesLogFileAppended.lock()
        assert self.bytesLogFileAppended.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAppended.from_dict(data) == False
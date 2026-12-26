"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAnalyzed import *

class Test_bytesLogFileAnalyzed_u(unittest.TestCase):
    """
        testing class of the BytesLogFileAnalyzed

            attribute:
                bytesLogFileAnalyzed: class to test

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
        self.bytesLogFileAnalyzed = BytesLogFileAnalyzed(
            id=1,
            accessorName="debug_console",
            accessType="analyze",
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
            event="bytes log file analyzed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileAnalyzed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileAnalyzed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileAnalyzed, BytesLogFileAnalyzed)
        assert isinstance(self.bytesLogFileAnalyzed, BytesLogFileAccessEvent)
        assert isinstance(self.bytesLogFileAnalyzed, ClassAccessEvent)
        assert isinstance(self.bytesLogFileAnalyzed, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAnalyzed, ClassEvent)
        assert isinstance(self.bytesLogFileAnalyzed, Event)
        assert isinstance(self.bytesLogFileAnalyzed, MainClass)
        assert isinstance(self.bytesLogFileAnalyzed, Exception)

        assert self.bytesLogFileAnalyzed.id == 1
        assert self.bytesLogFileAnalyzed.accessorName == "debug_console"
        assert self.bytesLogFileAnalyzed.accessType == "analyze"
        assert self.bytesLogFileAnalyzed.targetFilePath == "data/report.log"
        assert self.bytesLogFileAnalyzed.targetFileName == "report.log"
        assert self.bytesLogFileAnalyzed.targetFileSize == 100
        assert self.bytesLogFileAnalyzed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileAnalyzed.targetId == 42
        assert self.bytesLogFileAnalyzed.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileAnalyzed.eventType == "bytesLogFileAccessEvent"
        assert self.bytesLogFileAnalyzed.event == "bytes log file analyzed"
        assert self.bytesLogFileAnalyzed.classType == "BytesLogFileAnalyzed"
        assert self.bytesLogFileAnalyzed.className == "BytesLogFileAnalyzed"
        assert self.bytesLogFileAnalyzed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileAnalyzed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "analyze"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileAccessEvent"
        assert defaultEvt.event == "bytes log file analyzed"
        assert defaultEvt.classType == "BytesLogFileAnalyzed"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileAnalyzed):
            raise defaultEvt
        with self.assertRaises(BytesLogFileAccessEvent):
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
            BytesLogFileAnalyzed(accessorName=123)
        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(accessType=123)
        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileAnalyzed.to_dict()
        createdEvent = BytesLogFileAnalyzed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileAnalyzed)
        assert isinstance(createdEvent, BytesLogFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAnalyzed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileAnalyzed.to_json()
        createdEvent = BytesLogFileAnalyzed.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileAnalyzed)
        assert isinstance(createdEvent, BytesLogFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAnalyzed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileAnalyzed.to_bytes()
        createdEvent = BytesLogFileAnalyzed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileAnalyzed)
        assert isinstance(createdEvent, BytesLogFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAnalyzed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileAnalyzed.set_target_from_file, self.bytesLogFileAnalyzed.set_target_from_instance):
            self.bytesLogFileAnalyzed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAnalyzed.targetId == 55
            assert self.bytesLogFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAnalyzed.targetClassName == "CustomFile"
            assert self.bytesLogFileAnalyzed.targetClassId == 12
            assert self.bytesLogFileAnalyzed.targetClassCode == 0x120
            assert self.bytesLogFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAnalyzed.targetFileName == sourceFile.fileName
            assert self.bytesLogFileAnalyzed.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileAnalyzed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileAnalyzed.targetId == 55
            assert self.bytesLogFileAnalyzed.targetFileSize == sourceFile.fileSize

        self.bytesLogFileAnalyzed.lock()
        assert self.bytesLogFileAnalyzed.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileAnalyzed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileAnalyzed.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileAnalyzed.update({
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
        assert self.bytesLogFileAnalyzed.targetFilePath == "data/updated.log"
        assert self.bytesLogFileAnalyzed.targetFileName == "updated.log"
        assert self.bytesLogFileAnalyzed.targetFileSize == 88
        assert self.bytesLogFileAnalyzed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileAnalyzed.targetId == 43
        assert self.bytesLogFileAnalyzed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileAnalyzed(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="bytes log file analyzed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of bytes log file analyzed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file analyzed event_identity",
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
                BytesLogFileAnalyzed.__init_from_dict__(instance.to_dict()),
                BytesLogFileAnalyzed.__init_from_json__(instance.to_json()),
                BytesLogFileAnalyzed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileAnalyzed, FileEvent)
        assert isinstance(self.bytesLogFileAnalyzed, FileAccessEvent)
        assert isinstance(self.bytesLogFileAnalyzed, BytesFileEvent)
        assert isinstance(self.bytesLogFileAnalyzed, BytesFileAccessEvent)
        assert isinstance(self.bytesLogFileAnalyzed, BytesFileAnalyzed)
        assert isinstance(self.bytesLogFileAnalyzed, LogFileEvent)
        assert isinstance(self.bytesLogFileAnalyzed, LogFileAccessEvent)
        assert isinstance(self.bytesLogFileAnalyzed, LogFileAnalyzed)
        assert isinstance(self.bytesLogFileAnalyzed, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAnalyzed, BytesLogFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileAnalyzed.set_target_from_file, self.bytesLogFileAnalyzed.set_target_from_instance):
            self.bytesLogFileAnalyzed.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAnalyzed.targetBytesIsAnalyzed == True
            assert self.bytesLogFileAnalyzed.targetBytesFormat == "png"
            assert self.bytesLogFileAnalyzed.targetBytesIsBinary == True

            checksum = self.bytesLogFileAnalyzed.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAnalyzed.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileAnalyzed()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileAnalyzed, attrName, newValue)
            assert getattr(self.bytesLogFileAnalyzed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAnalyzed, attrName, badValue)

            assert getattr(self.bytesLogFileAnalyzed, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileAnalyzed, attrName)
            assert getattr(self.bytesLogFileAnalyzed, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAnalyzed, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAnalyzed, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAnalyzed.check_attributes_conformity() == False
            assert self.bytesLogFileAnalyzed.to_dict() == {}
            assert str(self.bytesLogFileAnalyzed) == "class not conform"

            setattr(self.bytesLogFileAnalyzed, f"_{attrName}", goodValue)
            assert self.bytesLogFileAnalyzed.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileAnalyzed.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileAnalyzed.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAnalyzed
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

        for setTarget in (self.bytesLogFileAnalyzed.set_target_from_file, self.bytesLogFileAnalyzed.set_target_from_instance):
            self.bytesLogFileAnalyzed.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAnalyzed.targetLogIsValid == True
            assert self.bytesLogFileAnalyzed.targetLogEntryCount == 2
            assert self.bytesLogFileAnalyzed.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileAnalyzed.targetLogIsValid == False
            assert self.bytesLogFileAnalyzed.targetLogEntryCount == 2
            assert self.bytesLogFileAnalyzed.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileAnalyzed.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAnalyzed.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileAnalyzed()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAnalyzed(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileAnalyzed, attrName, newValue)
            assert getattr(self.bytesLogFileAnalyzed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAnalyzed, attrName, badValue)

            assert getattr(self.bytesLogFileAnalyzed, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileAnalyzed, attrName)
            assert getattr(self.bytesLogFileAnalyzed, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAnalyzed, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAnalyzed, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAnalyzed.check_attributes_conformity() == False
            assert self.bytesLogFileAnalyzed.to_dict() == {}
            assert str(self.bytesLogFileAnalyzed) == "class not conform"

            setattr(self.bytesLogFileAnalyzed, f"_{attrName}", goodValue)
            assert self.bytesLogFileAnalyzed.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileAnalyzed.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileAnalyzed.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAnalyzed
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileAnalyzed.to_dict()
        checksum = self.bytesLogFileAnalyzed.checksum

        assert self.bytesLogFileAnalyzed.update("not_a_dict") == False
        assert self.bytesLogFileAnalyzed.update({"unknownKey": 1}) == False
        assert self.bytesLogFileAnalyzed.from_dict("not_a_dict") == False
        assert self.bytesLogFileAnalyzed.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAnalyzed.checksum == checksum

        with mock.patch.object(BytesFileAnalyzed, "to_dict", return_value=False):
            assert self.bytesLogFileAnalyzed.to_dict() == {}
        with mock.patch.object(BytesFileAnalyzed, "from_dict", return_value=False):
            assert self.bytesLogFileAnalyzed.from_dict(data) == False
        with mock.patch.object(BytesFileAnalyzed, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileAnalyzed.check_attributes_conformity() == False

        self.bytesLogFileAnalyzed.lock()
        assert self.bytesLogFileAnalyzed.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAnalyzed.from_dict(data) == False
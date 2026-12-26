"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileInspected import *

class Test_bytesLogFileInspected_u(unittest.TestCase):
    """
        testing class of the BytesLogFileInspected

            attribute:
                bytesLogFileInspected: class to test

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
        self.bytesLogFileInspected = BytesLogFileInspected(
            id=1,
            accessorName="debug_console",
            accessType="inspect",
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
            event="bytes log file inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileInspected",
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
        assert isinstance(self.bytesLogFileInspected, BytesLogFileInspected)
        assert isinstance(self.bytesLogFileInspected, FileAccessEvent)
        assert isinstance(self.bytesLogFileInspected, ClassAccessEvent)
        assert isinstance(self.bytesLogFileInspected, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileInspected, ClassEvent)
        assert isinstance(self.bytesLogFileInspected, Event)
        assert isinstance(self.bytesLogFileInspected, MainClass)
        assert isinstance(self.bytesLogFileInspected, Exception)

        assert self.bytesLogFileInspected.id == 1
        assert self.bytesLogFileInspected.accessorName == "debug_console"
        assert self.bytesLogFileInspected.accessType == "inspect"
        assert self.bytesLogFileInspected.targetFilePath == "data/report.log"
        assert self.bytesLogFileInspected.targetFileName == "report.log"
        assert self.bytesLogFileInspected.targetFileSize == 100
        assert self.bytesLogFileInspected.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileInspected.targetId == 42
        assert self.bytesLogFileInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileInspected.eventType == "bytesLogFileAccessEvent"
        assert self.bytesLogFileInspected.event == "bytes log file inspected"
        assert self.bytesLogFileInspected.classType == "BytesLogFileInspected"
        assert self.bytesLogFileInspected.className == "BytesLogFileInspected"
        assert self.bytesLogFileInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesLogFileAccessEvent"
        assert defaultEvt.event == "bytes log file inspected"
        assert defaultEvt.classType == "BytesLogFileInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileInspected):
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
            BytesLogFileInspected(accessorName=123)
        with self.assertRaises(TypeError):
            BytesLogFileInspected(accessType=123)
        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileInspected.to_dict()
        createdEvent = BytesLogFileInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileInspected.to_json()
        createdEvent = BytesLogFileInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileInspected.to_bytes()
        createdEvent = BytesLogFileInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileInspected.set_target_from_file, self.bytesLogFileInspected.set_target_from_instance):
            self.bytesLogFileInspected.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInspected.targetId == 55
            assert self.bytesLogFileInspected.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInspected.targetClassName == "CustomFile"
            assert self.bytesLogFileInspected.targetClassId == 12
            assert self.bytesLogFileInspected.targetClassCode == 0x120
            assert self.bytesLogFileInspected.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInspected.targetFileName == sourceFile.fileName
            assert self.bytesLogFileInspected.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileInspected.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileInspected.targetId == 55
            assert self.bytesLogFileInspected.targetFileSize == sourceFile.fileSize

        self.bytesLogFileInspected.lock()
        assert self.bytesLogFileInspected.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileInspected.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileInspected.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileInspected.update({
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
        assert self.bytesLogFileInspected.targetFilePath == "data/updated.log"
        assert self.bytesLogFileInspected.targetFileName == "updated.log"
        assert self.bytesLogFileInspected.targetFileSize == 88
        assert self.bytesLogFileInspected.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileInspected.targetId == 43
        assert self.bytesLogFileInspected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileInspected(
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
            event="bytes log file inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of bytes log file inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file inspected event_identity",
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
                BytesLogFileInspected.__init_from_dict__(instance.to_dict()),
                BytesLogFileInspected.__init_from_json__(instance.to_json()),
                BytesLogFileInspected.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileInspected, FileEvent)
        assert isinstance(self.bytesLogFileInspected, FileAccessEvent)
        assert isinstance(self.bytesLogFileInspected, FileInspected)
        assert isinstance(self.bytesLogFileInspected, BytesFileEvent)
        assert isinstance(self.bytesLogFileInspected, BytesFileAccessEvent)
        assert isinstance(self.bytesLogFileInspected, BytesFileInspected)
        assert isinstance(self.bytesLogFileInspected, LogFileEvent)
        assert isinstance(self.bytesLogFileInspected, LogFileAccessEvent)
        assert isinstance(self.bytesLogFileInspected, LogFileInspected)
        assert isinstance(self.bytesLogFileInspected, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileInspected, BytesLogFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileInspected.set_target_from_file, self.bytesLogFileInspected.set_target_from_instance):
            self.bytesLogFileInspected.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInspected.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInspected.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInspected.targetBytesIsAnalyzed == True
            assert self.bytesLogFileInspected.targetBytesFormat == "png"
            assert self.bytesLogFileInspected.targetBytesIsBinary == True

            checksum = self.bytesLogFileInspected.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileInspected.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileInspected()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileInspected, attrName, newValue)
            assert getattr(self.bytesLogFileInspected, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileInspected, attrName, badValue)

            assert getattr(self.bytesLogFileInspected, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileInspected, attrName)
            assert getattr(self.bytesLogFileInspected, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileInspected, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileInspected, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileInspected.check_attributes_conformity() == False
            assert self.bytesLogFileInspected.to_dict() == {}
            assert str(self.bytesLogFileInspected) == "class not conform"

            setattr(self.bytesLogFileInspected, f"_{attrName}", goodValue)
            assert self.bytesLogFileInspected.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileInspected.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileInspected.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileInspected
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

        for setTarget in (self.bytesLogFileInspected.set_target_from_file, self.bytesLogFileInspected.set_target_from_instance):
            self.bytesLogFileInspected.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInspected.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInspected.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInspected.targetLogIsValid == True
            assert self.bytesLogFileInspected.targetLogEntryCount == 2
            assert self.bytesLogFileInspected.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileInspected.targetLogIsValid == False
            assert self.bytesLogFileInspected.targetLogEntryCount == 2
            assert self.bytesLogFileInspected.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileInspected.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileInspected.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileInspected()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileInspected(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileInspected, attrName, newValue)
            assert getattr(self.bytesLogFileInspected, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileInspected, attrName, badValue)

            assert getattr(self.bytesLogFileInspected, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileInspected, attrName)
            assert getattr(self.bytesLogFileInspected, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileInspected, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileInspected, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileInspected.check_attributes_conformity() == False
            assert self.bytesLogFileInspected.to_dict() == {}
            assert str(self.bytesLogFileInspected) == "class not conform"

            setattr(self.bytesLogFileInspected, f"_{attrName}", goodValue)
            assert self.bytesLogFileInspected.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileInspected.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileInspected.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileInspected
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileInspected.to_dict()
        checksum = self.bytesLogFileInspected.checksum

        assert self.bytesLogFileInspected.update("not_a_dict") == False
        assert self.bytesLogFileInspected.update({"unknownKey": 1}) == False
        assert self.bytesLogFileInspected.from_dict("not_a_dict") == False
        assert self.bytesLogFileInspected.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileInspected.checksum == checksum

        with mock.patch.object(BytesFileInspected, "to_dict", return_value=False):
            assert self.bytesLogFileInspected.to_dict() == {}
        with mock.patch.object(BytesFileInspected, "from_dict", return_value=False):
            assert self.bytesLogFileInspected.from_dict(data) == False
        with mock.patch.object(BytesFileInspected, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileInspected.check_attributes_conformity() == False

        self.bytesLogFileInspected.lock()
        assert self.bytesLogFileInspected.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileInspected.from_dict(data) == False
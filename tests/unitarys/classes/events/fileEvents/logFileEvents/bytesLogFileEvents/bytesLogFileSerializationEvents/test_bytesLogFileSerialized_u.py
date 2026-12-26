"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerialized import *

class Test_bytesLogFileSerialized_u(unittest.TestCase):
    """
        testing class of the BytesLogFileSerialized

            attribute:
                bytesLogFileSerialized: class to test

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
        self.bytesLogFileSerialized = BytesLogFileSerialized(
            id=1,
            serializationFormat="json",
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
            eventType="bytesLogFileSerialized",
            event="bytes log file serialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileSerialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileSerialized, BytesLogFileSerialized)
        assert isinstance(self.bytesLogFileSerialized, FileSerializationEvent)
        assert isinstance(self.bytesLogFileSerialized, ClassSerializationEvent)
        assert isinstance(self.bytesLogFileSerialized, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileSerialized, ClassEvent)
        assert isinstance(self.bytesLogFileSerialized, Event)
        assert isinstance(self.bytesLogFileSerialized, MainClass)
        assert isinstance(self.bytesLogFileSerialized, Exception)

        assert self.bytesLogFileSerialized.id == 1
        assert self.bytesLogFileSerialized.serializationFormat == "json"
        assert self.bytesLogFileSerialized.targetFilePath == "data/report.log"
        assert self.bytesLogFileSerialized.targetFileName == "report.log"
        assert self.bytesLogFileSerialized.targetFileSize == 100
        assert self.bytesLogFileSerialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileSerialized.targetId == 42
        assert self.bytesLogFileSerialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileSerialized.targetClassName == "TestTargetFile"
        assert self.bytesLogFileSerialized.targetClassId == 10
        assert self.bytesLogFileSerialized.targetClassCode == 0x100
        assert self.bytesLogFileSerialized.eventType == "bytesLogFileSerialized"
        assert self.bytesLogFileSerialized.event == "bytes log file serialized"
        assert self.bytesLogFileSerialized.classType == "BytesLogFileSerialized"
        assert self.bytesLogFileSerialized.className == "BytesLogFileSerialized"
        assert self.bytesLogFileSerialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileSerialized = BytesLogFileSerialized(readOnly=False)
        assert defaultFileSerialized.id == 0
        assert defaultFileSerialized.serializationFormat == "json"
        assert defaultFileSerialized.targetId == 0
        assert defaultFileSerialized.targetClassUuid == ""
        assert defaultFileSerialized.eventType == "bytesLogFileSerializationEvent"
        assert defaultFileSerialized.event == "bytes log file serialized"
        assert defaultFileSerialized.classType == "BytesLogFileSerialized"
        assert defaultFileSerialized.className == "BytesLogFileSerialized"
        assert defaultFileSerialized.isConform == True

        with self.assertRaises(BytesLogFileSerialized):
            raise defaultFileSerialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileSerialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileSerialized
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileSerialized
        with self.assertRaises(ClassEvent):
            raise defaultFileSerialized
        with self.assertRaises(Event):
            raise defaultFileSerialized

        with self.assertRaises(TypeError):
            BytesLogFileSerialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileSerialized.to_dict()
        createdEvent = BytesLogFileSerialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileSerialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileSerialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileSerialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileSerialized.to_json()
        createdEvent = BytesLogFileSerialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesLogFileSerialized.id
        assert createdEvent.serializationFormat == self.bytesLogFileSerialized.serializationFormat
        assert createdEvent.targetId == self.bytesLogFileSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileSerialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileSerialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileSerialized.to_bytes()
        createdEvent = BytesLogFileSerialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileSerialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesLogFileSerialized.id
        assert createdEvent.serializationFormat == self.bytesLogFileSerialized.serializationFormat
        assert createdEvent.targetId == self.bytesLogFileSerialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileSerialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileSerialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileSerialized.set_target_from_file, self.bytesLogFileSerialized.set_target_from_instance):
            self.bytesLogFileSerialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileSerialized.targetId == 55
            assert self.bytesLogFileSerialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileSerialized.targetClassName == "CustomFile"
            assert self.bytesLogFileSerialized.targetClassId == 12
            assert self.bytesLogFileSerialized.targetClassCode == 0x120
            assert self.bytesLogFileSerialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileSerialized.targetFileName == sourceFile.fileName
            assert self.bytesLogFileSerialized.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileSerialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileSerialized.targetId == 55
            assert self.bytesLogFileSerialized.targetFileSize == sourceFile.fileSize

        self.bytesLogFileSerialized.lock()
        assert self.bytesLogFileSerialized.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileSerialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileSerialized.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileSerialized.update({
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
        assert self.bytesLogFileSerialized.targetFilePath == "data/updated.log"
        assert self.bytesLogFileSerialized.targetFileName == "updated.log"
        assert self.bytesLogFileSerialized.targetFileSize == 88
        assert self.bytesLogFileSerialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileSerialized.targetId == 43
        assert self.bytesLogFileSerialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileSerialized(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="bytes log file serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerialized_identity",
            description="instance of bytes log file serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file serialized event_identity",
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
                BytesLogFileSerialized.__init_from_dict__(instance.to_dict()),
                BytesLogFileSerialized.__init_from_json__(instance.to_json()),
                BytesLogFileSerialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileSerialized, FileEvent)
        assert isinstance(self.bytesLogFileSerialized, FileSerializationEvent)
        assert isinstance(self.bytesLogFileSerialized, FileSerialized)
        assert isinstance(self.bytesLogFileSerialized, BytesFileEvent)
        assert isinstance(self.bytesLogFileSerialized, BytesFileSerializationEvent)
        assert isinstance(self.bytesLogFileSerialized, BytesFileSerialized)
        assert isinstance(self.bytesLogFileSerialized, LogFileEvent)
        assert isinstance(self.bytesLogFileSerialized, LogFileSerializationEvent)
        assert isinstance(self.bytesLogFileSerialized, LogFileSerialized)
        assert isinstance(self.bytesLogFileSerialized, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileSerialized, BytesLogFileSerializationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileSerialized.set_target_from_file, self.bytesLogFileSerialized.set_target_from_instance):
            self.bytesLogFileSerialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileSerialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileSerialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileSerialized.targetBytesIsAnalyzed == True
            assert self.bytesLogFileSerialized.targetBytesFormat == "png"
            assert self.bytesLogFileSerialized.targetBytesIsBinary == True

            checksum = self.bytesLogFileSerialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileSerialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileSerialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileSerialized, attrName, newValue)
            assert getattr(self.bytesLogFileSerialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileSerialized, attrName, badValue)

            assert getattr(self.bytesLogFileSerialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileSerialized, attrName)
            assert getattr(self.bytesLogFileSerialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileSerialized, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileSerialized, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileSerialized.check_attributes_conformity() == False
            assert self.bytesLogFileSerialized.to_dict() == {}
            assert str(self.bytesLogFileSerialized) == "class not conform"

            setattr(self.bytesLogFileSerialized, f"_{attrName}", goodValue)
            assert self.bytesLogFileSerialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileSerialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileSerialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileSerialized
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

        for setTarget in (self.bytesLogFileSerialized.set_target_from_file, self.bytesLogFileSerialized.set_target_from_instance):
            self.bytesLogFileSerialized.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileSerialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileSerialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileSerialized.targetLogIsValid == True
            assert self.bytesLogFileSerialized.targetLogEntryCount == 2
            assert self.bytesLogFileSerialized.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileSerialized.targetLogIsValid == False
            assert self.bytesLogFileSerialized.targetLogEntryCount == 2
            assert self.bytesLogFileSerialized.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileSerialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileSerialized.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileSerialized()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileSerialized(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileSerialized, attrName, newValue)
            assert getattr(self.bytesLogFileSerialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileSerialized, attrName, badValue)

            assert getattr(self.bytesLogFileSerialized, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileSerialized, attrName)
            assert getattr(self.bytesLogFileSerialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileSerialized, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileSerialized, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileSerialized.check_attributes_conformity() == False
            assert self.bytesLogFileSerialized.to_dict() == {}
            assert str(self.bytesLogFileSerialized) == "class not conform"

            setattr(self.bytesLogFileSerialized, f"_{attrName}", goodValue)
            assert self.bytesLogFileSerialized.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileSerialized.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileSerialized.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileSerialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileSerialized
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileSerialized.to_dict()
        checksum = self.bytesLogFileSerialized.checksum

        assert self.bytesLogFileSerialized.update("not_a_dict") == False
        assert self.bytesLogFileSerialized.update({"unknownKey": 1}) == False
        assert self.bytesLogFileSerialized.from_dict("not_a_dict") == False
        assert self.bytesLogFileSerialized.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileSerialized.checksum == checksum

        with mock.patch.object(BytesFileSerialized, "to_dict", return_value=False):
            assert self.bytesLogFileSerialized.to_dict() == {}
        with mock.patch.object(BytesFileSerialized, "from_dict", return_value=False):
            assert self.bytesLogFileSerialized.from_dict(data) == False
        with mock.patch.object(BytesFileSerialized, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileSerialized.check_attributes_conformity() == False

        self.bytesLogFileSerialized.lock()
        assert self.bytesLogFileSerialized.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileSerialized.from_dict(data) == False
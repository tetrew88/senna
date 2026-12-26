"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileDeserialized import *

class Test_bytesLogFileDeserialized_u(unittest.TestCase):
    """
        testing class of the BytesLogFileDeserialized

            attribute:
                bytesLogFileDeserialized: class to test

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
        self.bytesLogFileDeserialized = BytesLogFileDeserialized(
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
            eventType="bytesLogFileDeserialized",
            event="bytes log file deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileDeserialized, BytesLogFileDeserialized)
        assert isinstance(self.bytesLogFileDeserialized, FileSerializationEvent)
        assert isinstance(self.bytesLogFileDeserialized, ClassSerializationEvent)
        assert isinstance(self.bytesLogFileDeserialized, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDeserialized, ClassEvent)
        assert isinstance(self.bytesLogFileDeserialized, Event)
        assert isinstance(self.bytesLogFileDeserialized, MainClass)
        assert isinstance(self.bytesLogFileDeserialized, Exception)

        assert self.bytesLogFileDeserialized.id == 1
        assert self.bytesLogFileDeserialized.serializationFormat == "json"
        assert self.bytesLogFileDeserialized.targetFilePath == "data/report.log"
        assert self.bytesLogFileDeserialized.targetFileName == "report.log"
        assert self.bytesLogFileDeserialized.targetFileSize == 100
        assert self.bytesLogFileDeserialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileDeserialized.targetId == 42
        assert self.bytesLogFileDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileDeserialized.targetClassName == "TestTargetFile"
        assert self.bytesLogFileDeserialized.targetClassId == 10
        assert self.bytesLogFileDeserialized.targetClassCode == 0x100
        assert self.bytesLogFileDeserialized.eventType == "bytesLogFileDeserialized"
        assert self.bytesLogFileDeserialized.event == "bytes log file deserialized"
        assert self.bytesLogFileDeserialized.classType == "BytesLogFileDeserialized"
        assert self.bytesLogFileDeserialized.className == "BytesLogFileDeserialized"
        assert self.bytesLogFileDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDeserialized = BytesLogFileDeserialized(readOnly=False)
        assert defaultFileDeserialized.id == 0
        assert defaultFileDeserialized.serializationFormat == "json"
        assert defaultFileDeserialized.targetId == 0
        assert defaultFileDeserialized.targetClassUuid == ""
        assert defaultFileDeserialized.eventType == "bytesLogFileSerializationEvent"
        assert defaultFileDeserialized.event == "bytes log file deserialized"
        assert defaultFileDeserialized.classType == "BytesLogFileDeserialized"
        assert defaultFileDeserialized.className == "BytesLogFileDeserialized"
        assert defaultFileDeserialized.isConform == True

        with self.assertRaises(BytesLogFileDeserialized):
            raise defaultFileDeserialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFileDeserialized
        with self.assertRaises(Event):
            raise defaultFileDeserialized

        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileDeserialized.to_dict()
        createdEvent = BytesLogFileDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileDeserialized.to_json()
        createdEvent = BytesLogFileDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesLogFileDeserialized.id
        assert createdEvent.serializationFormat == self.bytesLogFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.bytesLogFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileDeserialized.to_bytes()
        createdEvent = BytesLogFileDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.bytesLogFileDeserialized.id
        assert createdEvent.serializationFormat == self.bytesLogFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.bytesLogFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileDeserialized.set_target_from_file, self.bytesLogFileDeserialized.set_target_from_instance):
            self.bytesLogFileDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDeserialized.targetId == 55
            assert self.bytesLogFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDeserialized.targetClassName == "CustomFile"
            assert self.bytesLogFileDeserialized.targetClassId == 12
            assert self.bytesLogFileDeserialized.targetClassCode == 0x120
            assert self.bytesLogFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDeserialized.targetFileName == sourceFile.fileName
            assert self.bytesLogFileDeserialized.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileDeserialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileDeserialized.targetId == 55
            assert self.bytesLogFileDeserialized.targetFileSize == sourceFile.fileSize

        self.bytesLogFileDeserialized.lock()
        assert self.bytesLogFileDeserialized.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileDeserialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileDeserialized.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileDeserialized.update({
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
        assert self.bytesLogFileDeserialized.targetFilePath == "data/updated.log"
        assert self.bytesLogFileDeserialized.targetFileName == "updated.log"
        assert self.bytesLogFileDeserialized.targetFileSize == 88
        assert self.bytesLogFileDeserialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileDeserialized.targetId == 43
        assert self.bytesLogFileDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileDeserialized(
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
            event="bytes log file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of bytes log file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file deserialized event_identity",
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
                BytesLogFileDeserialized.__init_from_dict__(instance.to_dict()),
                BytesLogFileDeserialized.__init_from_json__(instance.to_json()),
                BytesLogFileDeserialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileDeserialized, FileEvent)
        assert isinstance(self.bytesLogFileDeserialized, FileSerializationEvent)
        assert isinstance(self.bytesLogFileDeserialized, FileDeserialized)
        assert isinstance(self.bytesLogFileDeserialized, BytesFileEvent)
        assert isinstance(self.bytesLogFileDeserialized, BytesFileSerializationEvent)
        assert isinstance(self.bytesLogFileDeserialized, BytesFileDeserialized)
        assert isinstance(self.bytesLogFileDeserialized, LogFileEvent)
        assert isinstance(self.bytesLogFileDeserialized, LogFileSerializationEvent)
        assert isinstance(self.bytesLogFileDeserialized, LogFileDeserialized)
        assert isinstance(self.bytesLogFileDeserialized, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDeserialized, BytesLogFileSerializationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileDeserialized.set_target_from_file, self.bytesLogFileDeserialized.set_target_from_instance):
            self.bytesLogFileDeserialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDeserialized.targetBytesIsAnalyzed == True
            assert self.bytesLogFileDeserialized.targetBytesFormat == "png"
            assert self.bytesLogFileDeserialized.targetBytesIsBinary == True

            checksum = self.bytesLogFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDeserialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileDeserialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileDeserialized, attrName, newValue)
            assert getattr(self.bytesLogFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDeserialized, attrName, badValue)

            assert getattr(self.bytesLogFileDeserialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileDeserialized, attrName)
            assert getattr(self.bytesLogFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDeserialized.check_attributes_conformity() == False
            assert self.bytesLogFileDeserialized.to_dict() == {}
            assert str(self.bytesLogFileDeserialized) == "class not conform"

            setattr(self.bytesLogFileDeserialized, f"_{attrName}", goodValue)
            assert self.bytesLogFileDeserialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileDeserialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileDeserialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDeserialized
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

        for setTarget in (self.bytesLogFileDeserialized.set_target_from_file, self.bytesLogFileDeserialized.set_target_from_instance):
            self.bytesLogFileDeserialized.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDeserialized.targetLogIsValid == True
            assert self.bytesLogFileDeserialized.targetLogEntryCount == 2
            assert self.bytesLogFileDeserialized.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileDeserialized.targetLogIsValid == False
            assert self.bytesLogFileDeserialized.targetLogEntryCount == 2
            assert self.bytesLogFileDeserialized.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDeserialized.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileDeserialized()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileDeserialized(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileDeserialized, attrName, newValue)
            assert getattr(self.bytesLogFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDeserialized, attrName, badValue)

            assert getattr(self.bytesLogFileDeserialized, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileDeserialized, attrName)
            assert getattr(self.bytesLogFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDeserialized.check_attributes_conformity() == False
            assert self.bytesLogFileDeserialized.to_dict() == {}
            assert str(self.bytesLogFileDeserialized) == "class not conform"

            setattr(self.bytesLogFileDeserialized, f"_{attrName}", goodValue)
            assert self.bytesLogFileDeserialized.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileDeserialized.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileDeserialized.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDeserialized
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileDeserialized.to_dict()
        checksum = self.bytesLogFileDeserialized.checksum

        assert self.bytesLogFileDeserialized.update("not_a_dict") == False
        assert self.bytesLogFileDeserialized.update({"unknownKey": 1}) == False
        assert self.bytesLogFileDeserialized.from_dict("not_a_dict") == False
        assert self.bytesLogFileDeserialized.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDeserialized.checksum == checksum

        with mock.patch.object(BytesFileDeserialized, "to_dict", return_value=False):
            assert self.bytesLogFileDeserialized.to_dict() == {}
        with mock.patch.object(BytesFileDeserialized, "from_dict", return_value=False):
            assert self.bytesLogFileDeserialized.from_dict(data) == False
        with mock.patch.object(BytesFileDeserialized, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileDeserialized.check_attributes_conformity() == False

        self.bytesLogFileDeserialized.lock()
        assert self.bytesLogFileDeserialized.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDeserialized.from_dict(data) == False
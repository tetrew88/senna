"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCreated import *

class Test_bytesLogFileCreated_u(unittest.TestCase):
    """
        testing class of the BytesLogFileCreated

            attribute:
                bytesLogFileCreated: class to test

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
        self.bytesLogFileCreated = BytesLogFileCreated(
            id=1,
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
            eventType="bytesLogFileCreated",
            event="bytes log file created",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileCreated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileCreated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCreatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileCreated, BytesLogFileCreated)
        assert isinstance(self.bytesLogFileCreated, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCreated, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileCreated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileCreated, ClassEvent)
        assert isinstance(self.bytesLogFileCreated, Event)
        assert isinstance(self.bytesLogFileCreated, MainClass)
        assert isinstance(self.bytesLogFileCreated, Exception)

        assert self.bytesLogFileCreated.id == 1
        assert self.bytesLogFileCreated.targetFilePath == "data/report.log"
        assert self.bytesLogFileCreated.targetFileName == "report.log"
        assert self.bytesLogFileCreated.targetFileSize == 100
        assert self.bytesLogFileCreated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileCreated.targetId == 42
        assert self.bytesLogFileCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileCreated.targetClassName == "TestTargetFile"
        assert self.bytesLogFileCreated.targetClassId == 10
        assert self.bytesLogFileCreated.targetClassCode == 0x100
        assert self.bytesLogFileCreated.eventType == "bytesLogFileCreated"
        assert self.bytesLogFileCreated.event == "bytes log file created"
        assert self.bytesLogFileCreated.classType == "BytesLogFileCreated"
        assert self.bytesLogFileCreated.className == "BytesLogFileCreated"
        assert self.bytesLogFileCreated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCreated = BytesLogFileCreated(readOnly=False)
        assert defaultFileCreated.id == 0
        assert defaultFileCreated.targetId == 0
        assert defaultFileCreated.targetClassUuid == ""
        assert defaultFileCreated.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultFileCreated.event == "bytes log file created"
        assert defaultFileCreated.classType == "BytesLogFileCreated"
        assert defaultFileCreated.className == "BytesLogFileCreated"
        assert defaultFileCreated.isConform == True

        with self.assertRaises(BytesLogFileCreated):
            raise defaultFileCreated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCreated
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileCreated
        with self.assertRaises(ClassEvent):
            raise defaultFileCreated
        with self.assertRaises(Event):
            raise defaultFileCreated

        with self.assertRaises(TypeError):
            BytesLogFileCreated(id="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileCreated.to_dict()
        createdEvent = BytesLogFileCreated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileCreated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileCreated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileCreated.to_json()
        createdEvent = BytesLogFileCreated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileCreated.id
        assert createdEvent.targetId == self.bytesLogFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileCreated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileCreated.to_bytes()
        createdEvent = BytesLogFileCreated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileCreated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileCreated.id
        assert createdEvent.targetId == self.bytesLogFileCreated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileCreated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileCreated.set_target_from_file, self.bytesLogFileCreated.set_target_from_instance):
            self.bytesLogFileCreated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileCreated.targetId == 55
            assert self.bytesLogFileCreated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileCreated.targetClassName == "CustomFile"
            assert self.bytesLogFileCreated.targetClassId == 12
            assert self.bytesLogFileCreated.targetClassCode == 0x120
            assert self.bytesLogFileCreated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileCreated.targetFileName == sourceFile.fileName
            assert self.bytesLogFileCreated.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileCreated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileCreated.targetId == 55
            assert self.bytesLogFileCreated.targetFileSize == sourceFile.fileSize

        self.bytesLogFileCreated.lock()
        assert self.bytesLogFileCreated.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileCreated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileCreated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileCreated.update({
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
        assert self.bytesLogFileCreated.targetFilePath == "data/updated.log"
        assert self.bytesLogFileCreated.targetFileName == "updated.log"
        assert self.bytesLogFileCreated.targetFileSize == 88
        assert self.bytesLogFileCreated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileCreated.targetId == 43
        assert self.bytesLogFileCreated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileCreated(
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes log file created_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCreated_identity",
            description="instance of bytes log file created event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file created event_identity",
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
                BytesLogFileCreated.__init_from_dict__(instance.to_dict()),
                BytesLogFileCreated.__init_from_json__(instance.to_json()),
                BytesLogFileCreated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileCreated, FileEvent)
        assert isinstance(self.bytesLogFileCreated, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCreated, FileCreated)
        assert isinstance(self.bytesLogFileCreated, BytesFileEvent)
        assert isinstance(self.bytesLogFileCreated, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCreated, BytesFileCreated)
        assert isinstance(self.bytesLogFileCreated, LogFileEvent)
        assert isinstance(self.bytesLogFileCreated, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileCreated, LogFileCreated)
        assert isinstance(self.bytesLogFileCreated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileCreated, BytesLogFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileCreated.set_target_from_file, self.bytesLogFileCreated.set_target_from_instance):
            self.bytesLogFileCreated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileCreated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileCreated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileCreated.targetBytesIsAnalyzed == True
            assert self.bytesLogFileCreated.targetBytesFormat == "png"
            assert self.bytesLogFileCreated.targetBytesIsBinary == True

            checksum = self.bytesLogFileCreated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileCreated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileCreated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileCreated, attrName, newValue)
            assert getattr(self.bytesLogFileCreated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileCreated, attrName, badValue)

            assert getattr(self.bytesLogFileCreated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileCreated, attrName)
            assert getattr(self.bytesLogFileCreated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileCreated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileCreated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileCreated.check_attributes_conformity() == False
            assert self.bytesLogFileCreated.to_dict() == {}
            assert str(self.bytesLogFileCreated) == "class not conform"

            setattr(self.bytesLogFileCreated, f"_{attrName}", goodValue)
            assert self.bytesLogFileCreated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileCreated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileCreated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileCreated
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

        for setTarget in (self.bytesLogFileCreated.set_target_from_file, self.bytesLogFileCreated.set_target_from_instance):
            self.bytesLogFileCreated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileCreated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileCreated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileCreated.targetLogIsValid == True
            assert self.bytesLogFileCreated.targetLogEntryCount == 2
            assert self.bytesLogFileCreated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileCreated.targetLogIsValid == False
            assert self.bytesLogFileCreated.targetLogEntryCount == 2
            assert self.bytesLogFileCreated.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileCreated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileCreated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileCreated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileCreated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileCreated, attrName, newValue)
            assert getattr(self.bytesLogFileCreated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileCreated, attrName, badValue)

            assert getattr(self.bytesLogFileCreated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileCreated, attrName)
            assert getattr(self.bytesLogFileCreated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileCreated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileCreated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileCreated.check_attributes_conformity() == False
            assert self.bytesLogFileCreated.to_dict() == {}
            assert str(self.bytesLogFileCreated) == "class not conform"

            setattr(self.bytesLogFileCreated, f"_{attrName}", goodValue)
            assert self.bytesLogFileCreated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileCreated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileCreated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileCreated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileCreated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileCreated.to_dict()
        checksum = self.bytesLogFileCreated.checksum

        assert self.bytesLogFileCreated.update("not_a_dict") == False
        assert self.bytesLogFileCreated.update({"unknownKey": 1}) == False
        assert self.bytesLogFileCreated.from_dict("not_a_dict") == False
        assert self.bytesLogFileCreated.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileCreated.checksum == checksum

        with mock.patch.object(BytesFileCreated, "to_dict", return_value=False):
            assert self.bytesLogFileCreated.to_dict() == {}
        with mock.patch.object(BytesFileCreated, "from_dict", return_value=False):
            assert self.bytesLogFileCreated.from_dict(data) == False
        with mock.patch.object(BytesFileCreated, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileCreated.check_attributes_conformity() == False

        self.bytesLogFileCreated.lock()
        assert self.bytesLogFileCreated.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileCreated.from_dict(data) == False
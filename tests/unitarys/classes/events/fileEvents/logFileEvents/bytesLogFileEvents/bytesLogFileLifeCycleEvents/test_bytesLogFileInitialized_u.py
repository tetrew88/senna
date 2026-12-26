"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileInitialized import *

class Test_bytesLogFileInitialized_u(unittest.TestCase):
    """
        testing class of the BytesLogFileInitialized

            attribute:
                bytesLogFileInitialized: class to test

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
        self.bytesLogFileInitialized = BytesLogFileInitialized(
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
            eventType="bytesLogFileLifeCycleEvent",
            event="bytes log file initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileInitialized, BytesLogFileInitialized)
        assert isinstance(self.bytesLogFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileInitialized, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileInitialized, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileInitialized, ClassEvent)
        assert isinstance(self.bytesLogFileInitialized, Event)
        assert isinstance(self.bytesLogFileInitialized, MainClass)
        assert isinstance(self.bytesLogFileInitialized, Exception)

        assert self.bytesLogFileInitialized.id == 1
        assert self.bytesLogFileInitialized.targetFilePath == "data/report.log"
        assert self.bytesLogFileInitialized.targetFileName == "report.log"
        assert self.bytesLogFileInitialized.targetFileSize == 100
        assert self.bytesLogFileInitialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileInitialized.targetId == 42
        assert self.bytesLogFileInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileInitialized.targetClassName == "TestTargetFile"
        assert self.bytesLogFileInitialized.targetClassId == 10
        assert self.bytesLogFileInitialized.targetClassCode == 0x100
        assert self.bytesLogFileInitialized.eventType == "bytesLogFileLifeCycleEvent"
        assert self.bytesLogFileInitialized.event == "bytes log file initialized"
        assert self.bytesLogFileInitialized.classType == "BytesLogFileInitialized"
        assert self.bytesLogFileInitialized.className == "BytesLogFileInitialized"
        assert self.bytesLogFileInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileInitialized = BytesLogFileInitialized(readOnly=False)
        assert defaultFileInitialized.id == 0
        assert defaultFileInitialized.targetId == 0
        assert defaultFileInitialized.targetClassUuid == ""
        assert defaultFileInitialized.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultFileInitialized.event == "bytes log file initialized"
        assert defaultFileInitialized.classType == "BytesLogFileInitialized"
        assert defaultFileInitialized.className == "BytesLogFileInitialized"
        assert defaultFileInitialized.isConform == True

        with self.assertRaises(BytesLogFileInitialized):
            raise defaultFileInitialized
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFileInitialized
        with self.assertRaises(Event):
            raise defaultFileInitialized

        with self.assertRaises(TypeError):
            BytesLogFileInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileInitialized.to_dict()
        createdEvent = BytesLogFileInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileInitialized.to_json()
        createdEvent = BytesLogFileInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileInitialized.id
        assert createdEvent.targetId == self.bytesLogFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileInitialized.to_bytes()
        createdEvent = BytesLogFileInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileInitialized.id
        assert createdEvent.targetId == self.bytesLogFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileInitialized.set_target_from_file, self.bytesLogFileInitialized.set_target_from_instance):
            self.bytesLogFileInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInitialized.targetId == 55
            assert self.bytesLogFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInitialized.targetClassName == "CustomFile"
            assert self.bytesLogFileInitialized.targetClassId == 12
            assert self.bytesLogFileInitialized.targetClassCode == 0x120
            assert self.bytesLogFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInitialized.targetFileName == sourceFile.fileName
            assert self.bytesLogFileInitialized.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileInitialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileInitialized.targetId == 55
            assert self.bytesLogFileInitialized.targetFileSize == sourceFile.fileSize

        self.bytesLogFileInitialized.lock()
        assert self.bytesLogFileInitialized.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileInitialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileInitialized.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileInitialized.update({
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
        assert self.bytesLogFileInitialized.targetFilePath == "data/updated.log"
        assert self.bytesLogFileInitialized.targetFileName == "updated.log"
        assert self.bytesLogFileInitialized.targetFileSize == 88
        assert self.bytesLogFileInitialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileInitialized.targetId == 43
        assert self.bytesLogFileInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileInitialized(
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
            event="bytes log file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of bytes log file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file initialized event_identity",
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
                BytesLogFileInitialized.__init_from_dict__(instance.to_dict()),
                BytesLogFileInitialized.__init_from_json__(instance.to_json()),
                BytesLogFileInitialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileInitialized, FileEvent)
        assert isinstance(self.bytesLogFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileInitialized, FileInitialized)
        assert isinstance(self.bytesLogFileInitialized, BytesFileEvent)
        assert isinstance(self.bytesLogFileInitialized, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileInitialized, BytesFileInitialized)
        assert isinstance(self.bytesLogFileInitialized, LogFileEvent)
        assert isinstance(self.bytesLogFileInitialized, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileInitialized, LogFileInitialized)
        assert isinstance(self.bytesLogFileInitialized, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileInitialized, BytesLogFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileInitialized.set_target_from_file, self.bytesLogFileInitialized.set_target_from_instance):
            self.bytesLogFileInitialized.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInitialized.targetBytesIsAnalyzed == True
            assert self.bytesLogFileInitialized.targetBytesFormat == "png"
            assert self.bytesLogFileInitialized.targetBytesIsBinary == True

            checksum = self.bytesLogFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileInitialized.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileInitialized()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileInitialized, attrName, newValue)
            assert getattr(self.bytesLogFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileInitialized, attrName, badValue)

            assert getattr(self.bytesLogFileInitialized, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileInitialized, attrName)
            assert getattr(self.bytesLogFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileInitialized.check_attributes_conformity() == False
            assert self.bytesLogFileInitialized.to_dict() == {}
            assert str(self.bytesLogFileInitialized) == "class not conform"

            setattr(self.bytesLogFileInitialized, f"_{attrName}", goodValue)
            assert self.bytesLogFileInitialized.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileInitialized.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileInitialized.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileInitialized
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

        for setTarget in (self.bytesLogFileInitialized.set_target_from_file, self.bytesLogFileInitialized.set_target_from_instance):
            self.bytesLogFileInitialized.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileInitialized.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileInitialized.targetLogIsValid == True
            assert self.bytesLogFileInitialized.targetLogEntryCount == 2
            assert self.bytesLogFileInitialized.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileInitialized.targetLogIsValid == False
            assert self.bytesLogFileInitialized.targetLogEntryCount == 2
            assert self.bytesLogFileInitialized.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileInitialized.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileInitialized()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileInitialized(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileInitialized, attrName, newValue)
            assert getattr(self.bytesLogFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileInitialized, attrName, badValue)

            assert getattr(self.bytesLogFileInitialized, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileInitialized, attrName)
            assert getattr(self.bytesLogFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileInitialized.check_attributes_conformity() == False
            assert self.bytesLogFileInitialized.to_dict() == {}
            assert str(self.bytesLogFileInitialized) == "class not conform"

            setattr(self.bytesLogFileInitialized, f"_{attrName}", goodValue)
            assert self.bytesLogFileInitialized.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileInitialized.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileInitialized.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileInitialized
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileInitialized.to_dict()
        checksum = self.bytesLogFileInitialized.checksum

        assert self.bytesLogFileInitialized.update("not_a_dict") == False
        assert self.bytesLogFileInitialized.update({"unknownKey": 1}) == False
        assert self.bytesLogFileInitialized.from_dict("not_a_dict") == False
        assert self.bytesLogFileInitialized.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileInitialized.checksum == checksum

        with mock.patch.object(BytesFileInitialized, "to_dict", return_value=False):
            assert self.bytesLogFileInitialized.to_dict() == {}
        with mock.patch.object(BytesFileInitialized, "from_dict", return_value=False):
            assert self.bytesLogFileInitialized.from_dict(data) == False
        with mock.patch.object(BytesFileInitialized, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileInitialized.check_attributes_conformity() == False

        self.bytesLogFileInitialized.lock()
        assert self.bytesLogFileInitialized.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileInitialized.from_dict(data) == False
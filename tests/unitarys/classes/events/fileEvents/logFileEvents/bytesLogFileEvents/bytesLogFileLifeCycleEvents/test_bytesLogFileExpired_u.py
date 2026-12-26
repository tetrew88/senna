"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileExpired import *

class Test_bytesLogFileExpired_u(unittest.TestCase):
    """
        testing class of the BytesLogFileExpired

            attribute:
                bytesLogFileExpired: class to test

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
        self.bytesLogFileExpired = BytesLogFileExpired(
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
            eventType="bytesLogFileExpired",
            event="bytes log file expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileExpired, BytesLogFileExpired)
        assert isinstance(self.bytesLogFileExpired, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileExpired, ClassLifeCycleEvent)
        assert isinstance(self.bytesLogFileExpired, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileExpired, ClassEvent)
        assert isinstance(self.bytesLogFileExpired, Event)
        assert isinstance(self.bytesLogFileExpired, MainClass)
        assert isinstance(self.bytesLogFileExpired, Exception)

        assert self.bytesLogFileExpired.id == 1
        assert self.bytesLogFileExpired.targetFilePath == "data/report.log"
        assert self.bytesLogFileExpired.targetFileName == "report.log"
        assert self.bytesLogFileExpired.targetFileSize == 100
        assert self.bytesLogFileExpired.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileExpired.targetId == 42
        assert self.bytesLogFileExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileExpired.targetClassName == "TestTargetFile"
        assert self.bytesLogFileExpired.targetClassId == 10
        assert self.bytesLogFileExpired.targetClassCode == 0x100
        assert self.bytesLogFileExpired.eventType == "bytesLogFileExpired"
        assert self.bytesLogFileExpired.event == "bytes log file expired"
        assert self.bytesLogFileExpired.classType == "BytesLogFileExpired"
        assert self.bytesLogFileExpired.className == "BytesLogFileExpired"
        assert self.bytesLogFileExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileExpired = BytesLogFileExpired(readOnly=False)
        assert defaultFileExpired.id == 0
        assert defaultFileExpired.targetId == 0
        assert defaultFileExpired.targetClassUuid == ""
        assert defaultFileExpired.eventType == "bytesLogFileLifeCycleEvent"
        assert defaultFileExpired.event == "bytes log file expired"
        assert defaultFileExpired.classType == "BytesLogFileExpired"
        assert defaultFileExpired.className == "BytesLogFileExpired"
        assert defaultFileExpired.isConform == True

        with self.assertRaises(BytesLogFileExpired):
            raise defaultFileExpired
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassEvent):
            raise defaultFileExpired
        with self.assertRaises(Event):
            raise defaultFileExpired

        with self.assertRaises(TypeError):
            BytesLogFileExpired(id="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileExpired.to_dict()
        createdEvent = BytesLogFileExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesLogFileExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileExpired.to_json()
        createdEvent = BytesLogFileExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileExpired.id
        assert createdEvent.targetId == self.bytesLogFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileExpired.to_bytes()
        createdEvent = BytesLogFileExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesLogFileExpired.id
        assert createdEvent.targetId == self.bytesLogFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileExpired.set_target_from_file, self.bytesLogFileExpired.set_target_from_instance):
            self.bytesLogFileExpired.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileExpired.targetId == 55
            assert self.bytesLogFileExpired.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileExpired.targetClassName == "CustomFile"
            assert self.bytesLogFileExpired.targetClassId == 12
            assert self.bytesLogFileExpired.targetClassCode == 0x120
            assert self.bytesLogFileExpired.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileExpired.targetFileName == sourceFile.fileName
            assert self.bytesLogFileExpired.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileExpired.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileExpired.targetId == 55
            assert self.bytesLogFileExpired.targetFileSize == sourceFile.fileSize

        self.bytesLogFileExpired.lock()
        assert self.bytesLogFileExpired.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileExpired.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileExpired.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileExpired.update({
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
        assert self.bytesLogFileExpired.targetFilePath == "data/updated.log"
        assert self.bytesLogFileExpired.targetFileName == "updated.log"
        assert self.bytesLogFileExpired.targetFileSize == 88
        assert self.bytesLogFileExpired.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileExpired.targetId == 43
        assert self.bytesLogFileExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileExpired(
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
            event="bytes log file expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExpired_identity",
            description="instance of bytes log file expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file expired event_identity",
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
                BytesLogFileExpired.__init_from_dict__(instance.to_dict()),
                BytesLogFileExpired.__init_from_json__(instance.to_json()),
                BytesLogFileExpired.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileExpired, FileEvent)
        assert isinstance(self.bytesLogFileExpired, FileLifeCycleEvent)
        assert isinstance(self.bytesLogFileExpired, FileExpired)
        assert isinstance(self.bytesLogFileExpired, BytesFileEvent)
        assert isinstance(self.bytesLogFileExpired, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileExpired, BytesFileExpired)
        assert isinstance(self.bytesLogFileExpired, LogFileEvent)
        assert isinstance(self.bytesLogFileExpired, LogFileLifeCycleEvent)
        assert isinstance(self.bytesLogFileExpired, LogFileExpired)
        assert isinstance(self.bytesLogFileExpired, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileExpired, BytesLogFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileExpired.set_target_from_file, self.bytesLogFileExpired.set_target_from_instance):
            self.bytesLogFileExpired.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileExpired.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileExpired.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileExpired.targetBytesIsAnalyzed == True
            assert self.bytesLogFileExpired.targetBytesFormat == "png"
            assert self.bytesLogFileExpired.targetBytesIsBinary == True

            checksum = self.bytesLogFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileExpired.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileExpired()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileExpired, attrName, newValue)
            assert getattr(self.bytesLogFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileExpired, attrName, badValue)

            assert getattr(self.bytesLogFileExpired, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileExpired, attrName)
            assert getattr(self.bytesLogFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileExpired, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileExpired, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileExpired.check_attributes_conformity() == False
            assert self.bytesLogFileExpired.to_dict() == {}
            assert str(self.bytesLogFileExpired) == "class not conform"

            setattr(self.bytesLogFileExpired, f"_{attrName}", goodValue)
            assert self.bytesLogFileExpired.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileExpired.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileExpired.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileExpired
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

        for setTarget in (self.bytesLogFileExpired.set_target_from_file, self.bytesLogFileExpired.set_target_from_instance):
            self.bytesLogFileExpired.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileExpired.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileExpired.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileExpired.targetLogIsValid == True
            assert self.bytesLogFileExpired.targetLogEntryCount == 2
            assert self.bytesLogFileExpired.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileExpired.targetLogIsValid == False
            assert self.bytesLogFileExpired.targetLogEntryCount == 2
            assert self.bytesLogFileExpired.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileExpired.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileExpired()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileExpired(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileExpired, attrName, newValue)
            assert getattr(self.bytesLogFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileExpired, attrName, badValue)

            assert getattr(self.bytesLogFileExpired, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileExpired, attrName)
            assert getattr(self.bytesLogFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileExpired, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileExpired, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileExpired.check_attributes_conformity() == False
            assert self.bytesLogFileExpired.to_dict() == {}
            assert str(self.bytesLogFileExpired) == "class not conform"

            setattr(self.bytesLogFileExpired, f"_{attrName}", goodValue)
            assert self.bytesLogFileExpired.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileExpired.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileExpired.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileExpired
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileExpired.to_dict()
        checksum = self.bytesLogFileExpired.checksum

        assert self.bytesLogFileExpired.update("not_a_dict") == False
        assert self.bytesLogFileExpired.update({"unknownKey": 1}) == False
        assert self.bytesLogFileExpired.from_dict("not_a_dict") == False
        assert self.bytesLogFileExpired.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileExpired.checksum == checksum

        with mock.patch.object(BytesFileExpired, "to_dict", return_value=False):
            assert self.bytesLogFileExpired.to_dict() == {}
        with mock.patch.object(BytesFileExpired, "from_dict", return_value=False):
            assert self.bytesLogFileExpired.from_dict(data) == False
        with mock.patch.object(BytesFileExpired, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileExpired.check_attributes_conformity() == False

        self.bytesLogFileExpired.lock()
        assert self.bytesLogFileExpired.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileExpired.from_dict(data) == False
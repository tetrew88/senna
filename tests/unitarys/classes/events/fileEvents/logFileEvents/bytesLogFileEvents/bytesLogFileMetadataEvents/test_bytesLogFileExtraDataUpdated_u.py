"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileMetadataEvents.bytesLogFileExtraDataUpdated import *

class Test_bytesLogFileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the BytesLogFileExtraDataUpdated

            attribute:
                bytesLogFileExtraDataUpdated: class to test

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
        self.bytesLogFileExtraDataUpdated = BytesLogFileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="bytesLogFileMetadataEvent",
            event="bytes log file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesLogFileExtraDataUpdated)
        assert isinstance(self.bytesLogFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, ClassEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, Event)
        assert isinstance(self.bytesLogFileExtraDataUpdated, MainClass)
        assert isinstance(self.bytesLogFileExtraDataUpdated, Exception)

        assert self.bytesLogFileExtraDataUpdated.id == 1
        assert self.bytesLogFileExtraDataUpdated.metadataField == "extraData"
        assert self.bytesLogFileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.bytesLogFileExtraDataUpdated.targetFilePath == "data/report.log"
        assert self.bytesLogFileExtraDataUpdated.targetFileName == "report.log"
        assert self.bytesLogFileExtraDataUpdated.targetFileSize == 100
        assert self.bytesLogFileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileExtraDataUpdated.targetId == 42
        assert self.bytesLogFileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.bytesLogFileExtraDataUpdated.targetClassId == 10
        assert self.bytesLogFileExtraDataUpdated.targetClassCode == 0x100
        assert self.bytesLogFileExtraDataUpdated.eventType == "bytesLogFileMetadataEvent"
        assert self.bytesLogFileExtraDataUpdated.event == "bytes log file extra data updated"
        assert self.bytesLogFileExtraDataUpdated.classType == "BytesLogFileExtraDataUpdated"
        assert self.bytesLogFileExtraDataUpdated.className == "BytesLogFileExtraDataUpdated"
        assert self.bytesLogFileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesLogFileMetadataEvent"
        assert defaultEvt.event == "bytes log file extra data updated"
        assert defaultEvt.classType == "BytesLogFileExtraDataUpdated"
        assert defaultEvt.className == "BytesLogFileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileExtraDataUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileExtraDataUpdated.to_dict()
        createdEvent = BytesLogFileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesLogFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileExtraDataUpdated.to_json()
        createdEvent = BytesLogFileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesLogFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.bytesLogFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesLogFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileExtraDataUpdated.to_bytes()
        createdEvent = BytesLogFileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.bytesLogFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.bytesLogFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.bytesLogFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileExtraDataUpdated.set_target_from_file, self.bytesLogFileExtraDataUpdated.set_target_from_instance):
            self.bytesLogFileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileExtraDataUpdated.targetId == 55
            assert self.bytesLogFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.bytesLogFileExtraDataUpdated.targetClassId == 12
            assert self.bytesLogFileExtraDataUpdated.targetClassCode == 0x120
            assert self.bytesLogFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.bytesLogFileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileExtraDataUpdated.targetId == 55
            assert self.bytesLogFileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.bytesLogFileExtraDataUpdated.lock()
        assert self.bytesLogFileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileExtraDataUpdated.update({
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
        assert self.bytesLogFileExtraDataUpdated.targetFilePath == "data/updated.log"
        assert self.bytesLogFileExtraDataUpdated.targetFileName == "updated.log"
        assert self.bytesLogFileExtraDataUpdated.targetFileSize == 88
        assert self.bytesLogFileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileExtraDataUpdated.targetId == 43
        assert self.bytesLogFileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            eventType="fileMetadataEvent_identity",
            event="bytes log file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of bytes log file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file extra data updated event_identity",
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
                BytesLogFileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                BytesLogFileExtraDataUpdated.__init_from_json__(instance.to_json()),
                BytesLogFileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileExtraDataUpdated, FileEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesFileEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesFileMetadataEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesFileExtraDataUpdated)
        assert isinstance(self.bytesLogFileExtraDataUpdated, LogFileEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, LogFileMetadataEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, LogFileExtraDataUpdated)
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileExtraDataUpdated, BytesLogFileMetadataEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileExtraDataUpdated.set_target_from_file, self.bytesLogFileExtraDataUpdated.set_target_from_instance):
            self.bytesLogFileExtraDataUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileExtraDataUpdated.targetBytesIsAnalyzed == True
            assert self.bytesLogFileExtraDataUpdated.targetBytesFormat == "png"
            assert self.bytesLogFileExtraDataUpdated.targetBytesIsBinary == True

            checksum = self.bytesLogFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileExtraDataUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileExtraDataUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.bytesLogFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.bytesLogFileExtraDataUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileExtraDataUpdated, attrName)
            assert getattr(self.bytesLogFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.bytesLogFileExtraDataUpdated.to_dict() == {}
            assert str(self.bytesLogFileExtraDataUpdated) == "class not conform"

            setattr(self.bytesLogFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.bytesLogFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileExtraDataUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileExtraDataUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileExtraDataUpdated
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

        for setTarget in (self.bytesLogFileExtraDataUpdated.set_target_from_file, self.bytesLogFileExtraDataUpdated.set_target_from_instance):
            self.bytesLogFileExtraDataUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileExtraDataUpdated.targetLogIsValid == True
            assert self.bytesLogFileExtraDataUpdated.targetLogEntryCount == 2
            assert self.bytesLogFileExtraDataUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileExtraDataUpdated.targetLogIsValid == False
            assert self.bytesLogFileExtraDataUpdated.targetLogEntryCount == 2
            assert self.bytesLogFileExtraDataUpdated.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileExtraDataUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileExtraDataUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileExtraDataUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.bytesLogFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.bytesLogFileExtraDataUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileExtraDataUpdated, attrName)
            assert getattr(self.bytesLogFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.bytesLogFileExtraDataUpdated.to_dict() == {}
            assert str(self.bytesLogFileExtraDataUpdated) == "class not conform"

            setattr(self.bytesLogFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.bytesLogFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileExtraDataUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileExtraDataUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileExtraDataUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileExtraDataUpdated.to_dict()
        checksum = self.bytesLogFileExtraDataUpdated.checksum

        assert self.bytesLogFileExtraDataUpdated.update("not_a_dict") == False
        assert self.bytesLogFileExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.bytesLogFileExtraDataUpdated.from_dict("not_a_dict") == False
        assert self.bytesLogFileExtraDataUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileExtraDataUpdated.checksum == checksum

        with mock.patch.object(BytesFileExtraDataUpdated, "to_dict", return_value=False):
            assert self.bytesLogFileExtraDataUpdated.to_dict() == {}
        with mock.patch.object(BytesFileExtraDataUpdated, "from_dict", return_value=False):
            assert self.bytesLogFileExtraDataUpdated.from_dict(data) == False
        with mock.patch.object(BytesFileExtraDataUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileExtraDataUpdated.check_attributes_conformity() == False

        self.bytesLogFileExtraDataUpdated.lock()
        assert self.bytesLogFileExtraDataUpdated.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileExtraDataUpdated.from_dict(data) == False
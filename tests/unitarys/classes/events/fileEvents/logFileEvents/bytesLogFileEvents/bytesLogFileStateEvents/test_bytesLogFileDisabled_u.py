"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileDisabled import *

class Test_bytesLogFileDisabled_u(unittest.TestCase):
    """
        testing class of the BytesLogFileDisabled

            attribute:
                bytesLogFileDisabled: class to test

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
        self.bytesLogFileDisabled = BytesLogFileDisabled(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="bytesLogFileDisabled",
            event="bytes log file disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileDisabled, BytesLogFileDisabled)
        assert isinstance(self.bytesLogFileDisabled, FileStateChanged)
        assert isinstance(self.bytesLogFileDisabled, FileStateEvent)
        assert isinstance(self.bytesLogFileDisabled, ClassStateEvent)
        assert isinstance(self.bytesLogFileDisabled, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDisabled, ClassEvent)
        assert isinstance(self.bytesLogFileDisabled, Event)
        assert isinstance(self.bytesLogFileDisabled, MainClass)
        assert isinstance(self.bytesLogFileDisabled, Exception)

        assert self.bytesLogFileDisabled.id == 1
        assert self.bytesLogFileDisabled.stateName == "isActive"
        assert self.bytesLogFileDisabled.oldState == "True"
        assert self.bytesLogFileDisabled.newState == "False"
        assert self.bytesLogFileDisabled.targetFilePath == "data/report.log"
        assert self.bytesLogFileDisabled.targetFileName == "report.log"
        assert self.bytesLogFileDisabled.targetFileSize == 100
        assert self.bytesLogFileDisabled.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileDisabled.targetId == 42
        assert self.bytesLogFileDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileDisabled.targetClassName == "TestTargetFile"
        assert self.bytesLogFileDisabled.targetClassId == 10
        assert self.bytesLogFileDisabled.targetClassCode == 0x100
        assert self.bytesLogFileDisabled.eventType == "bytesLogFileDisabled"
        assert self.bytesLogFileDisabled.event == "bytes log file disabled"
        assert self.bytesLogFileDisabled.classType == "BytesLogFileDisabled"
        assert self.bytesLogFileDisabled.className == "BytesLogFileDisabled"
        assert self.bytesLogFileDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDisabled = BytesLogFileDisabled(readOnly=False)
        assert defaultFileDisabled.id == 0
        assert defaultFileDisabled.stateName == "isActive"
        assert defaultFileDisabled.oldState == "True"
        assert defaultFileDisabled.newState == "False"
        assert defaultFileDisabled.targetId == 0
        assert defaultFileDisabled.targetClassUuid == ""
        assert defaultFileDisabled.eventType == "bytesLogFileStateEvent"
        assert defaultFileDisabled.event == "bytes log file disabled"
        assert defaultFileDisabled.classType == "BytesLogFileDisabled"
        assert defaultFileDisabled.className == "BytesLogFileDisabled"
        assert defaultFileDisabled.isConform == True

        with self.assertRaises(BytesLogFileDisabled):
            raise defaultFileDisabled
        with self.assertRaises(FileStateChanged):
            raise defaultFileDisabled
        with self.assertRaises(FileStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassEvent):
            raise defaultFileDisabled
        with self.assertRaises(Event):
            raise defaultFileDisabled

        with self.assertRaises(TypeError):
            BytesLogFileDisabled(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileDisabled.to_dict()
        createdEvent = BytesLogFileDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesLogFileDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileDisabled.to_json()
        createdEvent = BytesLogFileDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesLogFileDisabled.id
        assert createdEvent.stateName == self.bytesLogFileDisabled.stateName
        assert createdEvent.oldState == self.bytesLogFileDisabled.oldState
        assert createdEvent.newState == self.bytesLogFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDisabled.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileDisabled.to_bytes()
        createdEvent = BytesLogFileDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesLogFileDisabled.id
        assert createdEvent.stateName == self.bytesLogFileDisabled.stateName
        assert createdEvent.oldState == self.bytesLogFileDisabled.oldState
        assert createdEvent.newState == self.bytesLogFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileDisabled.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileDisabled.set_target_from_file, self.bytesLogFileDisabled.set_target_from_instance):
            self.bytesLogFileDisabled.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDisabled.targetId == 55
            assert self.bytesLogFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDisabled.targetClassName == "CustomFile"
            assert self.bytesLogFileDisabled.targetClassId == 12
            assert self.bytesLogFileDisabled.targetClassCode == 0x120
            assert self.bytesLogFileDisabled.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDisabled.targetFileName == sourceFile.fileName
            assert self.bytesLogFileDisabled.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileDisabled.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileDisabled.targetId == 55
            assert self.bytesLogFileDisabled.targetFileSize == sourceFile.fileSize

        self.bytesLogFileDisabled.lock()
        assert self.bytesLogFileDisabled.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileDisabled.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileDisabled.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileDisabled.update({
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
        assert self.bytesLogFileDisabled.targetFilePath == "data/updated.log"
        assert self.bytesLogFileDisabled.targetFileName == "updated.log"
        assert self.bytesLogFileDisabled.targetFileSize == 88
        assert self.bytesLogFileDisabled.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileDisabled.targetId == 43
        assert self.bytesLogFileDisabled.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileDisabled(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="fileStateEvent_identity",
            event="bytes log file disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDisabled_identity",
            description="instance of bytes log file disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file disabled event_identity",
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
                BytesLogFileDisabled.__init_from_dict__(instance.to_dict()),
                BytesLogFileDisabled.__init_from_json__(instance.to_json()),
                BytesLogFileDisabled.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileDisabled, FileEvent)
        assert isinstance(self.bytesLogFileDisabled, FileStateEvent)
        assert isinstance(self.bytesLogFileDisabled, FileStateChanged)
        assert isinstance(self.bytesLogFileDisabled, FileDisabled)
        assert isinstance(self.bytesLogFileDisabled, BytesFileEvent)
        assert isinstance(self.bytesLogFileDisabled, BytesFileStateEvent)
        assert isinstance(self.bytesLogFileDisabled, BytesFileStateChanged)
        assert isinstance(self.bytesLogFileDisabled, BytesFileDisabled)
        assert isinstance(self.bytesLogFileDisabled, LogFileEvent)
        assert isinstance(self.bytesLogFileDisabled, LogFileStateEvent)
        assert isinstance(self.bytesLogFileDisabled, LogFileStateChanged)
        assert isinstance(self.bytesLogFileDisabled, LogFileDisabled)
        assert isinstance(self.bytesLogFileDisabled, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileDisabled, BytesLogFileStateEvent)
        assert isinstance(self.bytesLogFileDisabled, BytesLogFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileDisabled.set_target_from_file, self.bytesLogFileDisabled.set_target_from_instance):
            self.bytesLogFileDisabled.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDisabled.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDisabled.targetBytesIsAnalyzed == True
            assert self.bytesLogFileDisabled.targetBytesFormat == "png"
            assert self.bytesLogFileDisabled.targetBytesIsBinary == True

            checksum = self.bytesLogFileDisabled.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDisabled.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileDisabled()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileDisabled, attrName, newValue)
            assert getattr(self.bytesLogFileDisabled, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDisabled, attrName, badValue)

            assert getattr(self.bytesLogFileDisabled, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileDisabled, attrName)
            assert getattr(self.bytesLogFileDisabled, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDisabled, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDisabled, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDisabled.check_attributes_conformity() == False
            assert self.bytesLogFileDisabled.to_dict() == {}
            assert str(self.bytesLogFileDisabled) == "class not conform"

            setattr(self.bytesLogFileDisabled, f"_{attrName}", goodValue)
            assert self.bytesLogFileDisabled.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileDisabled.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileDisabled.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDisabled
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

        for setTarget in (self.bytesLogFileDisabled.set_target_from_file, self.bytesLogFileDisabled.set_target_from_instance):
            self.bytesLogFileDisabled.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileDisabled.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileDisabled.targetLogIsValid == True
            assert self.bytesLogFileDisabled.targetLogEntryCount == 2
            assert self.bytesLogFileDisabled.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileDisabled.targetLogIsValid == False
            assert self.bytesLogFileDisabled.targetLogEntryCount == 2
            assert self.bytesLogFileDisabled.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileDisabled.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileDisabled.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileDisabled()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileDisabled(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileDisabled, attrName, newValue)
            assert getattr(self.bytesLogFileDisabled, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileDisabled, attrName, badValue)

            assert getattr(self.bytesLogFileDisabled, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileDisabled, attrName)
            assert getattr(self.bytesLogFileDisabled, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileDisabled, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileDisabled, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileDisabled.check_attributes_conformity() == False
            assert self.bytesLogFileDisabled.to_dict() == {}
            assert str(self.bytesLogFileDisabled) == "class not conform"

            setattr(self.bytesLogFileDisabled, f"_{attrName}", goodValue)
            assert self.bytesLogFileDisabled.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileDisabled.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileDisabled.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileDisabled
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileDisabled.to_dict()
        checksum = self.bytesLogFileDisabled.checksum

        assert self.bytesLogFileDisabled.update("not_a_dict") == False
        assert self.bytesLogFileDisabled.update({"unknownKey": 1}) == False
        assert self.bytesLogFileDisabled.from_dict("not_a_dict") == False
        assert self.bytesLogFileDisabled.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDisabled.checksum == checksum

        with mock.patch.object(BytesFileDisabled, "to_dict", return_value=False):
            assert self.bytesLogFileDisabled.to_dict() == {}
        with mock.patch.object(BytesFileDisabled, "from_dict", return_value=False):
            assert self.bytesLogFileDisabled.from_dict(data) == False
        with mock.patch.object(BytesFileDisabled, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileDisabled.check_attributes_conformity() == False

        self.bytesLogFileDisabled.lock()
        assert self.bytesLogFileDisabled.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileDisabled.from_dict(data) == False
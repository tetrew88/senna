"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileActivated import *

class Test_bytesLogFileActivated_u(unittest.TestCase):
    """
        testing class of the BytesLogFileActivated

            attribute:
                bytesLogFileActivated: class to test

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
        self.bytesLogFileActivated = BytesLogFileActivated(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="bytesLogFileActivated",
            event="bytes log file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileActivated, BytesLogFileActivated)
        assert isinstance(self.bytesLogFileActivated, FileStateChanged)
        assert isinstance(self.bytesLogFileActivated, FileStateEvent)
        assert isinstance(self.bytesLogFileActivated, ClassStateEvent)
        assert isinstance(self.bytesLogFileActivated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileActivated, ClassEvent)
        assert isinstance(self.bytesLogFileActivated, Event)
        assert isinstance(self.bytesLogFileActivated, MainClass)
        assert isinstance(self.bytesLogFileActivated, Exception)

        assert self.bytesLogFileActivated.id == 1
        assert self.bytesLogFileActivated.stateName == "isActive"
        assert self.bytesLogFileActivated.oldState == "False"
        assert self.bytesLogFileActivated.newState == "True"
        assert self.bytesLogFileActivated.targetFilePath == "data/report.log"
        assert self.bytesLogFileActivated.targetFileName == "report.log"
        assert self.bytesLogFileActivated.targetFileSize == 100
        assert self.bytesLogFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileActivated.targetId == 42
        assert self.bytesLogFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileActivated.targetClassName == "TestTargetFile"
        assert self.bytesLogFileActivated.targetClassId == 10
        assert self.bytesLogFileActivated.targetClassCode == 0x100
        assert self.bytesLogFileActivated.eventType == "bytesLogFileActivated"
        assert self.bytesLogFileActivated.event == "bytes log file activated"
        assert self.bytesLogFileActivated.classType == "BytesLogFileActivated"
        assert self.bytesLogFileActivated.className == "BytesLogFileActivated"
        assert self.bytesLogFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = BytesLogFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "bytesLogFileStateEvent"
        assert defaultFileActivated.event == "bytes log file activated"
        assert defaultFileActivated.classType == "BytesLogFileActivated"
        assert defaultFileActivated.className == "BytesLogFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(BytesLogFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(BytesLogFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            BytesLogFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            BytesLogFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            BytesLogFileActivated(newState=123)
        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileActivated.to_dict()
        createdEvent = BytesLogFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileActivated)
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
        assert createdEvent.eventType == "bytesLogFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileActivated.to_json()
        createdEvent = BytesLogFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesLogFileActivated.id
        assert createdEvent.stateName == self.bytesLogFileActivated.stateName
        assert createdEvent.oldState == self.bytesLogFileActivated.oldState
        assert createdEvent.newState == self.bytesLogFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileActivated.to_bytes()
        createdEvent = BytesLogFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesLogFileActivated.id
        assert createdEvent.stateName == self.bytesLogFileActivated.stateName
        assert createdEvent.oldState == self.bytesLogFileActivated.oldState
        assert createdEvent.newState == self.bytesLogFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesLogFileActivated.set_target_from_file, self.bytesLogFileActivated.set_target_from_instance):
            self.bytesLogFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileActivated.targetId == 55
            assert self.bytesLogFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileActivated.targetClassName == "CustomFile"
            assert self.bytesLogFileActivated.targetClassId == 12
            assert self.bytesLogFileActivated.targetClassCode == 0x120
            assert self.bytesLogFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileActivated.targetFileName == sourceFile.fileName
            assert self.bytesLogFileActivated.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileActivated.targetId == 55
            assert self.bytesLogFileActivated.targetFileSize == sourceFile.fileSize

        self.bytesLogFileActivated.lock()
        assert self.bytesLogFileActivated.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileActivated.update({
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
        assert self.bytesLogFileActivated.targetFilePath == "data/updated.log"
        assert self.bytesLogFileActivated.targetFileName == "updated.log"
        assert self.bytesLogFileActivated.targetFileSize == 88
        assert self.bytesLogFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileActivated.targetId == 43
        assert self.bytesLogFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="bytes log file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of bytes log file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file activated event_identity",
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
                BytesLogFileActivated.__init_from_dict__(instance.to_dict()),
                BytesLogFileActivated.__init_from_json__(instance.to_json()),
                BytesLogFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileActivated, FileEvent)
        assert isinstance(self.bytesLogFileActivated, FileStateEvent)
        assert isinstance(self.bytesLogFileActivated, FileStateChanged)
        assert isinstance(self.bytesLogFileActivated, FileActivated)
        assert isinstance(self.bytesLogFileActivated, BytesFileEvent)
        assert isinstance(self.bytesLogFileActivated, BytesFileStateEvent)
        assert isinstance(self.bytesLogFileActivated, BytesFileStateChanged)
        assert isinstance(self.bytesLogFileActivated, BytesFileActivated)
        assert isinstance(self.bytesLogFileActivated, LogFileEvent)
        assert isinstance(self.bytesLogFileActivated, LogFileStateEvent)
        assert isinstance(self.bytesLogFileActivated, LogFileStateChanged)
        assert isinstance(self.bytesLogFileActivated, LogFileActivated)
        assert isinstance(self.bytesLogFileActivated, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileActivated, BytesLogFileStateEvent)
        assert isinstance(self.bytesLogFileActivated, BytesLogFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileActivated.set_target_from_file, self.bytesLogFileActivated.set_target_from_instance):
            self.bytesLogFileActivated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileActivated.targetBytesIsAnalyzed == True
            assert self.bytesLogFileActivated.targetBytesFormat == "png"
            assert self.bytesLogFileActivated.targetBytesIsBinary == True

            checksum = self.bytesLogFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileActivated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileActivated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileActivated, attrName, newValue)
            assert getattr(self.bytesLogFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileActivated, attrName, badValue)

            assert getattr(self.bytesLogFileActivated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileActivated, attrName)
            assert getattr(self.bytesLogFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileActivated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileActivated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileActivated.check_attributes_conformity() == False
            assert self.bytesLogFileActivated.to_dict() == {}
            assert str(self.bytesLogFileActivated) == "class not conform"

            setattr(self.bytesLogFileActivated, f"_{attrName}", goodValue)
            assert self.bytesLogFileActivated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileActivated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileActivated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileActivated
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

        for setTarget in (self.bytesLogFileActivated.set_target_from_file, self.bytesLogFileActivated.set_target_from_instance):
            self.bytesLogFileActivated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileActivated.targetLogIsValid == True
            assert self.bytesLogFileActivated.targetLogEntryCount == 2
            assert self.bytesLogFileActivated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileActivated.targetLogIsValid == False
            assert self.bytesLogFileActivated.targetLogEntryCount == 2
            assert self.bytesLogFileActivated.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileActivated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileActivated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileActivated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileActivated, attrName, newValue)
            assert getattr(self.bytesLogFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileActivated, attrName, badValue)

            assert getattr(self.bytesLogFileActivated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileActivated, attrName)
            assert getattr(self.bytesLogFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileActivated, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileActivated, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileActivated.check_attributes_conformity() == False
            assert self.bytesLogFileActivated.to_dict() == {}
            assert str(self.bytesLogFileActivated) == "class not conform"

            setattr(self.bytesLogFileActivated, f"_{attrName}", goodValue)
            assert self.bytesLogFileActivated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileActivated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileActivated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileActivated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileActivated.to_dict()
        checksum = self.bytesLogFileActivated.checksum

        assert self.bytesLogFileActivated.update("not_a_dict") == False
        assert self.bytesLogFileActivated.update({"unknownKey": 1}) == False
        assert self.bytesLogFileActivated.from_dict("not_a_dict") == False
        assert self.bytesLogFileActivated.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileActivated.checksum == checksum

        with mock.patch.object(BytesFileActivated, "to_dict", return_value=False):
            assert self.bytesLogFileActivated.to_dict() == {}
        with mock.patch.object(BytesFileActivated, "from_dict", return_value=False):
            assert self.bytesLogFileActivated.from_dict(data) == False
        with mock.patch.object(BytesFileActivated, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileActivated.check_attributes_conformity() == False

        self.bytesLogFileActivated.lock()
        assert self.bytesLogFileActivated.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileActivated.from_dict(data) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerializationEvent import *

class Test_bytesLogFileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileSerializationEvent

            attribute:
                bytesLogFileSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesLogFileSerializationEvent = BytesLogFileSerializationEvent(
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
            eventType="bytesLogFileSerializationEvent",
            event="bytes log file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileSerializationEvent, BytesLogFileSerializationEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, ClassEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, Event)
        assert isinstance(self.bytesLogFileSerializationEvent, MainClass)
        assert isinstance(self.bytesLogFileSerializationEvent, Exception)

        assert self.bytesLogFileSerializationEvent.id == 1
        assert self.bytesLogFileSerializationEvent.serializationFormat == "json"
        assert self.bytesLogFileSerializationEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileSerializationEvent.targetFileName == "report.log"
        assert self.bytesLogFileSerializationEvent.targetFileSize == 100
        assert self.bytesLogFileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileSerializationEvent.targetId == 42
        assert self.bytesLogFileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileSerializationEvent.eventType == "bytesLogFileSerializationEvent"
        assert self.bytesLogFileSerializationEvent.classType == "BytesLogFileSerializationEvent"
        assert self.bytesLogFileSerializationEvent.className == "BytesLogFileSerializationEvent"
        assert self.bytesLogFileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesLogFileSerializationEvent"
        assert defaultEvent.event == "bytes log file serialization event"
        assert defaultEvent.classType == "BytesLogFileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileSerializationEvent.to_dict()
        createdEvent = BytesLogFileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileSerializationEvent.to_json()
        createdEvent = BytesLogFileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileSerializationEvent)
        assert createdEvent.serializationFormat == self.bytesLogFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileSerializationEvent.to_bytes()
        createdEvent = BytesLogFileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileSerializationEvent)
        assert createdEvent.serializationFormat == self.bytesLogFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.bytesLogFileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.bytesLogFileSerializationEvent.serializationFormat = "bytes"
        assert self.bytesLogFileSerializationEvent.serializationFormat == "bytes"

        self.bytesLogFileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileSerializationEvent.serializationFormat = "dict"
        self.bytesLogFileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.bytesLogFileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.bytesLogFileSerializationEvent, "_serializationFormat", new=123):
            assert self.bytesLogFileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileSerializationEvent.update(updateData) == True
        assert self.bytesLogFileSerializationEvent.id == 99
        assert self.bytesLogFileSerializationEvent.serializationFormat == "bytes"
        assert self.bytesLogFileSerializationEvent.targetId == 88

        assert self.bytesLogFileSerializationEvent.update(False) == False
        assert self.bytesLogFileSerializationEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileSerializationEvent._readOnly = True
        assert self.bytesLogFileSerializationEvent.update(updateData) == False
        self.bytesLogFileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileSerializationEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.bytesLogFileSerializationEvent.from_dict(data) == True
        assert self.bytesLogFileSerializationEvent.serializationFormat == "dict"
        assert self.bytesLogFileSerializationEvent.targetId == 77

        assert self.bytesLogFileSerializationEvent.from_dict(False) == False
        assert self.bytesLogFileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileSerializationEvent._readOnly = True
        assert self.bytesLogFileSerializationEvent.from_dict(data) == False
        self.bytesLogFileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileSerializationEvent) == "class not conform"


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

        for setTarget in (self.bytesLogFileSerializationEvent.set_target_from_file, self.bytesLogFileSerializationEvent.set_target_from_instance):
            self.bytesLogFileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileSerializationEvent.targetId == 55
            assert self.bytesLogFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileSerializationEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileSerializationEvent.targetClassId == 12
            assert self.bytesLogFileSerializationEvent.targetClassCode == 0x120
            assert self.bytesLogFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileSerializationEvent.targetId == 55
            assert self.bytesLogFileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileSerializationEvent.lock()
        assert self.bytesLogFileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileSerializationEvent.update({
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
        assert self.bytesLogFileSerializationEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileSerializationEvent.targetFileName == "updated.log"
        assert self.bytesLogFileSerializationEvent.targetFileSize == 88
        assert self.bytesLogFileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileSerializationEvent.targetId == 43
        assert self.bytesLogFileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileSerializationEvent, attrName, new=badValue):
                assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False
                assert self.bytesLogFileSerializationEvent.to_dict() == {}
                assert str(self.bytesLogFileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileSerializationEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileSerializationEvent(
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
            event="bytes log file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of bytes log file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file serialization event_identity",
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
                BytesLogFileSerializationEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileSerializationEvent.__init_from_json__(instance.to_json()),
                BytesLogFileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileSerializationEvent, FileEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, BytesFileSerializationEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, LogFileSerializationEvent)
        assert isinstance(self.bytesLogFileSerializationEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileSerializationEvent.set_target_from_file, self.bytesLogFileSerializationEvent.set_target_from_instance):
            self.bytesLogFileSerializationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileSerializationEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileSerializationEvent.targetBytesFormat == "png"
            assert self.bytesLogFileSerializationEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileSerializationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileSerializationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileSerializationEvent, attrName, newValue)
            assert getattr(self.bytesLogFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileSerializationEvent, attrName, badValue)

            assert getattr(self.bytesLogFileSerializationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileSerializationEvent, attrName)
            assert getattr(self.bytesLogFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileSerializationEvent.to_dict() == {}
            assert str(self.bytesLogFileSerializationEvent) == "class not conform"

            setattr(self.bytesLogFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileSerializationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileSerializationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileSerializationEvent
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

        for setTarget in (self.bytesLogFileSerializationEvent.set_target_from_file, self.bytesLogFileSerializationEvent.set_target_from_instance):
            self.bytesLogFileSerializationEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileSerializationEvent.targetLogIsValid == True
            assert self.bytesLogFileSerializationEvent.targetLogEntryCount == 2
            assert self.bytesLogFileSerializationEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileSerializationEvent.targetLogIsValid == False
            assert self.bytesLogFileSerializationEvent.targetLogEntryCount == 2
            assert self.bytesLogFileSerializationEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileSerializationEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileSerializationEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileSerializationEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileSerializationEvent, attrName, newValue)
            assert getattr(self.bytesLogFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileSerializationEvent, attrName, badValue)

            assert getattr(self.bytesLogFileSerializationEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileSerializationEvent, attrName)
            assert getattr(self.bytesLogFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False
            assert self.bytesLogFileSerializationEvent.to_dict() == {}
            assert str(self.bytesLogFileSerializationEvent) == "class not conform"

            setattr(self.bytesLogFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileSerializationEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileSerializationEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileSerializationEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileSerializationEvent.to_dict()
        checksum = self.bytesLogFileSerializationEvent.checksum

        assert self.bytesLogFileSerializationEvent.update("not_a_dict") == False
        assert self.bytesLogFileSerializationEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileSerializationEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileSerializationEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileSerializationEvent.checksum == checksum

        with mock.patch.object(BytesFileSerializationEvent, "to_dict", return_value=False):
            assert self.bytesLogFileSerializationEvent.to_dict() == {}
        with mock.patch.object(BytesFileSerializationEvent, "from_dict", return_value=False):
            assert self.bytesLogFileSerializationEvent.from_dict(data) == False
        with mock.patch.object(BytesFileSerializationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileSerializationEvent.check_attributes_conformity() == False

        self.bytesLogFileSerializationEvent.lock()
        assert self.bytesLogFileSerializationEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileSerializationEvent.from_dict(data) == False
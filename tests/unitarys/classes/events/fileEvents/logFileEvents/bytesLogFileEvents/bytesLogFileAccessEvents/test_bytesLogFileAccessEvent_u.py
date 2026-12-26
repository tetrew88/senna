"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileAccessEvent import *

class Test_bytesLogFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileAccessEvent

            attribute:
                bytesLogFileAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.bytesLogFileAccessEvent = BytesLogFileAccessEvent(
            id=1,
            accessorName="audit_service",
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
            event="bytes log file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileAccessEvent, BytesLogFileAccessEvent)
        assert isinstance(self.bytesLogFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.bytesLogFileAccessEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileAccessEvent, ClassEvent)
        assert isinstance(self.bytesLogFileAccessEvent, Event)
        assert isinstance(self.bytesLogFileAccessEvent, MainClass)
        assert isinstance(self.bytesLogFileAccessEvent, Exception)

        assert self.bytesLogFileAccessEvent.id == 1
        assert self.bytesLogFileAccessEvent.accessorName == "audit_service"
        assert self.bytesLogFileAccessEvent.accessType == "inspect"
        assert self.bytesLogFileAccessEvent.targetFilePath == "data/report.log"
        assert self.bytesLogFileAccessEvent.targetFileName == "report.log"
        assert self.bytesLogFileAccessEvent.targetFileSize == 100
        assert self.bytesLogFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileAccessEvent.targetId == 42
        assert self.bytesLogFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesLogFileAccessEvent.eventType == "bytesLogFileAccessEvent"
        assert self.bytesLogFileAccessEvent.classType == "BytesLogFileAccessEvent"
        assert self.bytesLogFileAccessEvent.className == "BytesLogFileAccessEvent"
        assert self.bytesLogFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesLogFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesLogFileAccessEvent"
        assert defaultEvent.event == "bytes log file access event"
        assert defaultEvent.classType == "BytesLogFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesLogFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileAccessEvent.to_dict()
        createdEvent = BytesLogFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesLogFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesLogFileAccessEvent.to_json()
        createdEvent = BytesLogFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesLogFileAccessEvent)
        assert createdEvent.accessorName == self.bytesLogFileAccessEvent.accessorName
        assert createdEvent.accessType == self.bytesLogFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesLogFileAccessEvent.to_bytes()
        createdEvent = BytesLogFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesLogFileAccessEvent)
        assert createdEvent.accessorName == self.bytesLogFileAccessEvent.accessorName
        assert createdEvent.accessType == self.bytesLogFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesLogFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.bytesLogFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.bytesLogFileAccessEvent.accessorName = "monitor_node"
        assert self.bytesLogFileAccessEvent.accessorName == "monitor_node"

        self.bytesLogFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileAccessEvent.accessorName = "blocked"
        self.bytesLogFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.bytesLogFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.bytesLogFileAccessEvent.accessType = "verify"
        assert self.bytesLogFileAccessEvent.accessType == "verify"

        self.bytesLogFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesLogFileAccessEvent.accessType = "blocked"
        self.bytesLogFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesLogFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.bytesLogFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.bytesLogFileAccessEvent, "_accessorName", new=123):
            assert self.bytesLogFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.bytesLogFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.bytesLogFileAccessEvent, "_accessType", new=123):
            assert self.bytesLogFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesLogFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.bytesLogFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesLogFileAccessEvent.update(updateData) == True
        assert self.bytesLogFileAccessEvent.id == 99
        assert self.bytesLogFileAccessEvent.accessorName == "security_daemon"
        assert self.bytesLogFileAccessEvent.accessType == "verify"
        assert self.bytesLogFileAccessEvent.targetId == 88

        assert self.bytesLogFileAccessEvent.update(False) == False
        assert self.bytesLogFileAccessEvent.update({"unknownOnly": 123}) == False

        self.bytesLogFileAccessEvent._readOnly = True
        assert self.bytesLogFileAccessEvent.update(updateData) == False
        self.bytesLogFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesLogFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesLogFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesLogFileAccessEvent, 'check_conformity', return_value=False):
            assert self.bytesLogFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesLogFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.bytesLogFileAccessEvent.from_dict(data) == True
        assert self.bytesLogFileAccessEvent.accessorName == "cli_inspector"
        assert self.bytesLogFileAccessEvent.accessType == "read"

        assert self.bytesLogFileAccessEvent.from_dict(False) == False
        assert self.bytesLogFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.bytesLogFileAccessEvent._readOnly = True
        assert self.bytesLogFileAccessEvent.from_dict(data) == False
        self.bytesLogFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesLogFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesLogFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.bytesLogFileAccessEvent) == "class not conform"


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

        for setTarget in (self.bytesLogFileAccessEvent.set_target_from_file, self.bytesLogFileAccessEvent.set_target_from_instance):
            self.bytesLogFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAccessEvent.targetId == 55
            assert self.bytesLogFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAccessEvent.targetClassName == "CustomFile"
            assert self.bytesLogFileAccessEvent.targetClassId == 12
            assert self.bytesLogFileAccessEvent.targetClassCode == 0x120
            assert self.bytesLogFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.bytesLogFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesLogFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesLogFileAccessEvent.targetId == 55
            assert self.bytesLogFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileAccessEvent.lock()
        assert self.bytesLogFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.bytesLogFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesLogFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesLogFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesLogFileAccessEvent.update({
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
        assert self.bytesLogFileAccessEvent.targetFilePath == "data/updated.log"
        assert self.bytesLogFileAccessEvent.targetFileName == "updated.log"
        assert self.bytesLogFileAccessEvent.targetFileSize == 88
        assert self.bytesLogFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesLogFileAccessEvent.targetId == 43
        assert self.bytesLogFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesLogFileAccessEvent, attrName, new=badValue):
                assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False
                assert self.bytesLogFileAccessEvent.to_dict() == {}
                assert str(self.bytesLogFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesLogFileAccessEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesLogFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            event="bytes log file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of bytes log file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes log file access event_identity",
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
                BytesLogFileAccessEvent.__init_from_dict__(instance.to_dict()),
                BytesLogFileAccessEvent.__init_from_json__(instance.to_json()),
                BytesLogFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesLogFileAccessEvent, FileEvent)
        assert isinstance(self.bytesLogFileAccessEvent, FileAccessEvent)
        assert isinstance(self.bytesLogFileAccessEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileAccessEvent, BytesFileAccessEvent)
        assert isinstance(self.bytesLogFileAccessEvent, LogFileEvent)
        assert isinstance(self.bytesLogFileAccessEvent, LogFileAccessEvent)
        assert isinstance(self.bytesLogFileAccessEvent, BytesLogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileAccessEvent.set_target_from_file, self.bytesLogFileAccessEvent.set_target_from_instance):
            self.bytesLogFileAccessEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAccessEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileAccessEvent.targetBytesFormat == "png"
            assert self.bytesLogFileAccessEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAccessEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileAccessEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileAccessEvent, attrName, newValue)
            assert getattr(self.bytesLogFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAccessEvent, attrName, badValue)

            assert getattr(self.bytesLogFileAccessEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileAccessEvent, attrName)
            assert getattr(self.bytesLogFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False
            assert self.bytesLogFileAccessEvent.to_dict() == {}
            assert str(self.bytesLogFileAccessEvent) == "class not conform"

            setattr(self.bytesLogFileAccessEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileAccessEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileAccessEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAccessEvent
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

        for setTarget in (self.bytesLogFileAccessEvent.set_target_from_file, self.bytesLogFileAccessEvent.set_target_from_instance):
            self.bytesLogFileAccessEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileAccessEvent.targetLogIsValid == True
            assert self.bytesLogFileAccessEvent.targetLogEntryCount == 2
            assert self.bytesLogFileAccessEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileAccessEvent.targetLogIsValid == False
            assert self.bytesLogFileAccessEvent.targetLogEntryCount == 2
            assert self.bytesLogFileAccessEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileAccessEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileAccessEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileAccessEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileAccessEvent, attrName, newValue)
            assert getattr(self.bytesLogFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileAccessEvent, attrName, badValue)

            assert getattr(self.bytesLogFileAccessEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileAccessEvent, attrName)
            assert getattr(self.bytesLogFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False
            assert self.bytesLogFileAccessEvent.to_dict() == {}
            assert str(self.bytesLogFileAccessEvent) == "class not conform"

            setattr(self.bytesLogFileAccessEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileAccessEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileAccessEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileAccessEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileAccessEvent.to_dict()
        checksum = self.bytesLogFileAccessEvent.checksum

        assert self.bytesLogFileAccessEvent.update("not_a_dict") == False
        assert self.bytesLogFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileAccessEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileAccessEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAccessEvent.checksum == checksum

        with mock.patch.object(BytesFileAccessEvent, "to_dict", return_value=False):
            assert self.bytesLogFileAccessEvent.to_dict() == {}
        with mock.patch.object(BytesFileAccessEvent, "from_dict", return_value=False):
            assert self.bytesLogFileAccessEvent.from_dict(data) == False
        with mock.patch.object(BytesFileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileAccessEvent.check_attributes_conformity() == False

        self.bytesLogFileAccessEvent.lock()
        assert self.bytesLogFileAccessEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileAccessEvent.from_dict(data) == False
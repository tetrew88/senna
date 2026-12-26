"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAccessEvent import *

class Test_bytesFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileAccessEvent

            attribute:
                bytesFileAccessEvent: class to test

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
        self.bytesFileAccessEvent = BytesFileAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/report.bin",
            targetFileName="report.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileAccessEvent",
            event="bytes file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileAccessEvent",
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
        assert isinstance(self.bytesFileAccessEvent, BytesFileAccessEvent)
        assert isinstance(self.bytesFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.bytesFileAccessEvent, BytesFileEvent)
        assert isinstance(self.bytesFileAccessEvent, ClassEvent)
        assert isinstance(self.bytesFileAccessEvent, Event)
        assert isinstance(self.bytesFileAccessEvent, MainClass)
        assert isinstance(self.bytesFileAccessEvent, Exception)

        assert self.bytesFileAccessEvent.id == 1
        assert self.bytesFileAccessEvent.accessorName == "audit_service"
        assert self.bytesFileAccessEvent.accessType == "inspect"
        assert self.bytesFileAccessEvent.targetFilePath == "data/report.bin"
        assert self.bytesFileAccessEvent.targetFileName == "report.bin"
        assert self.bytesFileAccessEvent.targetFileSize == 100
        assert self.bytesFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileAccessEvent.targetId == 42
        assert self.bytesFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileAccessEvent.eventType == "bytesFileAccessEvent"
        assert self.bytesFileAccessEvent.classType == "BytesFileAccessEvent"
        assert self.bytesFileAccessEvent.className == "BytesFileAccessEvent"
        assert self.bytesFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesFileAccessEvent"
        assert defaultEvent.event == "bytes file access event"
        assert defaultEvent.classType == "BytesFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(BytesFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileAccessEvent.to_dict()
        createdEvent = BytesFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileAccessEvent.to_json()
        createdEvent = BytesFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileAccessEvent)
        assert createdEvent.accessorName == self.bytesFileAccessEvent.accessorName
        assert createdEvent.accessType == self.bytesFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileAccessEvent.to_bytes()
        createdEvent = BytesFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileAccessEvent)
        assert createdEvent.accessorName == self.bytesFileAccessEvent.accessorName
        assert createdEvent.accessType == self.bytesFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.bytesFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.bytesFileAccessEvent.accessorName = "monitor_node"
        assert self.bytesFileAccessEvent.accessorName == "monitor_node"

        self.bytesFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileAccessEvent.accessorName = "blocked"
        self.bytesFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.bytesFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.bytesFileAccessEvent.accessType = "verify"
        assert self.bytesFileAccessEvent.accessType == "verify"

        self.bytesFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileAccessEvent.accessType = "blocked"
        self.bytesFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.bytesFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.bytesFileAccessEvent, "_accessorName", new=123):
            assert self.bytesFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.bytesFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.bytesFileAccessEvent, "_accessType", new=123):
            assert self.bytesFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.bytesFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.bytesFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileAccessEvent.update(updateData) == True
        assert self.bytesFileAccessEvent.id == 99
        assert self.bytesFileAccessEvent.accessorName == "security_daemon"
        assert self.bytesFileAccessEvent.accessType == "verify"
        assert self.bytesFileAccessEvent.targetId == 88

        assert self.bytesFileAccessEvent.update(False) == False
        assert self.bytesFileAccessEvent.update({"unknownOnly": 123}) == False

        self.bytesFileAccessEvent._readOnly = True
        assert self.bytesFileAccessEvent.update(updateData) == False
        self.bytesFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileAccessEvent, 'check_conformity', return_value=False):
            assert self.bytesFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.bytesFileAccessEvent.from_dict(data) == True
        assert self.bytesFileAccessEvent.accessorName == "cli_inspector"
        assert self.bytesFileAccessEvent.accessType == "read"

        assert self.bytesFileAccessEvent.from_dict(False) == False
        assert self.bytesFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileAccessEvent._readOnly = True
        assert self.bytesFileAccessEvent.from_dict(data) == False
        self.bytesFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.bytesFileAccessEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileAccessEvent.set_target_from_file, self.bytesFileAccessEvent.set_target_from_instance):
            self.bytesFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAccessEvent.targetId == 55
            assert self.bytesFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAccessEvent.targetClassName == "CustomFile"
            assert self.bytesFileAccessEvent.targetClassId == 12
            assert self.bytesFileAccessEvent.targetClassCode == 0x120
            assert self.bytesFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.bytesFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileAccessEvent.targetId == 55
            assert self.bytesFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.bytesFileAccessEvent.lock()
        assert self.bytesFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.bytesFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileAccessEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileAccessEvent.targetFilePath == "data/updated.bin"
        assert self.bytesFileAccessEvent.targetFileName == "updated.bin"
        assert self.bytesFileAccessEvent.targetFileSize == 88
        assert self.bytesFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileAccessEvent.targetId == 43
        assert self.bytesFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileAccessEvent, attrName, new=badValue):
                assert self.bytesFileAccessEvent.check_attributes_conformity() == False
                assert self.bytesFileAccessEvent.to_dict() == {}
                assert str(self.bytesFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileAccessEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of bytes file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file access event_identity",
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
                BytesFileAccessEvent.__init_from_dict__(instance.to_dict()),
                BytesFileAccessEvent.__init_from_json__(instance.to_json()),
                BytesFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileAccessEvent, FileEvent)
        assert isinstance(self.bytesFileAccessEvent, FileAccessEvent)
        assert isinstance(self.bytesFileAccessEvent, BytesFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileAccessEvent.set_target_from_file, self.bytesFileAccessEvent.set_target_from_instance):
            self.bytesFileAccessEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileAccessEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileAccessEvent.targetBytesFormat == "png"
            assert self.bytesFileAccessEvent.targetBytesIsBinary == True

            checksum = self.bytesFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileAccessEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileAccessEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileAccessEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileAccessEvent, attrName, newValue)
            assert getattr(self.bytesFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileAccessEvent, attrName, badValue)

            assert getattr(self.bytesFileAccessEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileAccessEvent, attrName)
            assert getattr(self.bytesFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileAccessEvent.check_attributes_conformity() == False
            assert self.bytesFileAccessEvent.to_dict() == {}
            assert str(self.bytesFileAccessEvent) == "class not conform"

            setattr(self.bytesFileAccessEvent, f"_{attrName}", goodValue)
            assert self.bytesFileAccessEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileAccessEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileAccessEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileAccessEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileAccessEvent.to_dict()
        checksum = self.bytesFileAccessEvent.checksum

        assert self.bytesFileAccessEvent.update("not_a_dict") == False
        assert self.bytesFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileAccessEvent.from_dict("not_a_dict") == False
        assert self.bytesFileAccessEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAccessEvent.checksum == checksum

        with mock.patch.object(FileAccessEvent, "to_dict", return_value=False):
            assert self.bytesFileAccessEvent.to_dict() == {}
        with mock.patch.object(FileAccessEvent, "from_dict", return_value=False):
            assert self.bytesFileAccessEvent.from_dict(data) == False
        with mock.patch.object(FileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileAccessEvent.check_attributes_conformity() == False

        self.bytesFileAccessEvent.lock()
        assert self.bytesFileAccessEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileAccessEvent.from_dict(data) == False

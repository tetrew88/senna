"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAccessEvent import *

class Test_bytesConfigFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileAccessEvent

            attribute:
                bytesConfigFileAccessEvent: class to test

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
        self.bytesConfigFileAccessEvent = BytesConfigFileAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileAccessEvent",
            event="bytes config file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileAccessEvent",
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
        assert isinstance(self.bytesConfigFileAccessEvent, BytesConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, Event)
        assert isinstance(self.bytesConfigFileAccessEvent, MainClass)
        assert isinstance(self.bytesConfigFileAccessEvent, Exception)

        assert self.bytesConfigFileAccessEvent.id == 1
        assert self.bytesConfigFileAccessEvent.accessorName == "audit_service"
        assert self.bytesConfigFileAccessEvent.accessType == "inspect"
        assert self.bytesConfigFileAccessEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileAccessEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileAccessEvent.targetFileSize == 100
        assert self.bytesConfigFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileAccessEvent.targetId == 42
        assert self.bytesConfigFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileAccessEvent.eventType == "bytesConfigFileAccessEvent"
        assert self.bytesConfigFileAccessEvent.classType == "BytesConfigFileAccessEvent"
        assert self.bytesConfigFileAccessEvent.className == "BytesConfigFileAccessEvent"
        assert self.bytesConfigFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesConfigFileAccessEvent"
        assert defaultEvent.event == "bytes config file access event"
        assert defaultEvent.classType == "BytesConfigFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileAccessEvent.to_dict()
        createdEvent = BytesConfigFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileAccessEvent.to_json()
        createdEvent = BytesConfigFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert createdEvent.accessorName == self.bytesConfigFileAccessEvent.accessorName
        assert createdEvent.accessType == self.bytesConfigFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileAccessEvent.to_bytes()
        createdEvent = BytesConfigFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert createdEvent.accessorName == self.bytesConfigFileAccessEvent.accessorName
        assert createdEvent.accessType == self.bytesConfigFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.bytesConfigFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.bytesConfigFileAccessEvent.accessorName = "monitor_node"
        assert self.bytesConfigFileAccessEvent.accessorName == "monitor_node"

        self.bytesConfigFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileAccessEvent.accessorName = "blocked"
        self.bytesConfigFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.bytesConfigFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.bytesConfigFileAccessEvent.accessType = "verify"
        assert self.bytesConfigFileAccessEvent.accessType == "verify"

        self.bytesConfigFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileAccessEvent.accessType = "blocked"
        self.bytesConfigFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.bytesConfigFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.bytesConfigFileAccessEvent, "_accessorName", new=123):
            assert self.bytesConfigFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.bytesConfigFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.bytesConfigFileAccessEvent, "_accessType", new=123):
            assert self.bytesConfigFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileAccessEvent.update(updateData) == True
        assert self.bytesConfigFileAccessEvent.id == 99
        assert self.bytesConfigFileAccessEvent.accessorName == "security_daemon"
        assert self.bytesConfigFileAccessEvent.accessType == "verify"
        assert self.bytesConfigFileAccessEvent.targetId == 88

        assert self.bytesConfigFileAccessEvent.update(False) == False
        assert self.bytesConfigFileAccessEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileAccessEvent._readOnly = True
        assert self.bytesConfigFileAccessEvent.update(updateData) == False
        self.bytesConfigFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileAccessEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.bytesConfigFileAccessEvent.from_dict(data) == True
        assert self.bytesConfigFileAccessEvent.accessorName == "cli_inspector"
        assert self.bytesConfigFileAccessEvent.accessType == "read"

        assert self.bytesConfigFileAccessEvent.from_dict(False) == False
        assert self.bytesConfigFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileAccessEvent._readOnly = True
        assert self.bytesConfigFileAccessEvent.from_dict(data) == False
        self.bytesConfigFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileAccessEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesConfigFileAccessEvent.set_target_from_file, self.bytesConfigFileAccessEvent.set_target_from_instance):
            self.bytesConfigFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAccessEvent.targetId == 55
            assert self.bytesConfigFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAccessEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileAccessEvent.targetClassId == 12
            assert self.bytesConfigFileAccessEvent.targetClassCode == 0x120
            assert self.bytesConfigFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileAccessEvent.targetId == 55
            assert self.bytesConfigFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileAccessEvent.lock()
        assert self.bytesConfigFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileAccessEvent.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileAccessEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileAccessEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileAccessEvent.targetFileSize == 88
        assert self.bytesConfigFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileAccessEvent.targetId == 43
        assert self.bytesConfigFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileAccessEvent, attrName, new=badValue):
                assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileAccessEvent.to_dict() == {}
                assert str(self.bytesConfigFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileAccessEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="bytes config file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of bytes config file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file access event_identity",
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
                BytesConfigFileAccessEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileAccessEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileAccessEvent, FileEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, FileAccessEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, BytesFileAccessEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, ConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileAccessEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileAccessEvent.set_target_from_file, self.bytesConfigFileAccessEvent.set_target_from_instance):
            self.bytesConfigFileAccessEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAccessEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileAccessEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileAccessEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileAccessEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileAccessEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileAccessEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileAccessEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileAccessEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileAccessEvent, attrName)
            assert getattr(self.bytesConfigFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileAccessEvent.to_dict() == {}
            assert str(self.bytesConfigFileAccessEvent) == "class not conform"

            setattr(self.bytesConfigFileAccessEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileAccessEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileAccessEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileAccessEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileAccessEvent.set_target_from_file, self.bytesConfigFileAccessEvent.set_target_from_instance):
            self.bytesConfigFileAccessEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAccessEvent.targetConfigIsValid == True
            assert self.bytesConfigFileAccessEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileAccessEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileAccessEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileAccessEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAccessEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileAccessEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileAccessEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileAccessEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileAccessEvent, attrName)
            assert getattr(self.bytesConfigFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileAccessEvent.to_dict() == {}
            assert str(self.bytesConfigFileAccessEvent) == "class not conform"

            setattr(self.bytesConfigFileAccessEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileAccessEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileAccessEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileAccessEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileAccessEvent.to_dict()
        checksum = self.bytesConfigFileAccessEvent.checksum

        assert self.bytesConfigFileAccessEvent.update("not_a_dict") == False
        assert self.bytesConfigFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileAccessEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileAccessEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileAccessEvent.checksum == checksum

        with mock.patch.object(BytesFileAccessEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileAccessEvent.to_dict() == {}
        with mock.patch.object(BytesFileAccessEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileAccessEvent.from_dict(data) == False
        with mock.patch.object(BytesFileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileAccessEvent.check_attributes_conformity() == False

        self.bytesConfigFileAccessEvent.lock()
        assert self.bytesConfigFileAccessEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileAccessEvent.from_dict(data) == False
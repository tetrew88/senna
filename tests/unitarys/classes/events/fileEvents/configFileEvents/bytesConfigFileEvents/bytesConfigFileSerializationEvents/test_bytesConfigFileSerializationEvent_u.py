"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerializationEvent import *

class Test_bytesConfigFileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileSerializationEvent

            attribute:
                bytesConfigFileSerializationEvent: class to test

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
        self.bytesConfigFileSerializationEvent = BytesConfigFileSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="bytesConfigFileSerializationEvent",
            event="bytes config file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileSerializationEvent",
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
        assert isinstance(self.bytesConfigFileSerializationEvent, BytesConfigFileSerializationEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, Event)
        assert isinstance(self.bytesConfigFileSerializationEvent, MainClass)
        assert isinstance(self.bytesConfigFileSerializationEvent, Exception)

        assert self.bytesConfigFileSerializationEvent.id == 1
        assert self.bytesConfigFileSerializationEvent.serializationFormat == "json"
        assert self.bytesConfigFileSerializationEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileSerializationEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileSerializationEvent.targetFileSize == 100
        assert self.bytesConfigFileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileSerializationEvent.targetId == 42
        assert self.bytesConfigFileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileSerializationEvent.eventType == "bytesConfigFileSerializationEvent"
        assert self.bytesConfigFileSerializationEvent.classType == "BytesConfigFileSerializationEvent"
        assert self.bytesConfigFileSerializationEvent.className == "BytesConfigFileSerializationEvent"
        assert self.bytesConfigFileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesConfigFileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesConfigFileSerializationEvent"
        assert defaultEvent.event == "bytes config file serialization event"
        assert defaultEvent.classType == "BytesConfigFileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesConfigFileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileSerializationEvent.to_dict()
        createdEvent = BytesConfigFileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileSerializationEvent.to_json()
        createdEvent = BytesConfigFileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileSerializationEvent)
        assert createdEvent.serializationFormat == self.bytesConfigFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileSerializationEvent.to_bytes()
        createdEvent = BytesConfigFileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileSerializationEvent)
        assert createdEvent.serializationFormat == self.bytesConfigFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.bytesConfigFileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.bytesConfigFileSerializationEvent.serializationFormat = "bytes"
        assert self.bytesConfigFileSerializationEvent.serializationFormat == "bytes"

        self.bytesConfigFileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileSerializationEvent.serializationFormat = "dict"
        self.bytesConfigFileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.bytesConfigFileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.bytesConfigFileSerializationEvent, "_serializationFormat", new=123):
            assert self.bytesConfigFileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileSerializationEvent.update(updateData) == True
        assert self.bytesConfigFileSerializationEvent.id == 99
        assert self.bytesConfigFileSerializationEvent.serializationFormat == "bytes"
        assert self.bytesConfigFileSerializationEvent.targetId == 88

        assert self.bytesConfigFileSerializationEvent.update(False) == False
        assert self.bytesConfigFileSerializationEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileSerializationEvent._readOnly = True
        assert self.bytesConfigFileSerializationEvent.update(updateData) == False
        self.bytesConfigFileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileSerializationEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.bytesConfigFileSerializationEvent.from_dict(data) == True
        assert self.bytesConfigFileSerializationEvent.serializationFormat == "dict"
        assert self.bytesConfigFileSerializationEvent.targetId == 77

        assert self.bytesConfigFileSerializationEvent.from_dict(False) == False
        assert self.bytesConfigFileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileSerializationEvent._readOnly = True
        assert self.bytesConfigFileSerializationEvent.from_dict(data) == False
        self.bytesConfigFileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileSerializationEvent) == "class not conform"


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

        for setTarget in (self.bytesConfigFileSerializationEvent.set_target_from_file, self.bytesConfigFileSerializationEvent.set_target_from_instance):
            self.bytesConfigFileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileSerializationEvent.targetId == 55
            assert self.bytesConfigFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileSerializationEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileSerializationEvent.targetClassId == 12
            assert self.bytesConfigFileSerializationEvent.targetClassCode == 0x120
            assert self.bytesConfigFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileSerializationEvent.targetId == 55
            assert self.bytesConfigFileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileSerializationEvent.lock()
        assert self.bytesConfigFileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileSerializationEvent.update({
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
        assert self.bytesConfigFileSerializationEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileSerializationEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileSerializationEvent.targetFileSize == 88
        assert self.bytesConfigFileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileSerializationEvent.targetId == 43
        assert self.bytesConfigFileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileSerializationEvent, attrName, new=badValue):
                assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileSerializationEvent.to_dict() == {}
                assert str(self.bytesConfigFileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileSerializationEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileSerializationEvent(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="bytes config file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of bytes config file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file serialization event_identity",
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
                BytesConfigFileSerializationEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileSerializationEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileSerializationEvent, FileEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, BytesFileSerializationEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, ConfigFileSerializationEvent)
        assert isinstance(self.bytesConfigFileSerializationEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileSerializationEvent.set_target_from_file, self.bytesConfigFileSerializationEvent.set_target_from_instance):
            self.bytesConfigFileSerializationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileSerializationEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileSerializationEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileSerializationEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileSerializationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileSerializationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileSerializationEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileSerializationEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileSerializationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileSerializationEvent, attrName)
            assert getattr(self.bytesConfigFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileSerializationEvent.to_dict() == {}
            assert str(self.bytesConfigFileSerializationEvent) == "class not conform"

            setattr(self.bytesConfigFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileSerializationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileSerializationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileSerializationEvent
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

        for setTarget in (self.bytesConfigFileSerializationEvent.set_target_from_file, self.bytesConfigFileSerializationEvent.set_target_from_instance):
            self.bytesConfigFileSerializationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileSerializationEvent.targetConfigIsValid == True
            assert self.bytesConfigFileSerializationEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileSerializationEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileSerializationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileSerializationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileSerializationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileSerializationEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileSerializationEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileSerializationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileSerializationEvent, attrName)
            assert getattr(self.bytesConfigFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileSerializationEvent.to_dict() == {}
            assert str(self.bytesConfigFileSerializationEvent) == "class not conform"

            setattr(self.bytesConfigFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileSerializationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileSerializationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileSerializationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileSerializationEvent.to_dict()
        checksum = self.bytesConfigFileSerializationEvent.checksum

        assert self.bytesConfigFileSerializationEvent.update("not_a_dict") == False
        assert self.bytesConfigFileSerializationEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileSerializationEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileSerializationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileSerializationEvent.checksum == checksum

        with mock.patch.object(BytesFileSerializationEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileSerializationEvent.to_dict() == {}
        with mock.patch.object(BytesFileSerializationEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileSerializationEvent.from_dict(data) == False
        with mock.patch.object(BytesFileSerializationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileSerializationEvent.check_attributes_conformity() == False

        self.bytesConfigFileSerializationEvent.lock()
        assert self.bytesConfigFileSerializationEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileSerializationEvent.from_dict(data) == False
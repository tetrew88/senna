"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileWriteEvent import *

class Test_bytesConfigFileWriteEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileWriteEvent

            attribute:
                bytesConfigFileWriteEvent: class to test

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
        self.bytesConfigFileWriteEvent = BytesConfigFileWriteEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileWriteEvent",
            event="bytes config file write event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileWriteEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileWriteEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileWriteEvent, BytesConfigFileWriteEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, FileOperationEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, Event)
        assert isinstance(self.bytesConfigFileWriteEvent, MainClass)
        assert isinstance(self.bytesConfigFileWriteEvent, Exception)

        assert self.bytesConfigFileWriteEvent.id == 1
        assert self.bytesConfigFileWriteEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileWriteEvent.fileAction == "write"
        assert self.bytesConfigFileWriteEvent.targetFileSize == 100
        assert self.bytesConfigFileWriteEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileWriteEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileWriteEvent.targetId == 42
        assert self.bytesConfigFileWriteEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileWriteEvent.eventType == "bytesConfigFileWriteEvent"
        assert self.bytesConfigFileWriteEvent.event == "bytes config file write event"
        assert self.bytesConfigFileWriteEvent.classType == "BytesConfigFileWriteEvent"
        assert self.bytesConfigFileWriteEvent.className == "BytesConfigFileWriteEvent"
        assert self.bytesConfigFileWriteEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileWriteEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileWriteEvent"
        assert defaultEvt.event == "bytes config file write event"
        assert defaultEvt.classType == "BytesConfigFileWriteEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileWriteEvent.to_dict()
        createdEvent = BytesConfigFileWriteEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileWriteEvent.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileWriteEvent.to_json()
        createdEvent = BytesConfigFileWriteEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileWriteEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileWriteEvent.to_bytes()
        createdEvent = BytesConfigFileWriteEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileWriteEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileWriteEvent.set_target_from_file, self.bytesConfigFileWriteEvent.set_target_from_instance):
            self.bytesConfigFileWriteEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileWriteEvent.targetId == 55
            assert self.bytesConfigFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileWriteEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileWriteEvent.targetClassId == 12
            assert self.bytesConfigFileWriteEvent.targetClassCode == 0x120
            assert self.bytesConfigFileWriteEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileWriteEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileWriteEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileWriteEvent.lock()
        assert self.bytesConfigFileWriteEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileWriteEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileWriteEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileWriteEvent.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesConfigFileWriteEvent.targetFileSize == 88
        assert self.bytesConfigFileWriteEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileWriteEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileWriteEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileWriteEvent.targetId == 43
        assert self.bytesConfigFileWriteEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileWriteEvent(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="bytes config file write event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWriteEvent_identity",
            description="instance of bytes config file write event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file write event_identity",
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
                BytesConfigFileWriteEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileWriteEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileWriteEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileWriteEvent, FileEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, FileOperationEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, FileWriteEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, BytesFileWriteEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, ConfigFileWriteEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileWriteEvent, BytesConfigFileOperationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileWriteEvent.set_target_from_file, self.bytesConfigFileWriteEvent.set_target_from_instance):
            self.bytesConfigFileWriteEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileWriteEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileWriteEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileWriteEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileWriteEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileWriteEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileWriteEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileWriteEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileWriteEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileWriteEvent, attrName)
            assert getattr(self.bytesConfigFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileWriteEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileWriteEvent.to_dict() == {}
            assert str(self.bytesConfigFileWriteEvent) == "class not conform"

            setattr(self.bytesConfigFileWriteEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileWriteEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileWriteEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileWriteEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileWriteEvent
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

        for setTarget in (self.bytesConfigFileWriteEvent.set_target_from_file, self.bytesConfigFileWriteEvent.set_target_from_instance):
            self.bytesConfigFileWriteEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileWriteEvent.targetConfigIsValid == True
            assert self.bytesConfigFileWriteEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileWriteEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileWriteEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileWriteEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileWriteEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileWriteEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileWriteEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileWriteEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileWriteEvent, attrName)
            assert getattr(self.bytesConfigFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileWriteEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileWriteEvent.to_dict() == {}
            assert str(self.bytesConfigFileWriteEvent) == "class not conform"

            setattr(self.bytesConfigFileWriteEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileWriteEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileWriteEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileWriteEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileWriteEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileWriteEvent.to_dict()
        checksum = self.bytesConfigFileWriteEvent.checksum

        assert self.bytesConfigFileWriteEvent.update("not_a_dict") == False
        assert self.bytesConfigFileWriteEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileWriteEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileWriteEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileWriteEvent.checksum == checksum

        with mock.patch.object(BytesFileWriteEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileWriteEvent.to_dict() == {}
        with mock.patch.object(BytesFileWriteEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileWriteEvent.from_dict(data) == False
        with mock.patch.object(BytesFileWriteEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileWriteEvent.check_attributes_conformity() == False

        self.bytesConfigFileWriteEvent.lock()
        assert self.bytesConfigFileWriteEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileWriteEvent.from_dict(data) == False
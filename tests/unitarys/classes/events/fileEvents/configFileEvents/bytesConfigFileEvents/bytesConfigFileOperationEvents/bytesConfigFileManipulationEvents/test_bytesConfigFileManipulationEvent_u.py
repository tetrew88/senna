"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileManipulationEvent import *

class Test_bytesConfigFileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileManipulationEvent

            attribute:
                bytesConfigFileManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesConfigFileManipulationEvent = BytesConfigFileManipulationEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="move",
            destinationPath="data/archive/report.bin",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileManipulationEvent",
            event="bytes config file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesConfigFileManipulationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, Event)
        assert isinstance(self.bytesConfigFileManipulationEvent, MainClass)
        assert isinstance(self.bytesConfigFileManipulationEvent, Exception)

        assert self.bytesConfigFileManipulationEvent.id == 1
        assert self.bytesConfigFileManipulationEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileManipulationEvent.fileAction == "move"
        assert self.bytesConfigFileManipulationEvent.destinationPath == "data/archive/report.bin"
        assert self.bytesConfigFileManipulationEvent.targetFileSize == 100
        assert self.bytesConfigFileManipulationEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileManipulationEvent.targetId == 42
        assert self.bytesConfigFileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileManipulationEvent.eventType == "bytesConfigFileManipulationEvent"
        assert self.bytesConfigFileManipulationEvent.event == "bytes config file manipulation event"
        assert self.bytesConfigFileManipulationEvent.classType == "BytesConfigFileManipulationEvent"
        assert self.bytesConfigFileManipulationEvent.className == "BytesConfigFileManipulationEvent"
        assert self.bytesConfigFileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileManipulationEvent"
        assert defaultEvt.event == "bytes config file manipulation event"
        assert defaultEvt.classType == "BytesConfigFileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileManipulationEvent):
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
            BytesConfigFileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileManipulationEvent.to_dict()
        createdEvent = BytesConfigFileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileManipulationEvent.to_json()
        createdEvent = BytesConfigFileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileManipulationEvent.to_bytes()
        createdEvent = BytesConfigFileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.bytesConfigFileManipulationEvent.destinationPath == "data/archive/report.bin"

    def test_destinationPath_setter(self):
        self.bytesConfigFileManipulationEvent.destinationPath = "updated"
        assert self.bytesConfigFileManipulationEvent.destinationPath == "updated"

        self.bytesConfigFileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileManipulationEvent.destinationPath = "blocked"
        self.bytesConfigFileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.bytesConfigFileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.bytesConfigFileManipulationEvent, "_destinationPath", new=123):
            assert self.bytesConfigFileManipulationEvent.check_destinationPath_conformity() == False
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileManipulationEvent.to_dict() == {}
            assert str(self.bytesConfigFileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileManipulationEvent.update(updateData) == True
        assert self.bytesConfigFileManipulationEvent.id == 99
        assert self.bytesConfigFileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.bytesConfigFileManipulationEvent.targetId == 88

        assert self.bytesConfigFileManipulationEvent.update(False) == False
        assert self.bytesConfigFileManipulationEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileManipulationEvent._readOnly = True
        assert self.bytesConfigFileManipulationEvent.update(updateData) == False
        self.bytesConfigFileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.bin"
        assert "checksum" in data
        assert "checksum" not in self.bytesConfigFileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.bytesConfigFileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.bytesConfigFileManipulationEvent.from_dict(data) == True
        assert self.bytesConfigFileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.bytesConfigFileManipulationEvent.from_dict(False) == False
        assert self.bytesConfigFileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileManipulationEvent._readOnly = True
        assert self.bytesConfigFileManipulationEvent.from_dict(data) == False
        self.bytesConfigFileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.bin" in strOutput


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

        for setTarget in (self.bytesConfigFileManipulationEvent.set_target_from_file, self.bytesConfigFileManipulationEvent.set_target_from_instance):
            self.bytesConfigFileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileManipulationEvent.targetId == 55
            assert self.bytesConfigFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileManipulationEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileManipulationEvent.targetClassId == 12
            assert self.bytesConfigFileManipulationEvent.targetClassCode == 0x120
            assert self.bytesConfigFileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileManipulationEvent.lock()
        assert self.bytesConfigFileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileManipulationEvent.update({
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
        assert self.bytesConfigFileManipulationEvent.targetFileSize == 88
        assert self.bytesConfigFileManipulationEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileManipulationEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileManipulationEvent.targetId == 43
        assert self.bytesConfigFileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileManipulationEvent(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="bytes config file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of bytes config file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file manipulation event_identity",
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
                BytesConfigFileManipulationEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileManipulationEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileManipulationEvent, FileEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesFileManipulationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, ConfigFileManipulationEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileManipulationEvent, BytesConfigFileOperationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileManipulationEvent.set_target_from_file, self.bytesConfigFileManipulationEvent.set_target_from_instance):
            self.bytesConfigFileManipulationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileManipulationEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileManipulationEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileManipulationEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileManipulationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileManipulationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileManipulationEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileManipulationEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileManipulationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileManipulationEvent, attrName)
            assert getattr(self.bytesConfigFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileManipulationEvent.to_dict() == {}
            assert str(self.bytesConfigFileManipulationEvent) == "class not conform"

            setattr(self.bytesConfigFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileManipulationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileManipulationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileManipulationEvent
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

        for setTarget in (self.bytesConfigFileManipulationEvent.set_target_from_file, self.bytesConfigFileManipulationEvent.set_target_from_instance):
            self.bytesConfigFileManipulationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileManipulationEvent.targetConfigIsValid == True
            assert self.bytesConfigFileManipulationEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileManipulationEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileManipulationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileManipulationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileManipulationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileManipulationEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileManipulationEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileManipulationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileManipulationEvent, attrName)
            assert getattr(self.bytesConfigFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileManipulationEvent.to_dict() == {}
            assert str(self.bytesConfigFileManipulationEvent) == "class not conform"

            setattr(self.bytesConfigFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileManipulationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileManipulationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileManipulationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileManipulationEvent.to_dict()
        checksum = self.bytesConfigFileManipulationEvent.checksum

        assert self.bytesConfigFileManipulationEvent.update("not_a_dict") == False
        assert self.bytesConfigFileManipulationEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileManipulationEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileManipulationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileManipulationEvent.checksum == checksum

        with mock.patch.object(BytesFileManipulationEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileManipulationEvent.to_dict() == {}
        with mock.patch.object(BytesFileManipulationEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileManipulationEvent.from_dict(data) == False
        with mock.patch.object(BytesFileManipulationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileManipulationEvent.check_attributes_conformity() == False

        self.bytesConfigFileManipulationEvent.lock()
        assert self.bytesConfigFileManipulationEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileManipulationEvent.from_dict(data) == False
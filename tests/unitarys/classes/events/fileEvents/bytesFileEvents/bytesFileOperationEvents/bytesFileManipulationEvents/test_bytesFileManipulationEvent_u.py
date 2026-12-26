"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileManipulationEvent import *

class Test_bytesFileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileManipulationEvent

            attribute:
                bytesFileManipulationEvent: class to test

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
        self.bytesFileManipulationEvent = BytesFileManipulationEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileManipulationEvent",
            event="bytes file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileManipulationEvent",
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
        assert isinstance(self.bytesFileManipulationEvent, BytesFileManipulationEvent)
        assert isinstance(self.bytesFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.bytesFileManipulationEvent, BytesFileEvent)
        assert isinstance(self.bytesFileManipulationEvent, ClassEvent)
        assert isinstance(self.bytesFileManipulationEvent, Event)
        assert isinstance(self.bytesFileManipulationEvent, MainClass)
        assert isinstance(self.bytesFileManipulationEvent, Exception)

        assert self.bytesFileManipulationEvent.id == 1
        assert self.bytesFileManipulationEvent.targetFilePath == "data/report.bin"
        assert self.bytesFileManipulationEvent.fileAction == "move"
        assert self.bytesFileManipulationEvent.destinationPath == "data/archive/report.bin"
        assert self.bytesFileManipulationEvent.targetFileSize == 100
        assert self.bytesFileManipulationEvent.targetFileName == "report.bin"
        assert self.bytesFileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileManipulationEvent.targetId == 42
        assert self.bytesFileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileManipulationEvent.eventType == "bytesFileManipulationEvent"
        assert self.bytesFileManipulationEvent.event == "bytes file manipulation event"
        assert self.bytesFileManipulationEvent.classType == "BytesFileManipulationEvent"
        assert self.bytesFileManipulationEvent.className == "BytesFileManipulationEvent"
        assert self.bytesFileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileManipulationEvent"
        assert defaultEvt.event == "bytes file manipulation event"
        assert defaultEvt.classType == "BytesFileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileManipulationEvent.to_dict()
        createdEvent = BytesFileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileManipulationEvent.to_json()
        createdEvent = BytesFileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileManipulationEvent.to_bytes()
        createdEvent = BytesFileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.bin"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.bytesFileManipulationEvent.destinationPath == "data/archive/report.bin"

    def test_destinationPath_setter(self):
        self.bytesFileManipulationEvent.destinationPath = "updated"
        assert self.bytesFileManipulationEvent.destinationPath == "updated"

        self.bytesFileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileManipulationEvent.destinationPath = "blocked"
        self.bytesFileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.bytesFileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.bytesFileManipulationEvent, "_destinationPath", new=123):
            assert self.bytesFileManipulationEvent.check_destinationPath_conformity() == False
            assert self.bytesFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesFileManipulationEvent.to_dict() == {}
            assert str(self.bytesFileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.bytesFileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileManipulationEvent.update(updateData) == True
        assert self.bytesFileManipulationEvent.id == 99
        assert self.bytesFileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.bytesFileManipulationEvent.targetId == 88

        assert self.bytesFileManipulationEvent.update(False) == False
        assert self.bytesFileManipulationEvent.update({"unknownOnly": 123}) == False

        self.bytesFileManipulationEvent._readOnly = True
        assert self.bytesFileManipulationEvent.update(updateData) == False
        self.bytesFileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.bin"
        assert "checksum" in data
        assert "checksum" not in self.bytesFileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.bytesFileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.bytesFileManipulationEvent.from_dict(data) == True
        assert self.bytesFileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.bytesFileManipulationEvent.from_dict(False) == False
        assert self.bytesFileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileManipulationEvent._readOnly = True
        assert self.bytesFileManipulationEvent.from_dict(data) == False
        self.bytesFileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.bin" in strOutput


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

        for setTarget in (self.bytesFileManipulationEvent.set_target_from_file, self.bytesFileManipulationEvent.set_target_from_instance):
            self.bytesFileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileManipulationEvent.targetId == 55
            assert self.bytesFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileManipulationEvent.targetClassName == "CustomFile"
            assert self.bytesFileManipulationEvent.targetClassId == 12
            assert self.bytesFileManipulationEvent.targetClassCode == 0x120
            assert self.bytesFileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.bytesFileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesFileManipulationEvent.lock()
        assert self.bytesFileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesFileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileManipulationEvent.update({
            "targetFileSize": 88,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileManipulationEvent.targetFileSize == 88
        assert self.bytesFileManipulationEvent.targetFilePath == "data/updated.bin"
        assert self.bytesFileManipulationEvent.targetFileName == "updated.bin"
        assert self.bytesFileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileManipulationEvent.targetId == 43
        assert self.bytesFileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileManipulationEvent(
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of bytes file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file manipulation event_identity",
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
                BytesFileManipulationEvent.__init_from_dict__(instance.to_dict()),
                BytesFileManipulationEvent.__init_from_json__(instance.to_json()),
                BytesFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileManipulationEvent, FileEvent)
        assert isinstance(self.bytesFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.bytesFileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.bytesFileManipulationEvent, BytesFileEvent)
        assert isinstance(self.bytesFileManipulationEvent, BytesFileOperationEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileManipulationEvent.set_target_from_file, self.bytesFileManipulationEvent.set_target_from_instance):
            self.bytesFileManipulationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileManipulationEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileManipulationEvent.targetBytesFormat == "png"
            assert self.bytesFileManipulationEvent.targetBytesIsBinary == True

            checksum = self.bytesFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileManipulationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileManipulationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileManipulationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileManipulationEvent, attrName, newValue)
            assert getattr(self.bytesFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileManipulationEvent, attrName, badValue)

            assert getattr(self.bytesFileManipulationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileManipulationEvent, attrName)
            assert getattr(self.bytesFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileManipulationEvent.check_attributes_conformity() == False
            assert self.bytesFileManipulationEvent.to_dict() == {}
            assert str(self.bytesFileManipulationEvent) == "class not conform"

            setattr(self.bytesFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.bytesFileManipulationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileManipulationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileManipulationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileManipulationEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileManipulationEvent.to_dict()
        checksum = self.bytesFileManipulationEvent.checksum

        assert self.bytesFileManipulationEvent.update("not_a_dict") == False
        assert self.bytesFileManipulationEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileManipulationEvent.from_dict("not_a_dict") == False
        assert self.bytesFileManipulationEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileManipulationEvent.checksum == checksum

        with mock.patch.object(FileManipulationEvent, "to_dict", return_value=False):
            assert self.bytesFileManipulationEvent.to_dict() == {}
        with mock.patch.object(FileManipulationEvent, "from_dict", return_value=False):
            assert self.bytesFileManipulationEvent.from_dict(data) == False
        with mock.patch.object(FileManipulationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileManipulationEvent.check_attributes_conformity() == False

        self.bytesFileManipulationEvent.lock()
        assert self.bytesFileManipulationEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileManipulationEvent.from_dict(data) == False

"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileOperationEvent import *

class Test_bytesConfigFileOperationEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileOperationEvent

            attribute:
                bytesConfigFileOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFilePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFilePath_conformity
                        check_fileAction_conformity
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
        self.bytesConfigFileOperationEvent = BytesConfigFileOperationEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.bin",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesConfigFileOperationEvent",
            event="bytes config file operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileOperationEvent, BytesConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, Event)
        assert isinstance(self.bytesConfigFileOperationEvent, MainClass)
        assert isinstance(self.bytesConfigFileOperationEvent, Exception)

        assert self.bytesConfigFileOperationEvent.id == 1
        assert self.bytesConfigFileOperationEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileOperationEvent.fileAction == "read"
        assert self.bytesConfigFileOperationEvent.targetFileSize == 100
        assert self.bytesConfigFileOperationEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileOperationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileOperationEvent.targetId == 42
        assert self.bytesConfigFileOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileOperationEvent.eventType == "bytesConfigFileOperationEvent"
        assert self.bytesConfigFileOperationEvent.event == "bytes config file operation event"
        assert self.bytesConfigFileOperationEvent.classType == "BytesConfigFileOperationEvent"
        assert self.bytesConfigFileOperationEvent.className == "BytesConfigFileOperationEvent"
        assert self.bytesConfigFileOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileOperationEvent"
        assert defaultEvt.event == "bytes config file operation event"
        assert defaultEvt.classType == "BytesConfigFileOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileOperationEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileOperationEvent.to_dict()
        createdEvent = BytesConfigFileOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileOperationEvent.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileOperationEvent.to_json()
        createdEvent = BytesConfigFileOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileOperationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileOperationEvent.to_bytes()
        createdEvent = BytesConfigFileOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileOperationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFilePath(self):
        assert self.bytesConfigFileOperationEvent.targetFilePath == "data/report.bin"

    def test_targetFilePath_setter(self):
        self.bytesConfigFileOperationEvent.targetFilePath = "updated"
        assert self.bytesConfigFileOperationEvent.targetFilePath == "updated"

        self.bytesConfigFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileOperationEvent.targetFilePath = "blocked"
        self.bytesConfigFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileOperationEvent.targetFilePath = 123

    def test_fileAction(self):
        assert self.bytesConfigFileOperationEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.bytesConfigFileOperationEvent.fileAction = "updated"
        assert self.bytesConfigFileOperationEvent.fileAction == "updated"

        self.bytesConfigFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileOperationEvent.fileAction = "blocked"
        self.bytesConfigFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileOperationEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFilePath_conformity(self):
        assert self.bytesConfigFileOperationEvent.check_targetFilePath_conformity() == True
        with mock.patch.object(self.bytesConfigFileOperationEvent, "_targetFilePath", new=123):
            assert self.bytesConfigFileOperationEvent.check_targetFilePath_conformity() == False
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileOperationEvent.to_dict() == {}
            assert str(self.bytesConfigFileOperationEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.bytesConfigFileOperationEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.bytesConfigFileOperationEvent, "_fileAction", new=123):
            assert self.bytesConfigFileOperationEvent.check_fileAction_conformity() == False
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileOperationEvent.to_dict() == {}
            assert str(self.bytesConfigFileOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == True

        with patch.object(FileEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetConfigIsValid": True,
            "targetConfigFormat": "bytes",
            "targetConfigIsComplete": True,
            "targetFilePath": "updated_path",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileOperationEvent.update(updateData) == True
        assert self.bytesConfigFileOperationEvent.id == 99
        assert self.bytesConfigFileOperationEvent.targetFilePath == "updated_path"
        assert self.bytesConfigFileOperationEvent.fileAction == "updated_fileAction"
        assert self.bytesConfigFileOperationEvent.targetId == 88

        assert self.bytesConfigFileOperationEvent.update(False) == False
        assert self.bytesConfigFileOperationEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileOperationEvent._readOnly = True
        assert self.bytesConfigFileOperationEvent.update(updateData) == False
        self.bytesConfigFileOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileOperationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.bytesConfigFileOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.bytesConfigFileOperationEvent.to_dict()
        data["targetFilePath"] = "loaded_path"
        data["fileAction"] = "loaded_fileAction"
        assert self.bytesConfigFileOperationEvent.from_dict(data) == True
        assert self.bytesConfigFileOperationEvent.targetFilePath == "loaded_path"
        assert self.bytesConfigFileOperationEvent.fileAction == "loaded_fileAction"

        assert self.bytesConfigFileOperationEvent.from_dict(False) == False
        assert self.bytesConfigFileOperationEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileOperationEvent._readOnly = True
        assert self.bytesConfigFileOperationEvent.from_dict(data) == False
        self.bytesConfigFileOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFilePath: data/report.bin" in strOutput
        assert "fileAction: read" in strOutput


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

        for setTarget in (self.bytesConfigFileOperationEvent.set_target_from_file, self.bytesConfigFileOperationEvent.set_target_from_instance):
            self.bytesConfigFileOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileOperationEvent.targetId == 55
            assert self.bytesConfigFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileOperationEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileOperationEvent.targetClassId == 12
            assert self.bytesConfigFileOperationEvent.targetClassCode == 0x120
            assert self.bytesConfigFileOperationEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileOperationEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileOperationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileOperationEvent.lock()
        assert self.bytesConfigFileOperationEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileOperationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileOperationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileOperationEvent.update({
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
        assert self.bytesConfigFileOperationEvent.targetFileSize == 88
        assert self.bytesConfigFileOperationEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileOperationEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileOperationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileOperationEvent.targetId == 43
        assert self.bytesConfigFileOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileOperationEvent(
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
            eventType="fileOperationEvent_identity",
            event="bytes config file operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileOperationEvent_identity",
            description="instance of bytes config file operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file operation event_identity",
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
                BytesConfigFileOperationEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileOperationEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileOperationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileOperationEvent, FileEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, FileOperationEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileOperationEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileOperationEvent.set_target_from_file, self.bytesConfigFileOperationEvent.set_target_from_instance):
            self.bytesConfigFileOperationEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileOperationEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileOperationEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileOperationEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileOperationEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileOperationEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileOperationEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileOperationEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileOperationEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileOperationEvent, attrName)
            assert getattr(self.bytesConfigFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileOperationEvent.to_dict() == {}
            assert str(self.bytesConfigFileOperationEvent) == "class not conform"

            setattr(self.bytesConfigFileOperationEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileOperationEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileOperationEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileOperationEvent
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

        for setTarget in (self.bytesConfigFileOperationEvent.set_target_from_file, self.bytesConfigFileOperationEvent.set_target_from_instance):
            self.bytesConfigFileOperationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileOperationEvent.targetConfigIsValid == True
            assert self.bytesConfigFileOperationEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileOperationEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileOperationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileOperationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileOperationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileOperationEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileOperationEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileOperationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileOperationEvent, attrName)
            assert getattr(self.bytesConfigFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileOperationEvent.to_dict() == {}
            assert str(self.bytesConfigFileOperationEvent) == "class not conform"

            setattr(self.bytesConfigFileOperationEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileOperationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileOperationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileOperationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileOperationEvent.to_dict()
        checksum = self.bytesConfigFileOperationEvent.checksum

        assert self.bytesConfigFileOperationEvent.update("not_a_dict") == False
        assert self.bytesConfigFileOperationEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileOperationEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileOperationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileOperationEvent.checksum == checksum

        with mock.patch.object(BytesFileOperationEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileOperationEvent.to_dict() == {}
        with mock.patch.object(BytesFileOperationEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileOperationEvent.from_dict(data) == False
        with mock.patch.object(BytesFileOperationEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileOperationEvent.check_attributes_conformity() == False

        self.bytesConfigFileOperationEvent.lock()
        assert self.bytesConfigFileOperationEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileOperationEvent.from_dict(data) == False
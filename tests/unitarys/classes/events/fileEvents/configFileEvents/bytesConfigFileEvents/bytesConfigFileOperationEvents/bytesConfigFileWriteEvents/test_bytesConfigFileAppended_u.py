"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileAppended import *

class Test_bytesConfigFileAppended_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileAppended

            attribute:
                bytesConfigFileAppended: class to test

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
        self.bytesConfigFileAppended = BytesConfigFileAppended(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
            targetFilePath="data/report.bin",
            fileAction="append",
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
            event="bytes config file appended",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileAppended",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileAppended",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAppendedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileAppended, BytesConfigFileAppended)
        assert isinstance(self.bytesConfigFileAppended, FileWriteEvent)
        assert isinstance(self.bytesConfigFileAppended, FileOperationEvent)
        assert isinstance(self.bytesConfigFileAppended, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileAppended, ClassEvent)
        assert isinstance(self.bytesConfigFileAppended, Event)
        assert isinstance(self.bytesConfigFileAppended, MainClass)
        assert isinstance(self.bytesConfigFileAppended, Exception)

        assert self.bytesConfigFileAppended.id == 1
        assert self.bytesConfigFileAppended.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileAppended.fileAction == "append"
        assert self.bytesConfigFileAppended.targetFileSize == 100
        assert self.bytesConfigFileAppended.targetFileName == "report.bin"
        assert self.bytesConfigFileAppended.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileAppended.targetId == 42
        assert self.bytesConfigFileAppended.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileAppended.eventType == "bytesConfigFileWriteEvent"
        assert self.bytesConfigFileAppended.event == "bytes config file appended"
        assert self.bytesConfigFileAppended.classType == "BytesConfigFileAppended"
        assert self.bytesConfigFileAppended.className == "BytesConfigFileAppended"
        assert self.bytesConfigFileAppended.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileAppended(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "append"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileWriteEvent"
        assert defaultEvt.event == "bytes config file appended"
        assert defaultEvt.classType == "BytesConfigFileAppended"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileAppended):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            BytesConfigFileAppended(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAppended(fileAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileAppended.to_dict()
        createdEvent = BytesConfigFileAppended.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "append"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAppended.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAppended.__init_from_dict__({"targetFilePath": "data/report.bin"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileAppended.to_json()
        createdEvent = BytesConfigFileAppended.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAppended.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAppended.__init_from_json__(json.dumps({"targetFilePath": "data/report.bin"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileAppended.to_bytes()
        createdEvent = BytesConfigFileAppended.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.bin"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileAppended.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileAppended.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.bin"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileAppended.set_target_from_file, self.bytesConfigFileAppended.set_target_from_instance):
            self.bytesConfigFileAppended.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAppended.targetId == 55
            assert self.bytesConfigFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAppended.targetClassName == "CustomFile"
            assert self.bytesConfigFileAppended.targetClassId == 12
            assert self.bytesConfigFileAppended.targetClassCode == 0x120
            assert self.bytesConfigFileAppended.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAppended.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileAppended.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.bytesConfigFileAppended.lock()
        assert self.bytesConfigFileAppended.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileAppended.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileAppended.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileAppended.update({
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
        assert self.bytesConfigFileAppended.targetFileSize == 88
        assert self.bytesConfigFileAppended.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileAppended.targetFileName == "updated.bin"
        assert self.bytesConfigFileAppended.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileAppended.targetId == 43
        assert self.bytesConfigFileAppended.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileAppended(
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
            event="bytes config file appended_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAppended_identity",
            description="instance of bytes config file appended event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAppended_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file appended event_identity",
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
                BytesConfigFileAppended.__init_from_dict__(instance.to_dict()),
                BytesConfigFileAppended.__init_from_json__(instance.to_json()),
                BytesConfigFileAppended.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileAppended, FileEvent)
        assert isinstance(self.bytesConfigFileAppended, FileOperationEvent)
        assert isinstance(self.bytesConfigFileAppended, FileWriteEvent)
        assert isinstance(self.bytesConfigFileAppended, FileAppended)
        assert isinstance(self.bytesConfigFileAppended, BytesFileEvent)
        assert isinstance(self.bytesConfigFileAppended, BytesFileOperationEvent)
        assert isinstance(self.bytesConfigFileAppended, BytesFileWriteEvent)
        assert isinstance(self.bytesConfigFileAppended, BytesFileAppended)
        assert isinstance(self.bytesConfigFileAppended, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileAppended, ConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileAppended, ConfigFileWriteEvent)
        assert isinstance(self.bytesConfigFileAppended, ConfigFileAppended)
        assert isinstance(self.bytesConfigFileAppended, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileAppended, BytesConfigFileOperationEvent)
        assert isinstance(self.bytesConfigFileAppended, BytesConfigFileWriteEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileAppended.set_target_from_file, self.bytesConfigFileAppended.set_target_from_instance):
            self.bytesConfigFileAppended.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAppended.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileAppended.targetBytesFormat == "png"
            assert self.bytesConfigFileAppended.targetBytesIsBinary == True

            checksum = self.bytesConfigFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileAppended.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileAppended()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileAppended, attrName, newValue)
            assert getattr(self.bytesConfigFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileAppended, attrName, badValue)

            assert getattr(self.bytesConfigFileAppended, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileAppended, attrName)
            assert getattr(self.bytesConfigFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileAppended, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileAppended, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileAppended.check_attributes_conformity() == False
            assert self.bytesConfigFileAppended.to_dict() == {}
            assert str(self.bytesConfigFileAppended) == "class not conform"

            setattr(self.bytesConfigFileAppended, f"_{attrName}", goodValue)
            assert self.bytesConfigFileAppended.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileAppended.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileAppended.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileAppended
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

        for setTarget in (self.bytesConfigFileAppended.set_target_from_file, self.bytesConfigFileAppended.set_target_from_instance):
            self.bytesConfigFileAppended.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileAppended.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileAppended.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileAppended.targetConfigIsValid == True
            assert self.bytesConfigFileAppended.targetConfigFormat == "bytes"
            assert self.bytesConfigFileAppended.targetConfigIsComplete == True

            checksum = self.bytesConfigFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileAppended.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileAppended()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileAppended(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileAppended, attrName, newValue)
            assert getattr(self.bytesConfigFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileAppended, attrName, badValue)

            assert getattr(self.bytesConfigFileAppended, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileAppended, attrName)
            assert getattr(self.bytesConfigFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileAppended, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileAppended, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileAppended.check_attributes_conformity() == False
            assert self.bytesConfigFileAppended.to_dict() == {}
            assert str(self.bytesConfigFileAppended) == "class not conform"

            setattr(self.bytesConfigFileAppended, f"_{attrName}", goodValue)
            assert self.bytesConfigFileAppended.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileAppended.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileAppended.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileAppended
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileAppended.to_dict()
        checksum = self.bytesConfigFileAppended.checksum

        assert self.bytesConfigFileAppended.update("not_a_dict") == False
        assert self.bytesConfigFileAppended.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileAppended.from_dict("not_a_dict") == False
        assert self.bytesConfigFileAppended.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileAppended.checksum == checksum

        with mock.patch.object(BytesFileAppended, "to_dict", return_value=False):
            assert self.bytesConfigFileAppended.to_dict() == {}
        with mock.patch.object(BytesFileAppended, "from_dict", return_value=False):
            assert self.bytesConfigFileAppended.from_dict(data) == False
        with mock.patch.object(BytesFileAppended, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileAppended.check_attributes_conformity() == False

        self.bytesConfigFileAppended.lock()
        assert self.bytesConfigFileAppended.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileAppended.from_dict(data) == False
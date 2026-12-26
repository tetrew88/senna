"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileRead import *

class Test_bytesConfigFileRead_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileRead

            attribute:
                bytesConfigFileRead: class to test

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
        self.bytesConfigFileRead = BytesConfigFileRead(
            id=1,
            accessorName="debug_console",
            accessType="read",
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
            event="bytes config file read",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileRead",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileRead",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileReadTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileRead, BytesConfigFileRead)
        assert isinstance(self.bytesConfigFileRead, FileAccessEvent)
        assert isinstance(self.bytesConfigFileRead, ClassAccessEvent)
        assert isinstance(self.bytesConfigFileRead, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileRead, ClassEvent)
        assert isinstance(self.bytesConfigFileRead, Event)
        assert isinstance(self.bytesConfigFileRead, MainClass)
        assert isinstance(self.bytesConfigFileRead, Exception)

        assert self.bytesConfigFileRead.id == 1
        assert self.bytesConfigFileRead.accessorName == "debug_console"
        assert self.bytesConfigFileRead.accessType == "read"
        assert self.bytesConfigFileRead.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileRead.targetFileName == "report.bin"
        assert self.bytesConfigFileRead.targetFileSize == 100
        assert self.bytesConfigFileRead.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileRead.targetId == 42
        assert self.bytesConfigFileRead.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileRead.eventType == "bytesConfigFileAccessEvent"
        assert self.bytesConfigFileRead.event == "bytes config file read"
        assert self.bytesConfigFileRead.classType == "BytesConfigFileRead"
        assert self.bytesConfigFileRead.className == "BytesConfigFileRead"
        assert self.bytesConfigFileRead.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileRead(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "read"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileAccessEvent"
        assert defaultEvt.event == "bytes config file read"
        assert defaultEvt.classType == "BytesConfigFileRead"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileRead):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileRead(accessorName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRead(accessType=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileRead.to_dict()
        createdEvent = BytesConfigFileRead.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRead.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRead.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileRead.to_json()
        createdEvent = BytesConfigFileRead.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRead.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRead.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileRead.to_bytes()
        createdEvent = BytesConfigFileRead.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileRead)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileRead.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileRead.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileRead.set_target_from_file, self.bytesConfigFileRead.set_target_from_instance):
            self.bytesConfigFileRead.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRead.targetId == 55
            assert self.bytesConfigFileRead.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRead.targetClassName == "CustomFile"
            assert self.bytesConfigFileRead.targetClassId == 12
            assert self.bytesConfigFileRead.targetClassCode == 0x120
            assert self.bytesConfigFileRead.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRead.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileRead.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileRead.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileRead.targetId == 55
            assert self.bytesConfigFileRead.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileRead.lock()
        assert self.bytesConfigFileRead.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileRead.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileRead.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileRead.update({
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
        assert self.bytesConfigFileRead.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileRead.targetFileName == "updated.bin"
        assert self.bytesConfigFileRead.targetFileSize == 88
        assert self.bytesConfigFileRead.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileRead.targetId == 43
        assert self.bytesConfigFileRead.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileRead(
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
            event="bytes config file read_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRead_identity",
            description="instance of bytes config file read event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRead_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file read event_identity",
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
                BytesConfigFileRead.__init_from_dict__(instance.to_dict()),
                BytesConfigFileRead.__init_from_json__(instance.to_json()),
                BytesConfigFileRead.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileRead, FileEvent)
        assert isinstance(self.bytesConfigFileRead, FileAccessEvent)
        assert isinstance(self.bytesConfigFileRead, FileRead)
        assert isinstance(self.bytesConfigFileRead, BytesFileEvent)
        assert isinstance(self.bytesConfigFileRead, BytesFileAccessEvent)
        assert isinstance(self.bytesConfigFileRead, BytesFileRead)
        assert isinstance(self.bytesConfigFileRead, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileRead, ConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileRead, ConfigFileRead)
        assert isinstance(self.bytesConfigFileRead, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileRead, BytesConfigFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileRead.set_target_from_file, self.bytesConfigFileRead.set_target_from_instance):
            self.bytesConfigFileRead.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRead.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRead.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRead.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileRead.targetBytesFormat == "png"
            assert self.bytesConfigFileRead.targetBytesIsBinary == True

            checksum = self.bytesConfigFileRead.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileRead.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileRead()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileRead, attrName, newValue)
            assert getattr(self.bytesConfigFileRead, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileRead, attrName, badValue)

            assert getattr(self.bytesConfigFileRead, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileRead, attrName)
            assert getattr(self.bytesConfigFileRead, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileRead, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileRead, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileRead.check_attributes_conformity() == False
            assert self.bytesConfigFileRead.to_dict() == {}
            assert str(self.bytesConfigFileRead) == "class not conform"

            setattr(self.bytesConfigFileRead, f"_{attrName}", goodValue)
            assert self.bytesConfigFileRead.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileRead.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileRead.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileRead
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

        for setTarget in (self.bytesConfigFileRead.set_target_from_file, self.bytesConfigFileRead.set_target_from_instance):
            self.bytesConfigFileRead.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileRead.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileRead.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileRead.targetConfigIsValid == True
            assert self.bytesConfigFileRead.targetConfigFormat == "bytes"
            assert self.bytesConfigFileRead.targetConfigIsComplete == True

            checksum = self.bytesConfigFileRead.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileRead.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileRead()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileRead(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileRead, attrName, newValue)
            assert getattr(self.bytesConfigFileRead, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileRead, attrName, badValue)

            assert getattr(self.bytesConfigFileRead, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileRead, attrName)
            assert getattr(self.bytesConfigFileRead, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileRead, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileRead, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileRead.check_attributes_conformity() == False
            assert self.bytesConfigFileRead.to_dict() == {}
            assert str(self.bytesConfigFileRead) == "class not conform"

            setattr(self.bytesConfigFileRead, f"_{attrName}", goodValue)
            assert self.bytesConfigFileRead.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileRead.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileRead.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileRead(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileRead
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileRead.to_dict()
        checksum = self.bytesConfigFileRead.checksum

        assert self.bytesConfigFileRead.update("not_a_dict") == False
        assert self.bytesConfigFileRead.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileRead.from_dict("not_a_dict") == False
        assert self.bytesConfigFileRead.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileRead.checksum == checksum

        with mock.patch.object(BytesFileRead, "to_dict", return_value=False):
            assert self.bytesConfigFileRead.to_dict() == {}
        with mock.patch.object(BytesFileRead, "from_dict", return_value=False):
            assert self.bytesConfigFileRead.from_dict(data) == False
        with mock.patch.object(BytesFileRead, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileRead.check_attributes_conformity() == False

        self.bytesConfigFileRead.lock()
        assert self.bytesConfigFileRead.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileRead.from_dict(data) == False
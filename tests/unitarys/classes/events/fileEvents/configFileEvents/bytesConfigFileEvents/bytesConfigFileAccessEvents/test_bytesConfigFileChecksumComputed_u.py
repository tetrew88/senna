"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileChecksumComputed import *

class Test_bytesConfigFileChecksumComputed_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileChecksumComputed

            attribute:
                bytesConfigFileChecksumComputed: class to test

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
        self.bytesConfigFileChecksumComputed = BytesConfigFileChecksumComputed(
            id=1,
            accessorName="debug_console",
            accessType="checksum",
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
            event="bytes config file checksum computed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileChecksumComputed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileChecksumComputed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileChecksumComputedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesConfigFileChecksumComputed)
        assert isinstance(self.bytesConfigFileChecksumComputed, FileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, ClassAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, ClassEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, Event)
        assert isinstance(self.bytesConfigFileChecksumComputed, MainClass)
        assert isinstance(self.bytesConfigFileChecksumComputed, Exception)

        assert self.bytesConfigFileChecksumComputed.id == 1
        assert self.bytesConfigFileChecksumComputed.accessorName == "debug_console"
        assert self.bytesConfigFileChecksumComputed.accessType == "checksum"
        assert self.bytesConfigFileChecksumComputed.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileChecksumComputed.targetFileName == "report.bin"
        assert self.bytesConfigFileChecksumComputed.targetFileSize == 100
        assert self.bytesConfigFileChecksumComputed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileChecksumComputed.targetId == 42
        assert self.bytesConfigFileChecksumComputed.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileChecksumComputed.eventType == "bytesConfigFileAccessEvent"
        assert self.bytesConfigFileChecksumComputed.event == "bytes config file checksum computed"
        assert self.bytesConfigFileChecksumComputed.classType == "BytesConfigFileChecksumComputed"
        assert self.bytesConfigFileChecksumComputed.className == "BytesConfigFileChecksumComputed"
        assert self.bytesConfigFileChecksumComputed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileChecksumComputed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "checksum"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileAccessEvent"
        assert defaultEvt.event == "bytes config file checksum computed"
        assert defaultEvt.classType == "BytesConfigFileChecksumComputed"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileChecksumComputed):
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
            BytesConfigFileChecksumComputed(accessorName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(accessType=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileChecksumComputed.to_dict()
        createdEvent = BytesConfigFileChecksumComputed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileChecksumComputed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileChecksumComputed.to_json()
        createdEvent = BytesConfigFileChecksumComputed.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileChecksumComputed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileChecksumComputed.to_bytes()
        createdEvent = BytesConfigFileChecksumComputed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileChecksumComputed)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "checksum"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileChecksumComputed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileChecksumComputed.set_target_from_file, self.bytesConfigFileChecksumComputed.set_target_from_instance):
            self.bytesConfigFileChecksumComputed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileChecksumComputed.targetId == 55
            assert self.bytesConfigFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileChecksumComputed.targetClassName == "CustomFile"
            assert self.bytesConfigFileChecksumComputed.targetClassId == 12
            assert self.bytesConfigFileChecksumComputed.targetClassCode == 0x120
            assert self.bytesConfigFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileChecksumComputed.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileChecksumComputed.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileChecksumComputed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileChecksumComputed.targetId == 55
            assert self.bytesConfigFileChecksumComputed.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileChecksumComputed.lock()
        assert self.bytesConfigFileChecksumComputed.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileChecksumComputed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileChecksumComputed.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileChecksumComputed.update({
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
        assert self.bytesConfigFileChecksumComputed.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileChecksumComputed.targetFileName == "updated.bin"
        assert self.bytesConfigFileChecksumComputed.targetFileSize == 88
        assert self.bytesConfigFileChecksumComputed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileChecksumComputed.targetId == 43
        assert self.bytesConfigFileChecksumComputed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileChecksumComputed(
            accessorName="_identity",
            accessType="checksum_identity",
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
            event="bytes config file checksum computed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileChecksumComputed_identity",
            description="instance of bytes config file checksum computed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileChecksumComputed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file checksum computed event_identity",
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
                BytesConfigFileChecksumComputed.__init_from_dict__(instance.to_dict()),
                BytesConfigFileChecksumComputed.__init_from_json__(instance.to_json()),
                BytesConfigFileChecksumComputed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileChecksumComputed, FileEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, FileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, FileChecksumComputed)
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesFileEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesFileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesFileChecksumComputed)
        assert isinstance(self.bytesConfigFileChecksumComputed, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, ConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, ConfigFileChecksumComputed)
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileChecksumComputed, BytesConfigFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileChecksumComputed.set_target_from_file, self.bytesConfigFileChecksumComputed.set_target_from_instance):
            self.bytesConfigFileChecksumComputed.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileChecksumComputed.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileChecksumComputed.targetBytesFormat == "png"
            assert self.bytesConfigFileChecksumComputed.targetBytesIsBinary == True

            checksum = self.bytesConfigFileChecksumComputed.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileChecksumComputed.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileChecksumComputed()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileChecksumComputed, attrName, newValue)
            assert getattr(self.bytesConfigFileChecksumComputed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileChecksumComputed, attrName, badValue)

            assert getattr(self.bytesConfigFileChecksumComputed, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileChecksumComputed, attrName)
            assert getattr(self.bytesConfigFileChecksumComputed, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileChecksumComputed, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileChecksumComputed, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileChecksumComputed.check_attributes_conformity() == False
            assert self.bytesConfigFileChecksumComputed.to_dict() == {}
            assert str(self.bytesConfigFileChecksumComputed) == "class not conform"

            setattr(self.bytesConfigFileChecksumComputed, f"_{attrName}", goodValue)
            assert self.bytesConfigFileChecksumComputed.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileChecksumComputed.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileChecksumComputed.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileChecksumComputed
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

        for setTarget in (self.bytesConfigFileChecksumComputed.set_target_from_file, self.bytesConfigFileChecksumComputed.set_target_from_instance):
            self.bytesConfigFileChecksumComputed.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileChecksumComputed.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileChecksumComputed.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileChecksumComputed.targetConfigIsValid == True
            assert self.bytesConfigFileChecksumComputed.targetConfigFormat == "bytes"
            assert self.bytesConfigFileChecksumComputed.targetConfigIsComplete == True

            checksum = self.bytesConfigFileChecksumComputed.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileChecksumComputed.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileChecksumComputed()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileChecksumComputed(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileChecksumComputed, attrName, newValue)
            assert getattr(self.bytesConfigFileChecksumComputed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileChecksumComputed, attrName, badValue)

            assert getattr(self.bytesConfigFileChecksumComputed, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileChecksumComputed, attrName)
            assert getattr(self.bytesConfigFileChecksumComputed, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileChecksumComputed, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileChecksumComputed, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileChecksumComputed.check_attributes_conformity() == False
            assert self.bytesConfigFileChecksumComputed.to_dict() == {}
            assert str(self.bytesConfigFileChecksumComputed) == "class not conform"

            setattr(self.bytesConfigFileChecksumComputed, f"_{attrName}", goodValue)
            assert self.bytesConfigFileChecksumComputed.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileChecksumComputed.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileChecksumComputed.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileChecksumComputed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileChecksumComputed
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileChecksumComputed.to_dict()
        checksum = self.bytesConfigFileChecksumComputed.checksum

        assert self.bytesConfigFileChecksumComputed.update("not_a_dict") == False
        assert self.bytesConfigFileChecksumComputed.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileChecksumComputed.from_dict("not_a_dict") == False
        assert self.bytesConfigFileChecksumComputed.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileChecksumComputed.checksum == checksum

        with mock.patch.object(BytesFileChecksumComputed, "to_dict", return_value=False):
            assert self.bytesConfigFileChecksumComputed.to_dict() == {}
        with mock.patch.object(BytesFileChecksumComputed, "from_dict", return_value=False):
            assert self.bytesConfigFileChecksumComputed.from_dict(data) == False
        with mock.patch.object(BytesFileChecksumComputed, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileChecksumComputed.check_attributes_conformity() == False

        self.bytesConfigFileChecksumComputed.lock()
        assert self.bytesConfigFileChecksumComputed.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileChecksumComputed.from_dict(data) == False
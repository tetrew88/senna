"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileCompletenessChecked import *

class Test_bytesConfigFileCompletenessChecked_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileCompletenessChecked

            attribute:
                bytesConfigFileCompletenessChecked: class to test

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
        self.bytesConfigFileCompletenessChecked = BytesConfigFileCompletenessChecked(
            id=1,
            accessorName="debug_console",
            accessType="check",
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
            event="bytes config file completeness checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileCompletenessChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileCompletenessChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesConfigFileCompletenessChecked)
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, ClassAccessEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, ClassEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, Event)
        assert isinstance(self.bytesConfigFileCompletenessChecked, MainClass)
        assert isinstance(self.bytesConfigFileCompletenessChecked, Exception)

        assert self.bytesConfigFileCompletenessChecked.id == 1
        assert self.bytesConfigFileCompletenessChecked.accessorName == "debug_console"
        assert self.bytesConfigFileCompletenessChecked.accessType == "check"
        assert self.bytesConfigFileCompletenessChecked.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileCompletenessChecked.targetFileName == "report.bin"
        assert self.bytesConfigFileCompletenessChecked.targetFileSize == 100
        assert self.bytesConfigFileCompletenessChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileCompletenessChecked.targetId == 42
        assert self.bytesConfigFileCompletenessChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileCompletenessChecked.eventType == "bytesConfigFileAccessEvent"
        assert self.bytesConfigFileCompletenessChecked.event == "bytes config file completeness checked"
        assert self.bytesConfigFileCompletenessChecked.classType == "BytesConfigFileCompletenessChecked"
        assert self.bytesConfigFileCompletenessChecked.className == "BytesConfigFileCompletenessChecked"
        assert self.bytesConfigFileCompletenessChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileCompletenessChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "check"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileAccessEvent"
        assert defaultEvt.event == "bytes config file completeness checked"
        assert defaultEvt.classType == "BytesConfigFileCompletenessChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileCompletenessChecked):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileAccessEvent):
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
            BytesConfigFileCompletenessChecked(accessorName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(accessType=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileCompletenessChecked.to_dict()
        createdEvent = BytesConfigFileCompletenessChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileCompletenessChecked)
        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCompletenessChecked.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileCompletenessChecked.to_json()
        createdEvent = BytesConfigFileCompletenessChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileCompletenessChecked)
        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCompletenessChecked.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileCompletenessChecked.to_bytes()
        createdEvent = BytesConfigFileCompletenessChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileCompletenessChecked)
        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileCompletenessChecked.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileCompletenessChecked.set_target_from_file, self.bytesConfigFileCompletenessChecked.set_target_from_instance):
            self.bytesConfigFileCompletenessChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCompletenessChecked.targetId == 55
            assert self.bytesConfigFileCompletenessChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCompletenessChecked.targetClassName == "CustomFile"
            assert self.bytesConfigFileCompletenessChecked.targetClassId == 12
            assert self.bytesConfigFileCompletenessChecked.targetClassCode == 0x120
            assert self.bytesConfigFileCompletenessChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCompletenessChecked.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileCompletenessChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileCompletenessChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileCompletenessChecked.targetId == 55
            assert self.bytesConfigFileCompletenessChecked.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileCompletenessChecked.lock()
        assert self.bytesConfigFileCompletenessChecked.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileCompletenessChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileCompletenessChecked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileCompletenessChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileCompletenessChecked.update({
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
        assert self.bytesConfigFileCompletenessChecked.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileCompletenessChecked.targetFileName == "updated.bin"
        assert self.bytesConfigFileCompletenessChecked.targetFileSize == 88
        assert self.bytesConfigFileCompletenessChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileCompletenessChecked.targetId == 43
        assert self.bytesConfigFileCompletenessChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileCompletenessChecked(
            accessorName="_identity",
            accessType="inspect_identity",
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
            event="bytes config file completeness checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of bytes config file completeness checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file completeness checked event_identity",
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
                BytesConfigFileCompletenessChecked.__init_from_dict__(instance.to_dict()),
                BytesConfigFileCompletenessChecked.__init_from_json__(instance.to_json()),
                BytesConfigFileCompletenessChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileCompletenessChecked, FileEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, FileAccessEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, ConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, ConfigFileCompletenessChecked)
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesFileEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesFileAccessEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileCompletenessChecked, BytesConfigFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileCompletenessChecked.set_target_from_file, self.bytesConfigFileCompletenessChecked.set_target_from_instance):
            self.bytesConfigFileCompletenessChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCompletenessChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCompletenessChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCompletenessChecked.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileCompletenessChecked.targetBytesFormat == "png"
            assert self.bytesConfigFileCompletenessChecked.targetBytesIsBinary == True

            checksum = self.bytesConfigFileCompletenessChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileCompletenessChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileCompletenessChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileCompletenessChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileCompletenessChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileCompletenessChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileCompletenessChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileCompletenessChecked, attrName)
            assert getattr(self.bytesConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileCompletenessChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileCompletenessChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileCompletenessChecked.to_dict() == {}
            assert str(self.bytesConfigFileCompletenessChecked) == "class not conform"

            setattr(self.bytesConfigFileCompletenessChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileCompletenessChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileCompletenessChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileCompletenessChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileCompletenessChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileCompletenessChecked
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

        for setTarget in (self.bytesConfigFileCompletenessChecked.set_target_from_file, self.bytesConfigFileCompletenessChecked.set_target_from_instance):
            self.bytesConfigFileCompletenessChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileCompletenessChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileCompletenessChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileCompletenessChecked.targetConfigIsValid == True
            assert self.bytesConfigFileCompletenessChecked.targetConfigFormat == "bytes"
            assert self.bytesConfigFileCompletenessChecked.targetConfigIsComplete == True

            checksum = self.bytesConfigFileCompletenessChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileCompletenessChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileCompletenessChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileCompletenessChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileCompletenessChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileCompletenessChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileCompletenessChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileCompletenessChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileCompletenessChecked, attrName)
            assert getattr(self.bytesConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileCompletenessChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileCompletenessChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileCompletenessChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileCompletenessChecked.to_dict() == {}
            assert str(self.bytesConfigFileCompletenessChecked) == "class not conform"

            setattr(self.bytesConfigFileCompletenessChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileCompletenessChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileCompletenessChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileCompletenessChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileCompletenessChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileCompletenessChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesConfigFileCompletenessChecked.to_dict()
        checksum = self.bytesConfigFileCompletenessChecked.checksum

        assert self.bytesConfigFileCompletenessChecked.update("not_a_dict") == False
        assert self.bytesConfigFileCompletenessChecked.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileCompletenessChecked.from_dict("not_a_dict") == False
        assert self.bytesConfigFileCompletenessChecked.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesConfigFileCompletenessChecked.checksum == checksum

        with mock.patch.object(ConfigFileCompletenessChecked, "to_dict", return_value=False):
            assert self.bytesConfigFileCompletenessChecked.to_dict() == {}
        with mock.patch.object(ConfigFileCompletenessChecked, "from_dict", return_value=False):
            assert self.bytesConfigFileCompletenessChecked.from_dict(data) == False
        with mock.patch.object(ConfigFileCompletenessChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileCompletenessChecked.check_attributes_conformity() == False

        self.bytesConfigFileCompletenessChecked.lock()
        assert self.bytesConfigFileCompletenessChecked.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesConfigFileCompletenessChecked.from_dict(data) == False
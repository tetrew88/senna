"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileValidityChecked import *

class Test_bytesConfigFileValidityChecked_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileValidityChecked

            attribute:
                bytesConfigFileValidityChecked: class to test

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
        self.bytesConfigFileValidityChecked = BytesConfigFileValidityChecked(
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
            event="bytes config file validity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileValidityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileValidityChecked",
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
        assert isinstance(self.bytesConfigFileValidityChecked, BytesConfigFileValidityChecked)
        assert isinstance(self.bytesConfigFileValidityChecked, BytesConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, ClassAccessEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, ClassEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, Event)
        assert isinstance(self.bytesConfigFileValidityChecked, MainClass)
        assert isinstance(self.bytesConfigFileValidityChecked, Exception)

        assert self.bytesConfigFileValidityChecked.id == 1
        assert self.bytesConfigFileValidityChecked.accessorName == "debug_console"
        assert self.bytesConfigFileValidityChecked.accessType == "check"
        assert self.bytesConfigFileValidityChecked.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileValidityChecked.targetFileName == "report.bin"
        assert self.bytesConfigFileValidityChecked.targetFileSize == 100
        assert self.bytesConfigFileValidityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileValidityChecked.targetId == 42
        assert self.bytesConfigFileValidityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileValidityChecked.eventType == "bytesConfigFileAccessEvent"
        assert self.bytesConfigFileValidityChecked.event == "bytes config file validity checked"
        assert self.bytesConfigFileValidityChecked.classType == "BytesConfigFileValidityChecked"
        assert self.bytesConfigFileValidityChecked.className == "BytesConfigFileValidityChecked"
        assert self.bytesConfigFileValidityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileValidityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "check"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileAccessEvent"
        assert defaultEvt.event == "bytes config file validity checked"
        assert defaultEvt.classType == "BytesConfigFileValidityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileValidityChecked):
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
            BytesConfigFileValidityChecked(accessorName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(accessType=123)
        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileValidityChecked.to_dict()
        createdEvent = BytesConfigFileValidityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileValidityChecked)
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
            BytesConfigFileValidityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileValidityChecked.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileValidityChecked.to_json()
        createdEvent = BytesConfigFileValidityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileValidityChecked)
        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileValidityChecked.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileValidityChecked.to_bytes()
        createdEvent = BytesConfigFileValidityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileValidityChecked)
        assert isinstance(createdEvent, BytesConfigFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "check"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileValidityChecked.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileValidityChecked.set_target_from_file, self.bytesConfigFileValidityChecked.set_target_from_instance):
            self.bytesConfigFileValidityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileValidityChecked.targetId == 55
            assert self.bytesConfigFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileValidityChecked.targetClassName == "CustomFile"
            assert self.bytesConfigFileValidityChecked.targetClassId == 12
            assert self.bytesConfigFileValidityChecked.targetClassCode == 0x120
            assert self.bytesConfigFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileValidityChecked.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileValidityChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileValidityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileValidityChecked.targetId == 55
            assert self.bytesConfigFileValidityChecked.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileValidityChecked.lock()
        assert self.bytesConfigFileValidityChecked.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileValidityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileValidityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileValidityChecked.update({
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
        assert self.bytesConfigFileValidityChecked.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileValidityChecked.targetFileName == "updated.bin"
        assert self.bytesConfigFileValidityChecked.targetFileSize == 88
        assert self.bytesConfigFileValidityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileValidityChecked.targetId == 43
        assert self.bytesConfigFileValidityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileValidityChecked(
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
            event="bytes config file validity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of bytes config file validity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file validity checked event_identity",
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
                BytesConfigFileValidityChecked.__init_from_dict__(instance.to_dict()),
                BytesConfigFileValidityChecked.__init_from_json__(instance.to_json()),
                BytesConfigFileValidityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileValidityChecked, FileEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, FileAccessEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, BytesFileEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, BytesFileAccessEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, ConfigFileAccessEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, ConfigFileValidityChecked)
        assert isinstance(self.bytesConfigFileValidityChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileValidityChecked, BytesConfigFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileValidityChecked.set_target_from_file, self.bytesConfigFileValidityChecked.set_target_from_instance):
            self.bytesConfigFileValidityChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileValidityChecked.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileValidityChecked.targetBytesFormat == "png"
            assert self.bytesConfigFileValidityChecked.targetBytesIsBinary == True

            checksum = self.bytesConfigFileValidityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileValidityChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileValidityChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileValidityChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileValidityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileValidityChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileValidityChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileValidityChecked, attrName)
            assert getattr(self.bytesConfigFileValidityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileValidityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileValidityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileValidityChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileValidityChecked.to_dict() == {}
            assert str(self.bytesConfigFileValidityChecked) == "class not conform"

            setattr(self.bytesConfigFileValidityChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileValidityChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileValidityChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileValidityChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileValidityChecked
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

        for setTarget in (self.bytesConfigFileValidityChecked.set_target_from_file, self.bytesConfigFileValidityChecked.set_target_from_instance):
            self.bytesConfigFileValidityChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileValidityChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileValidityChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileValidityChecked.targetConfigIsValid == True
            assert self.bytesConfigFileValidityChecked.targetConfigFormat == "bytes"
            assert self.bytesConfigFileValidityChecked.targetConfigIsComplete == True

            checksum = self.bytesConfigFileValidityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileValidityChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileValidityChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileValidityChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileValidityChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileValidityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileValidityChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileValidityChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileValidityChecked, attrName)
            assert getattr(self.bytesConfigFileValidityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileValidityChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileValidityChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileValidityChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileValidityChecked.to_dict() == {}
            assert str(self.bytesConfigFileValidityChecked) == "class not conform"

            setattr(self.bytesConfigFileValidityChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileValidityChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileValidityChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileValidityChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileValidityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileValidityChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileValidityChecked.to_dict()
        checksum = self.bytesConfigFileValidityChecked.checksum

        assert self.bytesConfigFileValidityChecked.update("not_a_dict") == False
        assert self.bytesConfigFileValidityChecked.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileValidityChecked.from_dict("not_a_dict") == False
        assert self.bytesConfigFileValidityChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileValidityChecked.checksum == checksum

        with mock.patch.object(ConfigFileValidityChecked, "to_dict", return_value=False):
            assert self.bytesConfigFileValidityChecked.to_dict() == {}
        with mock.patch.object(ConfigFileValidityChecked, "from_dict", return_value=False):
            assert self.bytesConfigFileValidityChecked.from_dict(data) == False
        with mock.patch.object(ConfigFileValidityChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileValidityChecked.check_attributes_conformity() == False

        self.bytesConfigFileValidityChecked.lock()
        assert self.bytesConfigFileValidityChecked.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileValidityChecked.from_dict(data) == False
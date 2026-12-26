"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsUpdated import *

class Test_bytesConfigFileTagsUpdated_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileTagsUpdated

            attribute:
                bytesConfigFileTagsUpdated: class to test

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
        self.bytesConfigFileTagsUpdated = BytesConfigFileTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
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
            eventType="bytesConfigFileTagsEvent",
            event="bytes config file tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesConfigFileTagsUpdated)
        assert isinstance(self.bytesConfigFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, ClassTagsEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, ClassEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, Event)
        assert isinstance(self.bytesConfigFileTagsUpdated, MainClass)
        assert isinstance(self.bytesConfigFileTagsUpdated, Exception)

        assert self.bytesConfigFileTagsUpdated.id == 1
        assert self.bytesConfigFileTagsUpdated.tagAction == "updated"
        assert self.bytesConfigFileTagsUpdated.targetTag == "production"
        assert self.bytesConfigFileTagsUpdated.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileTagsUpdated.targetFileName == "report.bin"
        assert self.bytesConfigFileTagsUpdated.targetFileSize == 100
        assert self.bytesConfigFileTagsUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileTagsUpdated.targetId == 42
        assert self.bytesConfigFileTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileTagsUpdated.eventType == "bytesConfigFileTagsEvent"
        assert self.bytesConfigFileTagsUpdated.event == "bytes config file tags updated"
        assert self.bytesConfigFileTagsUpdated.classType == "BytesConfigFileTagsUpdated"
        assert self.bytesConfigFileTagsUpdated.className == "BytesConfigFileTagsUpdated"
        assert self.bytesConfigFileTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileTagsEvent"
        assert defaultEvt.event == "bytes config file tags updated"
        assert defaultEvt.classType == "BytesConfigFileTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileTagsUpdated):
            raise defaultEvt
        with self.assertRaises(FileTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileTagsUpdated.to_dict()
        createdEvent = BytesConfigFileTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileTagsUpdated.to_json()
        createdEvent = BytesConfigFileTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileTagsUpdated.to_bytes()
        createdEvent = BytesConfigFileTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileTagsUpdated.set_target_from_file, self.bytesConfigFileTagsUpdated.set_target_from_instance):
            self.bytesConfigFileTagsUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsUpdated.targetId == 55
            assert self.bytesConfigFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsUpdated.targetClassName == "CustomFile"
            assert self.bytesConfigFileTagsUpdated.targetClassId == 12
            assert self.bytesConfigFileTagsUpdated.targetClassCode == 0x120
            assert self.bytesConfigFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsUpdated.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileTagsUpdated.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileTagsUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileTagsUpdated.targetId == 55
            assert self.bytesConfigFileTagsUpdated.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileTagsUpdated.lock()
        assert self.bytesConfigFileTagsUpdated.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileTagsUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileTagsUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileTagsUpdated.update({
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
        assert self.bytesConfigFileTagsUpdated.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileTagsUpdated.targetFileName == "updated.bin"
        assert self.bytesConfigFileTagsUpdated.targetFileSize == 88
        assert self.bytesConfigFileTagsUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileTagsUpdated.targetId == 43
        assert self.bytesConfigFileTagsUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes config file tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsUpdated_identity",
            description="instance of bytes config file tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file tags updated event_identity",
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
                BytesConfigFileTagsUpdated.__init_from_dict__(instance.to_dict()),
                BytesConfigFileTagsUpdated.__init_from_json__(instance.to_json()),
                BytesConfigFileTagsUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileTagsUpdated, FileEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, FileTagsUpdated)
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesFileEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesFileTagsUpdated)
        assert isinstance(self.bytesConfigFileTagsUpdated, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, ConfigFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, ConfigFileTagsUpdated)
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsUpdated, BytesConfigFileTagsEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileTagsUpdated.set_target_from_file, self.bytesConfigFileTagsUpdated.set_target_from_instance):
            self.bytesConfigFileTagsUpdated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsUpdated.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileTagsUpdated.targetBytesFormat == "png"
            assert self.bytesConfigFileTagsUpdated.targetBytesIsBinary == True

            checksum = self.bytesConfigFileTagsUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagsUpdated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileTagsUpdated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagsUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileTagsUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagsUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileTagsUpdated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagsUpdated, attrName)
            assert getattr(self.bytesConfigFileTagsUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagsUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagsUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagsUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileTagsUpdated.to_dict() == {}
            assert str(self.bytesConfigFileTagsUpdated) == "class not conform"

            setattr(self.bytesConfigFileTagsUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagsUpdated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileTagsUpdated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileTagsUpdated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagsUpdated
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

        for setTarget in (self.bytesConfigFileTagsUpdated.set_target_from_file, self.bytesConfigFileTagsUpdated.set_target_from_instance):
            self.bytesConfigFileTagsUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsUpdated.targetConfigIsValid == True
            assert self.bytesConfigFileTagsUpdated.targetConfigFormat == "bytes"
            assert self.bytesConfigFileTagsUpdated.targetConfigIsComplete == True

            checksum = self.bytesConfigFileTagsUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagsUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileTagsUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagsUpdated, attrName, newValue)
            assert getattr(self.bytesConfigFileTagsUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagsUpdated, attrName, badValue)

            assert getattr(self.bytesConfigFileTagsUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagsUpdated, attrName)
            assert getattr(self.bytesConfigFileTagsUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagsUpdated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagsUpdated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagsUpdated.check_attributes_conformity() == False
            assert self.bytesConfigFileTagsUpdated.to_dict() == {}
            assert str(self.bytesConfigFileTagsUpdated) == "class not conform"

            setattr(self.bytesConfigFileTagsUpdated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagsUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileTagsUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileTagsUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagsUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileTagsUpdated.to_dict()
        checksum = self.bytesConfigFileTagsUpdated.checksum

        assert self.bytesConfigFileTagsUpdated.update("not_a_dict") == False
        assert self.bytesConfigFileTagsUpdated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileTagsUpdated.from_dict("not_a_dict") == False
        assert self.bytesConfigFileTagsUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagsUpdated.checksum == checksum

        with mock.patch.object(BytesFileTagsUpdated, "to_dict", return_value=False):
            assert self.bytesConfigFileTagsUpdated.to_dict() == {}
        with mock.patch.object(BytesFileTagsUpdated, "from_dict", return_value=False):
            assert self.bytesConfigFileTagsUpdated.from_dict(data) == False
        with mock.patch.object(BytesFileTagsUpdated, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileTagsUpdated.check_attributes_conformity() == False

        self.bytesConfigFileTagsUpdated.lock()
        assert self.bytesConfigFileTagsUpdated.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagsUpdated.from_dict(data) == False
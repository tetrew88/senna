"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileActivated import *

class Test_bytesConfigFileActivated_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileActivated

            attribute:
                bytesConfigFileActivated: class to test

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
        self.bytesConfigFileActivated = BytesConfigFileActivated(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="bytesConfigFileActivated",
            event="bytes config file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileActivated, BytesConfigFileActivated)
        assert isinstance(self.bytesConfigFileActivated, FileStateChanged)
        assert isinstance(self.bytesConfigFileActivated, FileStateEvent)
        assert isinstance(self.bytesConfigFileActivated, ClassStateEvent)
        assert isinstance(self.bytesConfigFileActivated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileActivated, ClassEvent)
        assert isinstance(self.bytesConfigFileActivated, Event)
        assert isinstance(self.bytesConfigFileActivated, MainClass)
        assert isinstance(self.bytesConfigFileActivated, Exception)

        assert self.bytesConfigFileActivated.id == 1
        assert self.bytesConfigFileActivated.stateName == "isActive"
        assert self.bytesConfigFileActivated.oldState == "False"
        assert self.bytesConfigFileActivated.newState == "True"
        assert self.bytesConfigFileActivated.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileActivated.targetFileName == "report.bin"
        assert self.bytesConfigFileActivated.targetFileSize == 100
        assert self.bytesConfigFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileActivated.targetId == 42
        assert self.bytesConfigFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileActivated.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileActivated.targetClassId == 10
        assert self.bytesConfigFileActivated.targetClassCode == 0x100
        assert self.bytesConfigFileActivated.eventType == "bytesConfigFileActivated"
        assert self.bytesConfigFileActivated.event == "bytes config file activated"
        assert self.bytesConfigFileActivated.classType == "BytesConfigFileActivated"
        assert self.bytesConfigFileActivated.className == "BytesConfigFileActivated"
        assert self.bytesConfigFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = BytesConfigFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "bytesConfigFileStateEvent"
        assert defaultFileActivated.event == "bytes config file activated"
        assert defaultFileActivated.classType == "BytesConfigFileActivated"
        assert defaultFileActivated.className == "BytesConfigFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(BytesConfigFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            BytesConfigFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileActivated.to_dict()
        createdEvent = BytesConfigFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesConfigFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileActivated.to_json()
        createdEvent = BytesConfigFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileActivated.id
        assert createdEvent.stateName == self.bytesConfigFileActivated.stateName
        assert createdEvent.oldState == self.bytesConfigFileActivated.oldState
        assert createdEvent.newState == self.bytesConfigFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileActivated.to_bytes()
        createdEvent = BytesConfigFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileActivated.id
        assert createdEvent.stateName == self.bytesConfigFileActivated.stateName
        assert createdEvent.oldState == self.bytesConfigFileActivated.oldState
        assert createdEvent.newState == self.bytesConfigFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileActivated.set_target_from_file, self.bytesConfigFileActivated.set_target_from_instance):
            self.bytesConfigFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileActivated.targetId == 55
            assert self.bytesConfigFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileActivated.targetClassName == "CustomFile"
            assert self.bytesConfigFileActivated.targetClassId == 12
            assert self.bytesConfigFileActivated.targetClassCode == 0x120
            assert self.bytesConfigFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileActivated.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileActivated.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileActivated.targetId == 55
            assert self.bytesConfigFileActivated.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileActivated.lock()
        assert self.bytesConfigFileActivated.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileActivated.update({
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
        assert self.bytesConfigFileActivated.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileActivated.targetFileName == "updated.bin"
        assert self.bytesConfigFileActivated.targetFileSize == 88
        assert self.bytesConfigFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileActivated.targetId == 43
        assert self.bytesConfigFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            eventType="fileStateEvent_identity",
            event="bytes config file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of bytes config file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file activated event_identity",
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
                BytesConfigFileActivated.__init_from_dict__(instance.to_dict()),
                BytesConfigFileActivated.__init_from_json__(instance.to_json()),
                BytesConfigFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileActivated, FileEvent)
        assert isinstance(self.bytesConfigFileActivated, FileStateEvent)
        assert isinstance(self.bytesConfigFileActivated, FileStateChanged)
        assert isinstance(self.bytesConfigFileActivated, FileActivated)
        assert isinstance(self.bytesConfigFileActivated, BytesFileEvent)
        assert isinstance(self.bytesConfigFileActivated, BytesFileStateEvent)
        assert isinstance(self.bytesConfigFileActivated, BytesFileStateChanged)
        assert isinstance(self.bytesConfigFileActivated, BytesFileActivated)
        assert isinstance(self.bytesConfigFileActivated, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileActivated, ConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileActivated, ConfigFileStateChanged)
        assert isinstance(self.bytesConfigFileActivated, ConfigFileActivated)
        assert isinstance(self.bytesConfigFileActivated, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileActivated, BytesConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileActivated, BytesConfigFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileActivated.set_target_from_file, self.bytesConfigFileActivated.set_target_from_instance):
            self.bytesConfigFileActivated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileActivated.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileActivated.targetBytesFormat == "png"
            assert self.bytesConfigFileActivated.targetBytesIsBinary == True

            checksum = self.bytesConfigFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileActivated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileActivated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileActivated, attrName, newValue)
            assert getattr(self.bytesConfigFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileActivated, attrName, badValue)

            assert getattr(self.bytesConfigFileActivated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileActivated, attrName)
            assert getattr(self.bytesConfigFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileActivated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileActivated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileActivated.check_attributes_conformity() == False
            assert self.bytesConfigFileActivated.to_dict() == {}
            assert str(self.bytesConfigFileActivated) == "class not conform"

            setattr(self.bytesConfigFileActivated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileActivated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileActivated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileActivated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileActivated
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

        for setTarget in (self.bytesConfigFileActivated.set_target_from_file, self.bytesConfigFileActivated.set_target_from_instance):
            self.bytesConfigFileActivated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileActivated.targetConfigIsValid == True
            assert self.bytesConfigFileActivated.targetConfigFormat == "bytes"
            assert self.bytesConfigFileActivated.targetConfigIsComplete == True

            checksum = self.bytesConfigFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileActivated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileActivated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileActivated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileActivated, attrName, newValue)
            assert getattr(self.bytesConfigFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileActivated, attrName, badValue)

            assert getattr(self.bytesConfigFileActivated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileActivated, attrName)
            assert getattr(self.bytesConfigFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileActivated, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileActivated, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileActivated.check_attributes_conformity() == False
            assert self.bytesConfigFileActivated.to_dict() == {}
            assert str(self.bytesConfigFileActivated) == "class not conform"

            setattr(self.bytesConfigFileActivated, f"_{attrName}", goodValue)
            assert self.bytesConfigFileActivated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileActivated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileActivated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileActivated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileActivated.to_dict()
        checksum = self.bytesConfigFileActivated.checksum

        assert self.bytesConfigFileActivated.update("not_a_dict") == False
        assert self.bytesConfigFileActivated.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileActivated.from_dict("not_a_dict") == False
        assert self.bytesConfigFileActivated.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileActivated.checksum == checksum

        with mock.patch.object(BytesFileActivated, "to_dict", return_value=False):
            assert self.bytesConfigFileActivated.to_dict() == {}
        with mock.patch.object(BytesFileActivated, "from_dict", return_value=False):
            assert self.bytesConfigFileActivated.from_dict(data) == False
        with mock.patch.object(BytesFileActivated, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileActivated.check_attributes_conformity() == False

        self.bytesConfigFileActivated.lock()
        assert self.bytesConfigFileActivated.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileActivated.from_dict(data) == False
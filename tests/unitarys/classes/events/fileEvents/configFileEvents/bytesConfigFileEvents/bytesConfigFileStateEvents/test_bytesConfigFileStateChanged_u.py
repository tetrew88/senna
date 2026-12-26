"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateChanged import *

class Test_bytesConfigFileStateChanged_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileStateChanged

            attribute:
                bytesConfigFileStateChanged: class to test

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
        self.bytesConfigFileStateChanged = BytesConfigFileStateChanged(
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
            eventType="bytesConfigFileStateChanged",
            event="bytes config file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileStateChanged, BytesConfigFileStateChanged)
        assert isinstance(self.bytesConfigFileStateChanged, FileStateEvent)
        assert isinstance(self.bytesConfigFileStateChanged, ClassStateEvent)
        assert isinstance(self.bytesConfigFileStateChanged, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateChanged, ClassEvent)
        assert isinstance(self.bytesConfigFileStateChanged, Event)
        assert isinstance(self.bytesConfigFileStateChanged, MainClass)
        assert isinstance(self.bytesConfigFileStateChanged, Exception)

        assert self.bytesConfigFileStateChanged.id == 1
        assert self.bytesConfigFileStateChanged.stateName == "isActive"
        assert self.bytesConfigFileStateChanged.oldState == "False"
        assert self.bytesConfigFileStateChanged.newState == "True"
        assert self.bytesConfigFileStateChanged.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileStateChanged.targetFileName == "report.bin"
        assert self.bytesConfigFileStateChanged.targetFileSize == 100
        assert self.bytesConfigFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileStateChanged.targetId == 42
        assert self.bytesConfigFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileStateChanged.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileStateChanged.targetClassId == 10
        assert self.bytesConfigFileStateChanged.targetClassCode == 0x100
        assert self.bytesConfigFileStateChanged.eventType == "bytesConfigFileStateChanged"
        assert self.bytesConfigFileStateChanged.event == "bytes config file state changed"
        assert self.bytesConfigFileStateChanged.classType == "BytesConfigFileStateChanged"
        assert self.bytesConfigFileStateChanged.className == "BytesConfigFileStateChanged"
        assert self.bytesConfigFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = BytesConfigFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "bytesConfigFileStateEvent"
        assert defaultFileStateChanged.event == "bytes config file state changed"
        assert defaultFileStateChanged.classType == "BytesConfigFileStateChanged"
        assert defaultFileStateChanged.className == "BytesConfigFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(BytesConfigFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileStateChanged.to_dict()
        createdEvent = BytesConfigFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileStateChanged)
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
        assert createdEvent.eventType == "bytesConfigFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileStateChanged.to_json()
        createdEvent = BytesConfigFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileStateChanged.id
        assert createdEvent.stateName == self.bytesConfigFileStateChanged.stateName
        assert createdEvent.oldState == self.bytesConfigFileStateChanged.oldState
        assert createdEvent.newState == self.bytesConfigFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileStateChanged.to_bytes()
        createdEvent = BytesConfigFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesConfigFileStateChanged.id
        assert createdEvent.stateName == self.bytesConfigFileStateChanged.stateName
        assert createdEvent.oldState == self.bytesConfigFileStateChanged.oldState
        assert createdEvent.newState == self.bytesConfigFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileStateChanged.set_target_from_file, self.bytesConfigFileStateChanged.set_target_from_instance):
            self.bytesConfigFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateChanged.targetId == 55
            assert self.bytesConfigFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateChanged.targetClassName == "CustomFile"
            assert self.bytesConfigFileStateChanged.targetClassId == 12
            assert self.bytesConfigFileStateChanged.targetClassCode == 0x120
            assert self.bytesConfigFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateChanged.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileStateChanged.targetId == 55
            assert self.bytesConfigFileStateChanged.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileStateChanged.lock()
        assert self.bytesConfigFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileStateChanged.update({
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
        assert self.bytesConfigFileStateChanged.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileStateChanged.targetFileName == "updated.bin"
        assert self.bytesConfigFileStateChanged.targetFileSize == 88
        assert self.bytesConfigFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileStateChanged.targetId == 43
        assert self.bytesConfigFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="bytes config file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of bytes config file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file state changed event_identity",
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
                BytesConfigFileStateChanged.__init_from_dict__(instance.to_dict()),
                BytesConfigFileStateChanged.__init_from_json__(instance.to_json()),
                BytesConfigFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileStateChanged, FileEvent)
        assert isinstance(self.bytesConfigFileStateChanged, FileStateEvent)
        assert isinstance(self.bytesConfigFileStateChanged, FileStateChanged)
        assert isinstance(self.bytesConfigFileStateChanged, BytesFileEvent)
        assert isinstance(self.bytesConfigFileStateChanged, BytesFileStateEvent)
        assert isinstance(self.bytesConfigFileStateChanged, BytesFileStateChanged)
        assert isinstance(self.bytesConfigFileStateChanged, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateChanged, ConfigFileStateEvent)
        assert isinstance(self.bytesConfigFileStateChanged, ConfigFileStateChanged)
        assert isinstance(self.bytesConfigFileStateChanged, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileStateChanged, BytesConfigFileStateEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileStateChanged.set_target_from_file, self.bytesConfigFileStateChanged.set_target_from_instance):
            self.bytesConfigFileStateChanged.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateChanged.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileStateChanged.targetBytesFormat == "png"
            assert self.bytesConfigFileStateChanged.targetBytesIsBinary == True

            checksum = self.bytesConfigFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStateChanged.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileStateChanged()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStateChanged, attrName, newValue)
            assert getattr(self.bytesConfigFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStateChanged, attrName, badValue)

            assert getattr(self.bytesConfigFileStateChanged, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStateChanged, attrName)
            assert getattr(self.bytesConfigFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStateChanged.check_attributes_conformity() == False
            assert self.bytesConfigFileStateChanged.to_dict() == {}
            assert str(self.bytesConfigFileStateChanged) == "class not conform"

            setattr(self.bytesConfigFileStateChanged, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStateChanged.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileStateChanged.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileStateChanged.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStateChanged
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

        for setTarget in (self.bytesConfigFileStateChanged.set_target_from_file, self.bytesConfigFileStateChanged.set_target_from_instance):
            self.bytesConfigFileStateChanged.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileStateChanged.targetConfigIsValid == True
            assert self.bytesConfigFileStateChanged.targetConfigFormat == "bytes"
            assert self.bytesConfigFileStateChanged.targetConfigIsComplete == True

            checksum = self.bytesConfigFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileStateChanged.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileStateChanged()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileStateChanged(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileStateChanged, attrName, newValue)
            assert getattr(self.bytesConfigFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileStateChanged, attrName, badValue)

            assert getattr(self.bytesConfigFileStateChanged, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileStateChanged, attrName)
            assert getattr(self.bytesConfigFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileStateChanged.check_attributes_conformity() == False
            assert self.bytesConfigFileStateChanged.to_dict() == {}
            assert str(self.bytesConfigFileStateChanged) == "class not conform"

            setattr(self.bytesConfigFileStateChanged, f"_{attrName}", goodValue)
            assert self.bytesConfigFileStateChanged.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileStateChanged.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileStateChanged.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileStateChanged
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileStateChanged.to_dict()
        checksum = self.bytesConfigFileStateChanged.checksum

        assert self.bytesConfigFileStateChanged.update("not_a_dict") == False
        assert self.bytesConfigFileStateChanged.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileStateChanged.from_dict("not_a_dict") == False
        assert self.bytesConfigFileStateChanged.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStateChanged.checksum == checksum

        with mock.patch.object(BytesFileStateChanged, "to_dict", return_value=False):
            assert self.bytesConfigFileStateChanged.to_dict() == {}
        with mock.patch.object(BytesFileStateChanged, "from_dict", return_value=False):
            assert self.bytesConfigFileStateChanged.from_dict(data) == False
        with mock.patch.object(BytesFileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileStateChanged.check_attributes_conformity() == False

        self.bytesConfigFileStateChanged.lock()
        assert self.bytesConfigFileStateChanged.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileStateChanged.from_dict(data) == False
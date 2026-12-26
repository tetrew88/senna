"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileExpired import *

class Test_bytesConfigFileExpired_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileExpired

            attribute:
                bytesConfigFileExpired: class to test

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
        self.bytesConfigFileExpired = BytesConfigFileExpired(
            id=1,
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
            eventType="bytesConfigFileExpired",
            event="bytes config file expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesConfigFileExpired, BytesConfigFileExpired)
        assert isinstance(self.bytesConfigFileExpired, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileExpired, ClassLifeCycleEvent)
        assert isinstance(self.bytesConfigFileExpired, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileExpired, ClassEvent)
        assert isinstance(self.bytesConfigFileExpired, Event)
        assert isinstance(self.bytesConfigFileExpired, MainClass)
        assert isinstance(self.bytesConfigFileExpired, Exception)

        assert self.bytesConfigFileExpired.id == 1
        assert self.bytesConfigFileExpired.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileExpired.targetFileName == "report.bin"
        assert self.bytesConfigFileExpired.targetFileSize == 100
        assert self.bytesConfigFileExpired.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileExpired.targetId == 42
        assert self.bytesConfigFileExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileExpired.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileExpired.targetClassId == 10
        assert self.bytesConfigFileExpired.targetClassCode == 0x100
        assert self.bytesConfigFileExpired.eventType == "bytesConfigFileExpired"
        assert self.bytesConfigFileExpired.event == "bytes config file expired"
        assert self.bytesConfigFileExpired.classType == "BytesConfigFileExpired"
        assert self.bytesConfigFileExpired.className == "BytesConfigFileExpired"
        assert self.bytesConfigFileExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileExpired = BytesConfigFileExpired(readOnly=False)
        assert defaultFileExpired.id == 0
        assert defaultFileExpired.targetId == 0
        assert defaultFileExpired.targetClassUuid == ""
        assert defaultFileExpired.eventType == "bytesConfigFileLifeCycleEvent"
        assert defaultFileExpired.event == "bytes config file expired"
        assert defaultFileExpired.classType == "BytesConfigFileExpired"
        assert defaultFileExpired.className == "BytesConfigFileExpired"
        assert defaultFileExpired.isConform == True

        with self.assertRaises(BytesConfigFileExpired):
            raise defaultFileExpired
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassEvent):
            raise defaultFileExpired
        with self.assertRaises(Event):
            raise defaultFileExpired

        with self.assertRaises(TypeError):
            BytesConfigFileExpired(id="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileExpired.to_dict()
        createdEvent = BytesConfigFileExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "bytesConfigFileExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileExpired.to_json()
        createdEvent = BytesConfigFileExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileExpired.id
        assert createdEvent.targetId == self.bytesConfigFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileExpired.to_bytes()
        createdEvent = BytesConfigFileExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.bytesConfigFileExpired.id
        assert createdEvent.targetId == self.bytesConfigFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesConfigFileExpired.set_target_from_file, self.bytesConfigFileExpired.set_target_from_instance):
            self.bytesConfigFileExpired.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileExpired.targetId == 55
            assert self.bytesConfigFileExpired.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileExpired.targetClassName == "CustomFile"
            assert self.bytesConfigFileExpired.targetClassId == 12
            assert self.bytesConfigFileExpired.targetClassCode == 0x120
            assert self.bytesConfigFileExpired.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileExpired.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileExpired.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileExpired.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileExpired.targetId == 55
            assert self.bytesConfigFileExpired.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileExpired.lock()
        assert self.bytesConfigFileExpired.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileExpired.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileExpired.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileExpired.update({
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
        assert self.bytesConfigFileExpired.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileExpired.targetFileName == "updated.bin"
        assert self.bytesConfigFileExpired.targetFileSize == 88
        assert self.bytesConfigFileExpired.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileExpired.targetId == 43
        assert self.bytesConfigFileExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileExpired(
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
            eventType="fileLifeCycleEvent_identity",
            event="bytes config file expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExpired_identity",
            description="instance of bytes config file expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file expired event_identity",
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
                BytesConfigFileExpired.__init_from_dict__(instance.to_dict()),
                BytesConfigFileExpired.__init_from_json__(instance.to_json()),
                BytesConfigFileExpired.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileExpired, FileEvent)
        assert isinstance(self.bytesConfigFileExpired, FileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileExpired, FileExpired)
        assert isinstance(self.bytesConfigFileExpired, BytesFileEvent)
        assert isinstance(self.bytesConfigFileExpired, BytesFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileExpired, BytesFileExpired)
        assert isinstance(self.bytesConfigFileExpired, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileExpired, ConfigFileLifeCycleEvent)
        assert isinstance(self.bytesConfigFileExpired, ConfigFileExpired)
        assert isinstance(self.bytesConfigFileExpired, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileExpired, BytesConfigFileLifeCycleEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileExpired.set_target_from_file, self.bytesConfigFileExpired.set_target_from_instance):
            self.bytesConfigFileExpired.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileExpired.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileExpired.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileExpired.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileExpired.targetBytesFormat == "png"
            assert self.bytesConfigFileExpired.targetBytesIsBinary == True

            checksum = self.bytesConfigFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileExpired.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileExpired()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileExpired, attrName, newValue)
            assert getattr(self.bytesConfigFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileExpired, attrName, badValue)

            assert getattr(self.bytesConfigFileExpired, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileExpired, attrName)
            assert getattr(self.bytesConfigFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileExpired, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileExpired, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileExpired.check_attributes_conformity() == False
            assert self.bytesConfigFileExpired.to_dict() == {}
            assert str(self.bytesConfigFileExpired) == "class not conform"

            setattr(self.bytesConfigFileExpired, f"_{attrName}", goodValue)
            assert self.bytesConfigFileExpired.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileExpired.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileExpired.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileExpired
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

        for setTarget in (self.bytesConfigFileExpired.set_target_from_file, self.bytesConfigFileExpired.set_target_from_instance):
            self.bytesConfigFileExpired.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileExpired.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileExpired.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileExpired.targetConfigIsValid == True
            assert self.bytesConfigFileExpired.targetConfigFormat == "bytes"
            assert self.bytesConfigFileExpired.targetConfigIsComplete == True

            checksum = self.bytesConfigFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileExpired.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileExpired()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileExpired(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileExpired, attrName, newValue)
            assert getattr(self.bytesConfigFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileExpired, attrName, badValue)

            assert getattr(self.bytesConfigFileExpired, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileExpired, attrName)
            assert getattr(self.bytesConfigFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileExpired, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileExpired, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileExpired.check_attributes_conformity() == False
            assert self.bytesConfigFileExpired.to_dict() == {}
            assert str(self.bytesConfigFileExpired) == "class not conform"

            setattr(self.bytesConfigFileExpired, f"_{attrName}", goodValue)
            assert self.bytesConfigFileExpired.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileExpired.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileExpired.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileExpired
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileExpired.to_dict()
        checksum = self.bytesConfigFileExpired.checksum

        assert self.bytesConfigFileExpired.update("not_a_dict") == False
        assert self.bytesConfigFileExpired.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileExpired.from_dict("not_a_dict") == False
        assert self.bytesConfigFileExpired.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileExpired.checksum == checksum

        with mock.patch.object(BytesFileExpired, "to_dict", return_value=False):
            assert self.bytesConfigFileExpired.to_dict() == {}
        with mock.patch.object(BytesFileExpired, "from_dict", return_value=False):
            assert self.bytesConfigFileExpired.from_dict(data) == False
        with mock.patch.object(BytesFileExpired, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileExpired.check_attributes_conformity() == False

        self.bytesConfigFileExpired.lock()
        assert self.bytesConfigFileExpired.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileExpired.from_dict(data) == False
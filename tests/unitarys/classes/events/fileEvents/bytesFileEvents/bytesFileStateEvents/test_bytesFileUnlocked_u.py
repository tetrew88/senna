"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileUnlocked import *

class Test_bytesFileUnlocked_u(unittest.TestCase):
    """
        testing class of the BytesFileUnlocked

            attribute:
                bytesFileUnlocked: class to test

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
        self.bytesFileUnlocked = BytesFileUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesFileUnlocked",
            event="bytes file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileUnlocked, BytesFileUnlocked)
        assert isinstance(self.bytesFileUnlocked, FileStateChanged)
        assert isinstance(self.bytesFileUnlocked, FileStateEvent)
        assert isinstance(self.bytesFileUnlocked, ClassStateEvent)
        assert isinstance(self.bytesFileUnlocked, BytesFileEvent)
        assert isinstance(self.bytesFileUnlocked, ClassEvent)
        assert isinstance(self.bytesFileUnlocked, Event)
        assert isinstance(self.bytesFileUnlocked, MainClass)
        assert isinstance(self.bytesFileUnlocked, Exception)

        assert self.bytesFileUnlocked.id == 1
        assert self.bytesFileUnlocked.stateName == "readOnly"
        assert self.bytesFileUnlocked.oldState == "True"
        assert self.bytesFileUnlocked.newState == "False"
        assert self.bytesFileUnlocked.targetFilePath == "data/report.bin"
        assert self.bytesFileUnlocked.targetFileName == "report.bin"
        assert self.bytesFileUnlocked.targetFileSize == 100
        assert self.bytesFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileUnlocked.targetId == 42
        assert self.bytesFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileUnlocked.targetClassName == "TestTargetFile"
        assert self.bytesFileUnlocked.targetClassId == 10
        assert self.bytesFileUnlocked.targetClassCode == 0x100
        assert self.bytesFileUnlocked.eventType == "bytesFileUnlocked"
        assert self.bytesFileUnlocked.event == "bytes file unlocked"
        assert self.bytesFileUnlocked.classType == "BytesFileUnlocked"
        assert self.bytesFileUnlocked.className == "BytesFileUnlocked"
        assert self.bytesFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = BytesFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "bytesFileStateEvent"
        assert defaultFileUnlocked.event == "bytes file unlocked"
        assert defaultFileUnlocked.classType == "BytesFileUnlocked"
        assert defaultFileUnlocked.className == "BytesFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(BytesFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(BytesFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            BytesFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            BytesFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileUnlocked.to_dict()
        createdEvent = BytesFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "bytesFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileUnlocked.to_json()
        createdEvent = BytesFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileUnlocked.id
        assert createdEvent.stateName == self.bytesFileUnlocked.stateName
        assert createdEvent.oldState == self.bytesFileUnlocked.oldState
        assert createdEvent.newState == self.bytesFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileUnlocked.to_bytes()
        createdEvent = BytesFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileUnlocked.id
        assert createdEvent.stateName == self.bytesFileUnlocked.stateName
        assert createdEvent.oldState == self.bytesFileUnlocked.oldState
        assert createdEvent.newState == self.bytesFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.bytesFileUnlocked.set_target_from_file, self.bytesFileUnlocked.set_target_from_instance):
            self.bytesFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileUnlocked.targetId == 55
            assert self.bytesFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileUnlocked.targetClassName == "CustomFile"
            assert self.bytesFileUnlocked.targetClassId == 12
            assert self.bytesFileUnlocked.targetClassCode == 0x120
            assert self.bytesFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.bytesFileUnlocked.targetFileName == sourceFile.fileName
            assert self.bytesFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.bytesFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileUnlocked.targetId == 55
            assert self.bytesFileUnlocked.targetFileSize == sourceFile.fileSize

        self.bytesFileUnlocked.lock()
        assert self.bytesFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.bytesFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileUnlocked.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetFilePath": "data/updated.bin",
            "targetFileName": "updated.bin",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.bytesFileUnlocked.targetFilePath == "data/updated.bin"
        assert self.bytesFileUnlocked.targetFileName == "updated.bin"
        assert self.bytesFileUnlocked.targetFileSize == 88
        assert self.bytesFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileUnlocked.targetId == 43
        assert self.bytesFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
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
            event="bytes file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of bytes file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file unlocked event_identity",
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
                BytesFileUnlocked.__init_from_dict__(instance.to_dict()),
                BytesFileUnlocked.__init_from_json__(instance.to_json()),
                BytesFileUnlocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileUnlocked, FileEvent)
        assert isinstance(self.bytesFileUnlocked, FileStateEvent)
        assert isinstance(self.bytesFileUnlocked, FileStateChanged)
        assert isinstance(self.bytesFileUnlocked, FileUnlocked)
        assert isinstance(self.bytesFileUnlocked, BytesFileEvent)
        assert isinstance(self.bytesFileUnlocked, BytesFileStateEvent)
        assert isinstance(self.bytesFileUnlocked, BytesFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileUnlocked.set_target_from_file, self.bytesFileUnlocked.set_target_from_instance):
            self.bytesFileUnlocked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.bytesFileUnlocked.targetBytesIsAnalyzed == True
            assert self.bytesFileUnlocked.targetBytesFormat == "png"
            assert self.bytesFileUnlocked.targetBytesIsBinary == True

            checksum = self.bytesFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileUnlocked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileUnlocked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileUnlocked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileUnlocked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileUnlocked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileUnlocked, attrName, newValue)
            assert getattr(self.bytesFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileUnlocked, attrName, badValue)

            assert getattr(self.bytesFileUnlocked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileUnlocked, attrName)
            assert getattr(self.bytesFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.bytesFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.bytesFileUnlocked.check_attributes_conformity() == False
            assert self.bytesFileUnlocked.to_dict() == {}
            assert str(self.bytesFileUnlocked) == "class not conform"

            setattr(self.bytesFileUnlocked, f"_{attrName}", goodValue)
            assert self.bytesFileUnlocked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileUnlocked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileUnlocked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileUnlocked
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileUnlocked.to_dict()
        checksum = self.bytesFileUnlocked.checksum

        assert self.bytesFileUnlocked.update("not_a_dict") == False
        assert self.bytesFileUnlocked.update({"unknownKey": 1}) == False
        assert self.bytesFileUnlocked.from_dict("not_a_dict") == False
        assert self.bytesFileUnlocked.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileUnlocked.checksum == checksum

        with mock.patch.object(FileUnlocked, "to_dict", return_value=False):
            assert self.bytesFileUnlocked.to_dict() == {}
        with mock.patch.object(FileUnlocked, "from_dict", return_value=False):
            assert self.bytesFileUnlocked.from_dict(data) == False
        with mock.patch.object(FileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.bytesFileUnlocked.check_attributes_conformity() == False

        self.bytesFileUnlocked.lock()
        assert self.bytesFileUnlocked.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileUnlocked.from_dict(data) == False

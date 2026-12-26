"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileLocked import *

class Test_bytesFileLocked_u(unittest.TestCase):
    """
        testing class of the BytesFileLocked

            attribute:
                bytesFileLocked: class to test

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
        self.bytesFileLocked = BytesFileLocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="bytesFileLocked",
            event="bytes file locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileLocked, BytesFileLocked)
        assert isinstance(self.bytesFileLocked, FileStateChanged)
        assert isinstance(self.bytesFileLocked, FileStateEvent)
        assert isinstance(self.bytesFileLocked, ClassStateEvent)
        assert isinstance(self.bytesFileLocked, BytesFileEvent)
        assert isinstance(self.bytesFileLocked, ClassEvent)
        assert isinstance(self.bytesFileLocked, Event)
        assert isinstance(self.bytesFileLocked, MainClass)
        assert isinstance(self.bytesFileLocked, Exception)

        assert self.bytesFileLocked.id == 1
        assert self.bytesFileLocked.stateName == "readOnly"
        assert self.bytesFileLocked.oldState == "False"
        assert self.bytesFileLocked.newState == "True"
        assert self.bytesFileLocked.targetFilePath == "data/report.bin"
        assert self.bytesFileLocked.targetFileName == "report.bin"
        assert self.bytesFileLocked.targetFileSize == 100
        assert self.bytesFileLocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileLocked.targetId == 42
        assert self.bytesFileLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileLocked.targetClassName == "TestTargetFile"
        assert self.bytesFileLocked.targetClassId == 10
        assert self.bytesFileLocked.targetClassCode == 0x100
        assert self.bytesFileLocked.eventType == "bytesFileLocked"
        assert self.bytesFileLocked.event == "bytes file locked"
        assert self.bytesFileLocked.classType == "BytesFileLocked"
        assert self.bytesFileLocked.className == "BytesFileLocked"
        assert self.bytesFileLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileLocked = BytesFileLocked(readOnly=False)
        assert defaultFileLocked.id == 0
        assert defaultFileLocked.stateName == "readOnly"
        assert defaultFileLocked.oldState == "False"
        assert defaultFileLocked.newState == "True"
        assert defaultFileLocked.targetId == 0
        assert defaultFileLocked.targetClassUuid == ""
        assert defaultFileLocked.eventType == "bytesFileStateEvent"
        assert defaultFileLocked.event == "bytes file locked"
        assert defaultFileLocked.classType == "BytesFileLocked"
        assert defaultFileLocked.className == "BytesFileLocked"
        assert defaultFileLocked.isConform == True

        with self.assertRaises(BytesFileLocked):
            raise defaultFileLocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileLocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileLocked
        with self.assertRaises(BytesFileEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassEvent):
            raise defaultFileLocked
        with self.assertRaises(Event):
            raise defaultFileLocked

        with self.assertRaises(TypeError):
            BytesFileLocked(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileLocked(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileLocked(newState=123)
        with self.assertRaises(TypeError):
            BytesFileLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileLocked.to_dict()
        createdEvent = BytesFileLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileLocked)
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
        assert createdEvent.eventType == "bytesFileLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileLocked.to_json()
        createdEvent = BytesFileLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileLocked.id
        assert createdEvent.stateName == self.bytesFileLocked.stateName
        assert createdEvent.oldState == self.bytesFileLocked.oldState
        assert createdEvent.newState == self.bytesFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileLocked.to_bytes()
        createdEvent = BytesFileLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileLocked.id
        assert createdEvent.stateName == self.bytesFileLocked.stateName
        assert createdEvent.oldState == self.bytesFileLocked.oldState
        assert createdEvent.newState == self.bytesFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileLocked.set_target_from_file, self.bytesFileLocked.set_target_from_instance):
            self.bytesFileLocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileLocked.targetId == 55
            assert self.bytesFileLocked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileLocked.targetClassName == "CustomFile"
            assert self.bytesFileLocked.targetClassId == 12
            assert self.bytesFileLocked.targetClassCode == 0x120
            assert self.bytesFileLocked.targetFilePath == sourceFile.filePath
            assert self.bytesFileLocked.targetFileName == sourceFile.fileName
            assert self.bytesFileLocked.targetFileSize == sourceFile.fileSize
            assert self.bytesFileLocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileLocked.targetId == 55
            assert self.bytesFileLocked.targetFileSize == sourceFile.fileSize

        self.bytesFileLocked.lock()
        assert self.bytesFileLocked.set_target_from_file(sourceFile) == False
        assert self.bytesFileLocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileLocked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileLocked.update({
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
        assert self.bytesFileLocked.targetFilePath == "data/updated.bin"
        assert self.bytesFileLocked.targetFileName == "updated.bin"
        assert self.bytesFileLocked.targetFileSize == 88
        assert self.bytesFileLocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileLocked.targetId == 43
        assert self.bytesFileLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="bytes file locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLocked_identity",
            description="instance of bytes file locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file locked event_identity",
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
                BytesFileLocked.__init_from_dict__(instance.to_dict()),
                BytesFileLocked.__init_from_json__(instance.to_json()),
                BytesFileLocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileLocked, FileEvent)
        assert isinstance(self.bytesFileLocked, FileStateEvent)
        assert isinstance(self.bytesFileLocked, FileStateChanged)
        assert isinstance(self.bytesFileLocked, FileLocked)
        assert isinstance(self.bytesFileLocked, BytesFileEvent)
        assert isinstance(self.bytesFileLocked, BytesFileStateEvent)
        assert isinstance(self.bytesFileLocked, BytesFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileLocked.set_target_from_file, self.bytesFileLocked.set_target_from_instance):
            self.bytesFileLocked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileLocked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileLocked.targetFilePath == sourceFile.filePath
            assert self.bytesFileLocked.targetBytesIsAnalyzed == True
            assert self.bytesFileLocked.targetBytesFormat == "png"
            assert self.bytesFileLocked.targetBytesIsBinary == True

            checksum = self.bytesFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileLocked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileLocked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileLocked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileLocked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileLocked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileLocked, attrName, newValue)
            assert getattr(self.bytesFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileLocked, attrName, badValue)

            assert getattr(self.bytesFileLocked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileLocked, attrName)
            assert getattr(self.bytesFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileLocked, f"_{attrName}", badValue)
            assert getattr(self.bytesFileLocked, f"check_{attrName}_conformity")() == False
            assert self.bytesFileLocked.check_attributes_conformity() == False
            assert self.bytesFileLocked.to_dict() == {}
            assert str(self.bytesFileLocked) == "class not conform"

            setattr(self.bytesFileLocked, f"_{attrName}", goodValue)
            assert self.bytesFileLocked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileLocked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileLocked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileLocked
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileLocked.to_dict()
        checksum = self.bytesFileLocked.checksum

        assert self.bytesFileLocked.update("not_a_dict") == False
        assert self.bytesFileLocked.update({"unknownKey": 1}) == False
        assert self.bytesFileLocked.from_dict("not_a_dict") == False
        assert self.bytesFileLocked.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileLocked.checksum == checksum

        with mock.patch.object(FileLocked, "to_dict", return_value=False):
            assert self.bytesFileLocked.to_dict() == {}
        with mock.patch.object(FileLocked, "from_dict", return_value=False):
            assert self.bytesFileLocked.from_dict(data) == False
        with mock.patch.object(FileLocked, "check_attributes_conformity", return_value=False):
            assert self.bytesFileLocked.check_attributes_conformity() == False

        self.bytesFileLocked.lock()
        assert self.bytesFileLocked.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileLocked.from_dict(data) == False

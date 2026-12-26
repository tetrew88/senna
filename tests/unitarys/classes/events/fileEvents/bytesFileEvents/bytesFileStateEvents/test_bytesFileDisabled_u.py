"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileDisabled import *

class Test_bytesFileDisabled_u(unittest.TestCase):
    """
        testing class of the BytesFileDisabled

            attribute:
                bytesFileDisabled: class to test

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
        self.bytesFileDisabled = BytesFileDisabled(
            id=1,
            stateName="isActive",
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
            eventType="bytesFileDisabled",
            event="bytes file disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileDisabled, BytesFileDisabled)
        assert isinstance(self.bytesFileDisabled, FileStateChanged)
        assert isinstance(self.bytesFileDisabled, FileStateEvent)
        assert isinstance(self.bytesFileDisabled, ClassStateEvent)
        assert isinstance(self.bytesFileDisabled, BytesFileEvent)
        assert isinstance(self.bytesFileDisabled, ClassEvent)
        assert isinstance(self.bytesFileDisabled, Event)
        assert isinstance(self.bytesFileDisabled, MainClass)
        assert isinstance(self.bytesFileDisabled, Exception)

        assert self.bytesFileDisabled.id == 1
        assert self.bytesFileDisabled.stateName == "isActive"
        assert self.bytesFileDisabled.oldState == "True"
        assert self.bytesFileDisabled.newState == "False"
        assert self.bytesFileDisabled.targetFilePath == "data/report.bin"
        assert self.bytesFileDisabled.targetFileName == "report.bin"
        assert self.bytesFileDisabled.targetFileSize == 100
        assert self.bytesFileDisabled.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileDisabled.targetId == 42
        assert self.bytesFileDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileDisabled.targetClassName == "TestTargetFile"
        assert self.bytesFileDisabled.targetClassId == 10
        assert self.bytesFileDisabled.targetClassCode == 0x100
        assert self.bytesFileDisabled.eventType == "bytesFileDisabled"
        assert self.bytesFileDisabled.event == "bytes file disabled"
        assert self.bytesFileDisabled.classType == "BytesFileDisabled"
        assert self.bytesFileDisabled.className == "BytesFileDisabled"
        assert self.bytesFileDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDisabled = BytesFileDisabled(readOnly=False)
        assert defaultFileDisabled.id == 0
        assert defaultFileDisabled.stateName == "isActive"
        assert defaultFileDisabled.oldState == "True"
        assert defaultFileDisabled.newState == "False"
        assert defaultFileDisabled.targetId == 0
        assert defaultFileDisabled.targetClassUuid == ""
        assert defaultFileDisabled.eventType == "bytesFileStateEvent"
        assert defaultFileDisabled.event == "bytes file disabled"
        assert defaultFileDisabled.classType == "BytesFileDisabled"
        assert defaultFileDisabled.className == "BytesFileDisabled"
        assert defaultFileDisabled.isConform == True

        with self.assertRaises(BytesFileDisabled):
            raise defaultFileDisabled
        with self.assertRaises(FileStateChanged):
            raise defaultFileDisabled
        with self.assertRaises(FileStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(BytesFileEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassEvent):
            raise defaultFileDisabled
        with self.assertRaises(Event):
            raise defaultFileDisabled

        with self.assertRaises(TypeError):
            BytesFileDisabled(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileDisabled(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileDisabled(newState=123)
        with self.assertRaises(TypeError):
            BytesFileDisabled(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileDisabled.to_dict()
        createdEvent = BytesFileDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileDisabled)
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
        assert createdEvent.eventType == "bytesFileDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileDisabled.to_json()
        createdEvent = BytesFileDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileDisabled.id
        assert createdEvent.stateName == self.bytesFileDisabled.stateName
        assert createdEvent.oldState == self.bytesFileDisabled.oldState
        assert createdEvent.newState == self.bytesFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileDisabled.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileDisabled.to_bytes()
        createdEvent = BytesFileDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileDisabled.id
        assert createdEvent.stateName == self.bytesFileDisabled.stateName
        assert createdEvent.oldState == self.bytesFileDisabled.oldState
        assert createdEvent.newState == self.bytesFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileDisabled.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileDisabled.set_target_from_file, self.bytesFileDisabled.set_target_from_instance):
            self.bytesFileDisabled.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDisabled.targetId == 55
            assert self.bytesFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDisabled.targetClassName == "CustomFile"
            assert self.bytesFileDisabled.targetClassId == 12
            assert self.bytesFileDisabled.targetClassCode == 0x120
            assert self.bytesFileDisabled.targetFilePath == sourceFile.filePath
            assert self.bytesFileDisabled.targetFileName == sourceFile.fileName
            assert self.bytesFileDisabled.targetFileSize == sourceFile.fileSize
            assert self.bytesFileDisabled.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileDisabled.targetId == 55
            assert self.bytesFileDisabled.targetFileSize == sourceFile.fileSize

        self.bytesFileDisabled.lock()
        assert self.bytesFileDisabled.set_target_from_file(sourceFile) == False
        assert self.bytesFileDisabled.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileDisabled.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileDisabled.update({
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
        assert self.bytesFileDisabled.targetFilePath == "data/updated.bin"
        assert self.bytesFileDisabled.targetFileName == "updated.bin"
        assert self.bytesFileDisabled.targetFileSize == 88
        assert self.bytesFileDisabled.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileDisabled.targetId == 43
        assert self.bytesFileDisabled.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileDisabled(
            stateName="isActive_identity",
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
            event="bytes file disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDisabled_identity",
            description="instance of bytes file disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file disabled event_identity",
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
                BytesFileDisabled.__init_from_dict__(instance.to_dict()),
                BytesFileDisabled.__init_from_json__(instance.to_json()),
                BytesFileDisabled.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileDisabled, FileEvent)
        assert isinstance(self.bytesFileDisabled, FileStateEvent)
        assert isinstance(self.bytesFileDisabled, FileStateChanged)
        assert isinstance(self.bytesFileDisabled, FileDisabled)
        assert isinstance(self.bytesFileDisabled, BytesFileEvent)
        assert isinstance(self.bytesFileDisabled, BytesFileStateEvent)
        assert isinstance(self.bytesFileDisabled, BytesFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileDisabled.set_target_from_file, self.bytesFileDisabled.set_target_from_instance):
            self.bytesFileDisabled.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDisabled.targetFilePath == sourceFile.filePath
            assert self.bytesFileDisabled.targetBytesIsAnalyzed == True
            assert self.bytesFileDisabled.targetBytesFormat == "png"
            assert self.bytesFileDisabled.targetBytesIsBinary == True

            checksum = self.bytesFileDisabled.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileDisabled.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileDisabled()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileDisabled(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileDisabled(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileDisabled(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileDisabled, attrName, newValue)
            assert getattr(self.bytesFileDisabled, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileDisabled, attrName, badValue)

            assert getattr(self.bytesFileDisabled, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileDisabled, attrName)
            assert getattr(self.bytesFileDisabled, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileDisabled, f"_{attrName}", badValue)
            assert getattr(self.bytesFileDisabled, f"check_{attrName}_conformity")() == False
            assert self.bytesFileDisabled.check_attributes_conformity() == False
            assert self.bytesFileDisabled.to_dict() == {}
            assert str(self.bytesFileDisabled) == "class not conform"

            setattr(self.bytesFileDisabled, f"_{attrName}", goodValue)
            assert self.bytesFileDisabled.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileDisabled.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileDisabled.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileDisabled
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileDisabled.to_dict()
        checksum = self.bytesFileDisabled.checksum

        assert self.bytesFileDisabled.update("not_a_dict") == False
        assert self.bytesFileDisabled.update({"unknownKey": 1}) == False
        assert self.bytesFileDisabled.from_dict("not_a_dict") == False
        assert self.bytesFileDisabled.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDisabled.checksum == checksum

        with mock.patch.object(FileDisabled, "to_dict", return_value=False):
            assert self.bytesFileDisabled.to_dict() == {}
        with mock.patch.object(FileDisabled, "from_dict", return_value=False):
            assert self.bytesFileDisabled.from_dict(data) == False
        with mock.patch.object(FileDisabled, "check_attributes_conformity", return_value=False):
            assert self.bytesFileDisabled.check_attributes_conformity() == False

        self.bytesFileDisabled.lock()
        assert self.bytesFileDisabled.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDisabled.from_dict(data) == False

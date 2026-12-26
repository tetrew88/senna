"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateChanged import *

class Test_bytesFileStateChanged_u(unittest.TestCase):
    """
        testing class of the BytesFileStateChanged

            attribute:
                bytesFileStateChanged: class to test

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
        self.bytesFileStateChanged = BytesFileStateChanged(
            id=1,
            stateName="isActive",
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
            eventType="bytesFileStateChanged",
            event="bytes file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileStateChanged",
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
        assert isinstance(self.bytesFileStateChanged, BytesFileStateChanged)
        assert isinstance(self.bytesFileStateChanged, FileStateEvent)
        assert isinstance(self.bytesFileStateChanged, ClassStateEvent)
        assert isinstance(self.bytesFileStateChanged, BytesFileEvent)
        assert isinstance(self.bytesFileStateChanged, ClassEvent)
        assert isinstance(self.bytesFileStateChanged, Event)
        assert isinstance(self.bytesFileStateChanged, MainClass)
        assert isinstance(self.bytesFileStateChanged, Exception)

        assert self.bytesFileStateChanged.id == 1
        assert self.bytesFileStateChanged.stateName == "isActive"
        assert self.bytesFileStateChanged.oldState == "False"
        assert self.bytesFileStateChanged.newState == "True"
        assert self.bytesFileStateChanged.targetFilePath == "data/report.bin"
        assert self.bytesFileStateChanged.targetFileName == "report.bin"
        assert self.bytesFileStateChanged.targetFileSize == 100
        assert self.bytesFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileStateChanged.targetId == 42
        assert self.bytesFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileStateChanged.targetClassName == "TestTargetFile"
        assert self.bytesFileStateChanged.targetClassId == 10
        assert self.bytesFileStateChanged.targetClassCode == 0x100
        assert self.bytesFileStateChanged.eventType == "bytesFileStateChanged"
        assert self.bytesFileStateChanged.event == "bytes file state changed"
        assert self.bytesFileStateChanged.classType == "BytesFileStateChanged"
        assert self.bytesFileStateChanged.className == "BytesFileStateChanged"
        assert self.bytesFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = BytesFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "bytesFileStateEvent"
        assert defaultFileStateChanged.event == "bytes file state changed"
        assert defaultFileStateChanged.classType == "BytesFileStateChanged"
        assert defaultFileStateChanged.className == "BytesFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(BytesFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(BytesFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            BytesFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            BytesFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileStateChanged.to_dict()
        createdEvent = BytesFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileStateChanged)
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
        assert createdEvent.eventType == "bytesFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileStateChanged.to_json()
        createdEvent = BytesFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileStateChanged.id
        assert createdEvent.stateName == self.bytesFileStateChanged.stateName
        assert createdEvent.oldState == self.bytesFileStateChanged.oldState
        assert createdEvent.newState == self.bytesFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileStateChanged.to_bytes()
        createdEvent = BytesFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileStateChanged.id
        assert createdEvent.stateName == self.bytesFileStateChanged.stateName
        assert createdEvent.oldState == self.bytesFileStateChanged.oldState
        assert createdEvent.newState == self.bytesFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileStateChanged.set_target_from_file, self.bytesFileStateChanged.set_target_from_instance):
            self.bytesFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStateChanged.targetId == 55
            assert self.bytesFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStateChanged.targetClassName == "CustomFile"
            assert self.bytesFileStateChanged.targetClassId == 12
            assert self.bytesFileStateChanged.targetClassCode == 0x120
            assert self.bytesFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.bytesFileStateChanged.targetFileName == sourceFile.fileName
            assert self.bytesFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.bytesFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileStateChanged.targetId == 55
            assert self.bytesFileStateChanged.targetFileSize == sourceFile.fileSize

        self.bytesFileStateChanged.lock()
        assert self.bytesFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.bytesFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileStateChanged.update({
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
        assert self.bytesFileStateChanged.targetFilePath == "data/updated.bin"
        assert self.bytesFileStateChanged.targetFileName == "updated.bin"
        assert self.bytesFileStateChanged.targetFileSize == 88
        assert self.bytesFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileStateChanged.targetId == 43
        assert self.bytesFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="bytes file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of bytes file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file state changed event_identity",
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
                BytesFileStateChanged.__init_from_dict__(instance.to_dict()),
                BytesFileStateChanged.__init_from_json__(instance.to_json()),
                BytesFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileStateChanged, FileEvent)
        assert isinstance(self.bytesFileStateChanged, FileStateEvent)
        assert isinstance(self.bytesFileStateChanged, FileStateChanged)
        assert isinstance(self.bytesFileStateChanged, BytesFileEvent)
        assert isinstance(self.bytesFileStateChanged, BytesFileStateEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileStateChanged.set_target_from_file, self.bytesFileStateChanged.set_target_from_instance):
            self.bytesFileStateChanged.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.bytesFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.bytesFileStateChanged.targetBytesIsAnalyzed == True
            assert self.bytesFileStateChanged.targetBytesFormat == "png"
            assert self.bytesFileStateChanged.targetBytesIsBinary == True

            checksum = self.bytesFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileStateChanged.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileStateChanged()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileStateChanged(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileStateChanged(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileStateChanged(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileStateChanged, attrName, newValue)
            assert getattr(self.bytesFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileStateChanged, attrName, badValue)

            assert getattr(self.bytesFileStateChanged, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileStateChanged, attrName)
            assert getattr(self.bytesFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.bytesFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.bytesFileStateChanged.check_attributes_conformity() == False
            assert self.bytesFileStateChanged.to_dict() == {}
            assert str(self.bytesFileStateChanged) == "class not conform"

            setattr(self.bytesFileStateChanged, f"_{attrName}", goodValue)
            assert self.bytesFileStateChanged.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileStateChanged.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileStateChanged.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileStateChanged
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileStateChanged.to_dict()
        checksum = self.bytesFileStateChanged.checksum

        assert self.bytesFileStateChanged.update("not_a_dict") == False
        assert self.bytesFileStateChanged.update({"unknownKey": 1}) == False
        assert self.bytesFileStateChanged.from_dict("not_a_dict") == False
        assert self.bytesFileStateChanged.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStateChanged.checksum == checksum

        with mock.patch.object(FileStateChanged, "to_dict", return_value=False):
            assert self.bytesFileStateChanged.to_dict() == {}
        with mock.patch.object(FileStateChanged, "from_dict", return_value=False):
            assert self.bytesFileStateChanged.from_dict(data) == False
        with mock.patch.object(FileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.bytesFileStateChanged.check_attributes_conformity() == False

        self.bytesFileStateChanged.lock()
        assert self.bytesFileStateChanged.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileStateChanged.from_dict(data) == False

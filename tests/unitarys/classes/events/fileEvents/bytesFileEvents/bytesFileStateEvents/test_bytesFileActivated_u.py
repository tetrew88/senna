"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileActivated import *

class Test_bytesFileActivated_u(unittest.TestCase):
    """
        testing class of the BytesFileActivated

            attribute:
                bytesFileActivated: class to test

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
        self.bytesFileActivated = BytesFileActivated(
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
            eventType="bytesFileActivated",
            event="bytes file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileActivated",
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
        assert isinstance(self.bytesFileActivated, BytesFileActivated)
        assert isinstance(self.bytesFileActivated, FileStateChanged)
        assert isinstance(self.bytesFileActivated, FileStateEvent)
        assert isinstance(self.bytesFileActivated, ClassStateEvent)
        assert isinstance(self.bytesFileActivated, BytesFileEvent)
        assert isinstance(self.bytesFileActivated, ClassEvent)
        assert isinstance(self.bytesFileActivated, Event)
        assert isinstance(self.bytesFileActivated, MainClass)
        assert isinstance(self.bytesFileActivated, Exception)

        assert self.bytesFileActivated.id == 1
        assert self.bytesFileActivated.stateName == "isActive"
        assert self.bytesFileActivated.oldState == "False"
        assert self.bytesFileActivated.newState == "True"
        assert self.bytesFileActivated.targetFilePath == "data/report.bin"
        assert self.bytesFileActivated.targetFileName == "report.bin"
        assert self.bytesFileActivated.targetFileSize == 100
        assert self.bytesFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileActivated.targetId == 42
        assert self.bytesFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileActivated.targetClassName == "TestTargetFile"
        assert self.bytesFileActivated.targetClassId == 10
        assert self.bytesFileActivated.targetClassCode == 0x100
        assert self.bytesFileActivated.eventType == "bytesFileActivated"
        assert self.bytesFileActivated.event == "bytes file activated"
        assert self.bytesFileActivated.classType == "BytesFileActivated"
        assert self.bytesFileActivated.className == "BytesFileActivated"
        assert self.bytesFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = BytesFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "bytesFileStateEvent"
        assert defaultFileActivated.event == "bytes file activated"
        assert defaultFileActivated.classType == "BytesFileActivated"
        assert defaultFileActivated.className == "BytesFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(BytesFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(BytesFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            BytesFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            BytesFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            BytesFileActivated(newState=123)
        with self.assertRaises(TypeError):
            BytesFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileActivated.to_dict()
        createdEvent = BytesFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileActivated)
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
        assert createdEvent.eventType == "bytesFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileActivated.to_json()
        createdEvent = BytesFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileActivated.id
        assert createdEvent.stateName == self.bytesFileActivated.stateName
        assert createdEvent.oldState == self.bytesFileActivated.oldState
        assert createdEvent.newState == self.bytesFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileActivated.to_bytes()
        createdEvent = BytesFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.bytesFileActivated.id
        assert createdEvent.stateName == self.bytesFileActivated.stateName
        assert createdEvent.oldState == self.bytesFileActivated.oldState
        assert createdEvent.newState == self.bytesFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileActivated.set_target_from_file, self.bytesFileActivated.set_target_from_instance):
            self.bytesFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileActivated.targetId == 55
            assert self.bytesFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileActivated.targetClassName == "CustomFile"
            assert self.bytesFileActivated.targetClassId == 12
            assert self.bytesFileActivated.targetClassCode == 0x120
            assert self.bytesFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesFileActivated.targetFileName == sourceFile.fileName
            assert self.bytesFileActivated.targetFileSize == sourceFile.fileSize
            assert self.bytesFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileActivated.targetId == 55
            assert self.bytesFileActivated.targetFileSize == sourceFile.fileSize

        self.bytesFileActivated.lock()
        assert self.bytesFileActivated.set_target_from_file(sourceFile) == False
        assert self.bytesFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileActivated.update({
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
        assert self.bytesFileActivated.targetFilePath == "data/updated.bin"
        assert self.bytesFileActivated.targetFileName == "updated.bin"
        assert self.bytesFileActivated.targetFileSize == 88
        assert self.bytesFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileActivated.targetId == 43
        assert self.bytesFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileActivated(
            stateName="isActive_identity",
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
            event="bytes file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of bytes file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file activated event_identity",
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
                BytesFileActivated.__init_from_dict__(instance.to_dict()),
                BytesFileActivated.__init_from_json__(instance.to_json()),
                BytesFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileActivated, FileEvent)
        assert isinstance(self.bytesFileActivated, FileStateEvent)
        assert isinstance(self.bytesFileActivated, FileStateChanged)
        assert isinstance(self.bytesFileActivated, FileActivated)
        assert isinstance(self.bytesFileActivated, BytesFileEvent)
        assert isinstance(self.bytesFileActivated, BytesFileStateEvent)
        assert isinstance(self.bytesFileActivated, BytesFileStateChanged)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileActivated.set_target_from_file, self.bytesFileActivated.set_target_from_instance):
            self.bytesFileActivated.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileActivated.targetClassUuid == sourceFile.uuid
            assert self.bytesFileActivated.targetFilePath == sourceFile.filePath
            assert self.bytesFileActivated.targetBytesIsAnalyzed == True
            assert self.bytesFileActivated.targetBytesFormat == "png"
            assert self.bytesFileActivated.targetBytesIsBinary == True

            checksum = self.bytesFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileActivated.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileActivated()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileActivated(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileActivated(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileActivated(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileActivated, attrName, newValue)
            assert getattr(self.bytesFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileActivated, attrName, badValue)

            assert getattr(self.bytesFileActivated, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileActivated, attrName)
            assert getattr(self.bytesFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileActivated, f"_{attrName}", badValue)
            assert getattr(self.bytesFileActivated, f"check_{attrName}_conformity")() == False
            assert self.bytesFileActivated.check_attributes_conformity() == False
            assert self.bytesFileActivated.to_dict() == {}
            assert str(self.bytesFileActivated) == "class not conform"

            setattr(self.bytesFileActivated, f"_{attrName}", goodValue)
            assert self.bytesFileActivated.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileActivated.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileActivated.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileActivated
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileActivated.to_dict()
        checksum = self.bytesFileActivated.checksum

        assert self.bytesFileActivated.update("not_a_dict") == False
        assert self.bytesFileActivated.update({"unknownKey": 1}) == False
        assert self.bytesFileActivated.from_dict("not_a_dict") == False
        assert self.bytesFileActivated.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileActivated.checksum == checksum

        with mock.patch.object(FileActivated, "to_dict", return_value=False):
            assert self.bytesFileActivated.to_dict() == {}
        with mock.patch.object(FileActivated, "from_dict", return_value=False):
            assert self.bytesFileActivated.from_dict(data) == False
        with mock.patch.object(FileActivated, "check_attributes_conformity", return_value=False):
            assert self.bytesFileActivated.check_attributes_conformity() == False

        self.bytesFileActivated.lock()
        assert self.bytesFileActivated.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileActivated.from_dict(data) == False

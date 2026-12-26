"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAnalyzed import *

class Test_bytesFileAnalyzed_u(unittest.TestCase):
    """
        testing class of the BytesFileAnalyzed

            attribute:
                bytesFileAnalyzed: class to test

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
        self.bytesFileAnalyzed = BytesFileAnalyzed(
            id=1,
            accessorName="debug_console",
            accessType="analyze",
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
            eventType="bytesFileAccessEvent",
            event="bytes file analyzed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileAnalyzed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileAnalyzed",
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
        assert isinstance(self.bytesFileAnalyzed, BytesFileAnalyzed)
        assert isinstance(self.bytesFileAnalyzed, BytesFileAccessEvent)
        assert isinstance(self.bytesFileAnalyzed, ClassAccessEvent)
        assert isinstance(self.bytesFileAnalyzed, BytesFileEvent)
        assert isinstance(self.bytesFileAnalyzed, ClassEvent)
        assert isinstance(self.bytesFileAnalyzed, Event)
        assert isinstance(self.bytesFileAnalyzed, MainClass)
        assert isinstance(self.bytesFileAnalyzed, Exception)

        assert self.bytesFileAnalyzed.id == 1
        assert self.bytesFileAnalyzed.accessorName == "debug_console"
        assert self.bytesFileAnalyzed.accessType == "analyze"
        assert self.bytesFileAnalyzed.targetFilePath == "data/report.bin"
        assert self.bytesFileAnalyzed.targetFileName == "report.bin"
        assert self.bytesFileAnalyzed.targetFileSize == 100
        assert self.bytesFileAnalyzed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileAnalyzed.targetId == 42
        assert self.bytesFileAnalyzed.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileAnalyzed.eventType == "bytesFileAccessEvent"
        assert self.bytesFileAnalyzed.event == "bytes file analyzed"
        assert self.bytesFileAnalyzed.classType == "BytesFileAnalyzed"
        assert self.bytesFileAnalyzed.className == "BytesFileAnalyzed"
        assert self.bytesFileAnalyzed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileAnalyzed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "analyze"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileAccessEvent"
        assert defaultEvt.event == "bytes file analyzed"
        assert defaultEvt.classType == "BytesFileAnalyzed"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileAnalyzed):
            raise defaultEvt
        with self.assertRaises(BytesFileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileAnalyzed(accessorName=123)
        with self.assertRaises(TypeError):
            BytesFileAnalyzed(accessType=123)
        with self.assertRaises(TypeError):
            BytesFileAnalyzed(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileAnalyzed.to_dict()
        createdEvent = BytesFileAnalyzed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileAnalyzed)
        assert isinstance(createdEvent, BytesFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAnalyzed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileAnalyzed.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileAnalyzed.to_json()
        createdEvent = BytesFileAnalyzed.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileAnalyzed)
        assert isinstance(createdEvent, BytesFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAnalyzed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileAnalyzed.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileAnalyzed.to_bytes()
        createdEvent = BytesFileAnalyzed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileAnalyzed)
        assert isinstance(createdEvent, BytesFileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "analyze"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileAnalyzed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileAnalyzed.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.bytesFileAnalyzed.set_target_from_file, self.bytesFileAnalyzed.set_target_from_instance):
            self.bytesFileAnalyzed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAnalyzed.targetId == 55
            assert self.bytesFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAnalyzed.targetClassName == "CustomFile"
            assert self.bytesFileAnalyzed.targetClassId == 12
            assert self.bytesFileAnalyzed.targetClassCode == 0x120
            assert self.bytesFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.bytesFileAnalyzed.targetFileName == sourceFile.fileName
            assert self.bytesFileAnalyzed.targetFileSize == sourceFile.fileSize
            assert self.bytesFileAnalyzed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileAnalyzed.targetId == 55
            assert self.bytesFileAnalyzed.targetFileSize == sourceFile.fileSize

        self.bytesFileAnalyzed.lock()
        assert self.bytesFileAnalyzed.set_target_from_file(sourceFile) == False
        assert self.bytesFileAnalyzed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileAnalyzed.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileAnalyzed.update({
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
        assert self.bytesFileAnalyzed.targetFilePath == "data/updated.bin"
        assert self.bytesFileAnalyzed.targetFileName == "updated.bin"
        assert self.bytesFileAnalyzed.targetFileSize == 88
        assert self.bytesFileAnalyzed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileAnalyzed.targetId == 43
        assert self.bytesFileAnalyzed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileAnalyzed(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="fileAccessEvent_identity",
            event="bytes file analyzed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of bytes file analyzed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file analyzed event_identity",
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
                BytesFileAnalyzed.__init_from_dict__(instance.to_dict()),
                BytesFileAnalyzed.__init_from_json__(instance.to_json()),
                BytesFileAnalyzed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileAnalyzed, FileEvent)
        assert isinstance(self.bytesFileAnalyzed, FileAccessEvent)
        assert isinstance(self.bytesFileAnalyzed, BytesFileEvent)
        assert isinstance(self.bytesFileAnalyzed, BytesFileAccessEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileAnalyzed.set_target_from_file, self.bytesFileAnalyzed.set_target_from_instance):
            self.bytesFileAnalyzed.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileAnalyzed.targetClassUuid == sourceFile.uuid
            assert self.bytesFileAnalyzed.targetFilePath == sourceFile.filePath
            assert self.bytesFileAnalyzed.targetBytesIsAnalyzed == True
            assert self.bytesFileAnalyzed.targetBytesFormat == "png"
            assert self.bytesFileAnalyzed.targetBytesIsBinary == True

            checksum = self.bytesFileAnalyzed.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileAnalyzed.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileAnalyzed()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileAnalyzed(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileAnalyzed(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileAnalyzed(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileAnalyzed, attrName, newValue)
            assert getattr(self.bytesFileAnalyzed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileAnalyzed, attrName, badValue)

            assert getattr(self.bytesFileAnalyzed, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileAnalyzed, attrName)
            assert getattr(self.bytesFileAnalyzed, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileAnalyzed, f"_{attrName}", badValue)
            assert getattr(self.bytesFileAnalyzed, f"check_{attrName}_conformity")() == False
            assert self.bytesFileAnalyzed.check_attributes_conformity() == False
            assert self.bytesFileAnalyzed.to_dict() == {}
            assert str(self.bytesFileAnalyzed) == "class not conform"

            setattr(self.bytesFileAnalyzed, f"_{attrName}", goodValue)
            assert self.bytesFileAnalyzed.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileAnalyzed.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileAnalyzed.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileAnalyzed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileAnalyzed
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)

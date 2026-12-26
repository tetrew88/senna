"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileTagsEvents.bytesFileTagsEvent import *

class Test_bytesFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileTagsEvent

            attribute:
                bytesFileTagsEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    tagAction
                    targetTag

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_tagAction_conformity
                        check_targetTag_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.bytesFileTagsEvent = BytesFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="bytesFileTagsEvent",
            event="bytes file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

        
    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileTagsEvent, BytesFileTagsEvent)
        assert isinstance(self.bytesFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.bytesFileTagsEvent, BytesFileEvent)
        assert isinstance(self.bytesFileTagsEvent, ClassEvent)
        assert isinstance(self.bytesFileTagsEvent, Event)
        assert isinstance(self.bytesFileTagsEvent, MainClass)
        assert isinstance(self.bytesFileTagsEvent, Exception)

        assert self.bytesFileTagsEvent.id == 1
        assert self.bytesFileTagsEvent.tagAction == "added"
        assert self.bytesFileTagsEvent.targetTag == "critical_sensor"
        assert self.bytesFileTagsEvent.targetFilePath == "data/report.bin"
        assert self.bytesFileTagsEvent.targetFileName == "report.bin"
        assert self.bytesFileTagsEvent.targetFileSize == 100
        assert self.bytesFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileTagsEvent.targetId == 42
        assert self.bytesFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.bytesFileTagsEvent.targetClassId == 10
        assert self.bytesFileTagsEvent.targetClassCode == 0x100
        assert self.bytesFileTagsEvent.eventType == "bytesFileTagsEvent"
        assert self.bytesFileTagsEvent.event == "bytes file tags event"
        assert self.bytesFileTagsEvent.classType == "BytesFileTagsEvent"
        assert self.bytesFileTagsEvent.className == "BytesFileTagsEvent"
        assert self.bytesFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = BytesFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "bytesFileTagsEvent"
        assert defaultFileTagsEvent.event == "bytes file tags event"
        assert defaultFileTagsEvent.classType == "BytesFileTagsEvent"
        assert defaultFileTagsEvent.className == "BytesFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(BytesFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(BytesFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            BytesFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileTagsEvent.to_dict()
        createdEvent = BytesFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileTagsEvent.to_json()
        createdEvent = BytesFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileTagsEvent)
        assert createdEvent.id == self.bytesFileTagsEvent.id
        assert createdEvent.tagAction == self.bytesFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.bytesFileTagsEvent.targetTag
        assert createdEvent.targetId == self.bytesFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileTagsEvent.to_bytes()
        createdEvent = BytesFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileTagsEvent)
        assert createdEvent.id == self.bytesFileTagsEvent.id
        assert createdEvent.tagAction == self.bytesFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.bytesFileTagsEvent.targetTag
        assert createdEvent.targetId == self.bytesFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.bytesFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.bytesFileTagsEvent.tagAction = "removed"
        assert self.bytesFileTagsEvent.tagAction == "removed"

        self.bytesFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileTagsEvent.tagAction = "updated"
        self.bytesFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.bytesFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.bytesFileTagsEvent.targetTag = "maintenance_mode"
        assert self.bytesFileTagsEvent.targetTag == "maintenance_mode"

        self.bytesFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileTagsEvent.targetTag = "blocked"
        self.bytesFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.bytesFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.bytesFileTagsEvent, "_tagAction", new=123):
            assert self.bytesFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.bytesFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.bytesFileTagsEvent, "_targetTag", new=123):
            assert self.bytesFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.bytesFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.bytesFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileTagsEvent.update(updateData) == True
        assert self.bytesFileTagsEvent.id == 99
        assert self.bytesFileTagsEvent.tagAction == "removed"
        assert self.bytesFileTagsEvent.targetTag == "obsolete_tag"
        assert self.bytesFileTagsEvent.targetId == 88

        assert self.bytesFileTagsEvent.update(False) == False
        assert self.bytesFileTagsEvent.update({"unknownOnly": 123}) == False

        self.bytesFileTagsEvent._readOnly = True
        assert self.bytesFileTagsEvent.update(updateData) == False
        self.bytesFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileTagsEvent, 'check_conformity', return_value=False):
            assert self.bytesFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.bytesFileTagsEvent.from_dict(data) == True
        assert self.bytesFileTagsEvent.tagAction == "updated"
        assert self.bytesFileTagsEvent.targetTag == "new_tag"

        assert self.bytesFileTagsEvent.from_dict(False) == False
        assert self.bytesFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileTagsEvent._readOnly = True
        assert self.bytesFileTagsEvent.from_dict(data) == False
        self.bytesFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.bytesFileTagsEvent) == "class not conform"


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

        for setTarget in (self.bytesFileTagsEvent.set_target_from_file, self.bytesFileTagsEvent.set_target_from_instance):
            self.bytesFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTagsEvent.targetId == 55
            assert self.bytesFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTagsEvent.targetClassName == "CustomFile"
            assert self.bytesFileTagsEvent.targetClassId == 12
            assert self.bytesFileTagsEvent.targetClassCode == 0x120
            assert self.bytesFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.bytesFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileTagsEvent.targetId == 55
            assert self.bytesFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.bytesFileTagsEvent.lock()
        assert self.bytesFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.bytesFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileTagsEvent.update({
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
        assert self.bytesFileTagsEvent.targetFilePath == "data/updated.bin"
        assert self.bytesFileTagsEvent.targetFileName == "updated.bin"
        assert self.bytesFileTagsEvent.targetFileSize == 88
        assert self.bytesFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileTagsEvent.targetId == 43
        assert self.bytesFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileTagsEvent, attrName, new=badValue):
                assert self.bytesFileTagsEvent.check_attributes_conformity() == False
                assert self.bytesFileTagsEvent.to_dict() == {}
                assert str(self.bytesFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileTagsEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of bytes file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file tags event_identity",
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
                BytesFileTagsEvent.__init_from_dict__(instance.to_dict()),
                BytesFileTagsEvent.__init_from_json__(instance.to_json()),
                BytesFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesFileTagsEvent, FileEvent)
        assert isinstance(self.bytesFileTagsEvent, FileTagsEvent)
        assert isinstance(self.bytesFileTagsEvent, BytesFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileTagsEvent.set_target_from_file, self.bytesFileTagsEvent.set_target_from_instance):
            self.bytesFileTagsEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileTagsEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileTagsEvent.targetBytesFormat == "png"
            assert self.bytesFileTagsEvent.targetBytesIsBinary == True

            checksum = self.bytesFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileTagsEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileTagsEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileTagsEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileTagsEvent, attrName, newValue)
            assert getattr(self.bytesFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileTagsEvent, attrName, badValue)

            assert getattr(self.bytesFileTagsEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileTagsEvent, attrName)
            assert getattr(self.bytesFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileTagsEvent.check_attributes_conformity() == False
            assert self.bytesFileTagsEvent.to_dict() == {}
            assert str(self.bytesFileTagsEvent) == "class not conform"

            setattr(self.bytesFileTagsEvent, f"_{attrName}", goodValue)
            assert self.bytesFileTagsEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileTagsEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileTagsEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileTagsEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileTagsEvent.to_dict()
        checksum = self.bytesFileTagsEvent.checksum

        assert self.bytesFileTagsEvent.update("not_a_dict") == False
        assert self.bytesFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileTagsEvent.from_dict("not_a_dict") == False
        assert self.bytesFileTagsEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTagsEvent.checksum == checksum

        with mock.patch.object(FileTagsEvent, "to_dict", return_value=False):
            assert self.bytesFileTagsEvent.to_dict() == {}
        with mock.patch.object(FileTagsEvent, "from_dict", return_value=False):
            assert self.bytesFileTagsEvent.from_dict(data) == False
        with mock.patch.object(FileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileTagsEvent.check_attributes_conformity() == False

        self.bytesFileTagsEvent.lock()
        assert self.bytesFileTagsEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileTagsEvent.from_dict(data) == False

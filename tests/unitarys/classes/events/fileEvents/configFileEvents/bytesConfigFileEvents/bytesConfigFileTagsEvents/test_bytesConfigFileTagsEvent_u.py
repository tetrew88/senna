"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileTagsEvents.bytesConfigFileTagsEvent import *

class Test_bytesConfigFileTagsEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileTagsEvent

            attribute:
                bytesConfigFileTagsEvent: class to test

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
        self.bytesConfigFileTagsEvent = BytesConfigFileTagsEvent(
            id=1,
            tagAction="added",
            targetTag="critical_sensor",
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
            eventType="bytesConfigFileTagsEvent",
            event="bytes config file tags event",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileTagsEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileTagsEvent",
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
        assert isinstance(self.bytesConfigFileTagsEvent, BytesConfigFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, ClassTagsEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, Event)
        assert isinstance(self.bytesConfigFileTagsEvent, MainClass)
        assert isinstance(self.bytesConfigFileTagsEvent, Exception)

        assert self.bytesConfigFileTagsEvent.id == 1
        assert self.bytesConfigFileTagsEvent.tagAction == "added"
        assert self.bytesConfigFileTagsEvent.targetTag == "critical_sensor"
        assert self.bytesConfigFileTagsEvent.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileTagsEvent.targetFileName == "report.bin"
        assert self.bytesConfigFileTagsEvent.targetFileSize == 100
        assert self.bytesConfigFileTagsEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileTagsEvent.targetId == 42
        assert self.bytesConfigFileTagsEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesConfigFileTagsEvent.targetClassName == "TestTargetFile"
        assert self.bytesConfigFileTagsEvent.targetClassId == 10
        assert self.bytesConfigFileTagsEvent.targetClassCode == 0x100
        assert self.bytesConfigFileTagsEvent.eventType == "bytesConfigFileTagsEvent"
        assert self.bytesConfigFileTagsEvent.event == "bytes config file tags event"
        assert self.bytesConfigFileTagsEvent.classType == "BytesConfigFileTagsEvent"
        assert self.bytesConfigFileTagsEvent.className == "BytesConfigFileTagsEvent"
        assert self.bytesConfigFileTagsEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagsEvent = BytesConfigFileTagsEvent(readOnly=False)
        assert defaultFileTagsEvent.id == 0
        assert defaultFileTagsEvent.tagAction == ""
        assert defaultFileTagsEvent.targetTag == ""
        assert defaultFileTagsEvent.targetId == 0
        assert defaultFileTagsEvent.targetClassUuid == ""
        assert defaultFileTagsEvent.eventType == "bytesConfigFileTagsEvent"
        assert defaultFileTagsEvent.event == "bytes config file tags event"
        assert defaultFileTagsEvent.classType == "BytesConfigFileTagsEvent"
        assert defaultFileTagsEvent.className == "BytesConfigFileTagsEvent"
        assert defaultFileTagsEvent.isConform == True

        with self.assertRaises(BytesConfigFileTagsEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultFileTagsEvent
        with self.assertRaises(ClassEvent):
            raise defaultFileTagsEvent

        with self.assertRaises(Event):
            raise defaultFileTagsEvent

        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(tagAction=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetTag=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileTagsEvent.to_dict()
        createdEvent = BytesConfigFileTagsEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            BytesConfigFileTagsEvent.__init_from_dict__({"tagAction": "added"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileTagsEvent.to_json()
        createdEvent = BytesConfigFileTagsEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileTagsEvent)
        assert createdEvent.id == self.bytesConfigFileTagsEvent.id
        assert createdEvent.tagAction == self.bytesConfigFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.bytesConfigFileTagsEvent.targetTag
        assert createdEvent.targetId == self.bytesConfigFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent.__init_from_json__(False)

        with self.assertRaises(KeyError):
            BytesConfigFileTagsEvent.__init_from_json__(json.dumps({"tagAction": "added"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileTagsEvent.to_bytes()
        createdEvent = BytesConfigFileTagsEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileTagsEvent)
        assert createdEvent.id == self.bytesConfigFileTagsEvent.id
        assert createdEvent.tagAction == self.bytesConfigFileTagsEvent.tagAction
        assert createdEvent.targetTag == self.bytesConfigFileTagsEvent.targetTag
        assert createdEvent.targetId == self.bytesConfigFileTagsEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            BytesConfigFileTagsEvent.__init_from_bytes__(json.dumps({"tagAction": "added"}).encode(BYTES_ENCODING))


    ###properties###
    def test_tagAction(self):
        assert self.bytesConfigFileTagsEvent.tagAction == "added"

    def test_tagAction_setter(self):
        self.bytesConfigFileTagsEvent.tagAction = "removed"
        assert self.bytesConfigFileTagsEvent.tagAction == "removed"

        self.bytesConfigFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileTagsEvent.tagAction = "updated"
        self.bytesConfigFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileTagsEvent.tagAction = 123

    def test_targetTag(self):
        assert self.bytesConfigFileTagsEvent.targetTag == "critical_sensor"

    def test_targetTag_setter(self):
        self.bytesConfigFileTagsEvent.targetTag = "maintenance_mode"
        assert self.bytesConfigFileTagsEvent.targetTag == "maintenance_mode"

        self.bytesConfigFileTagsEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileTagsEvent.targetTag = "blocked"
        self.bytesConfigFileTagsEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileTagsEvent.targetTag = 123


    ###methods###
    """check methods"""
    def test_check_tagAction_conformity(self):
        assert self.bytesConfigFileTagsEvent.check_tagAction_conformity() == True
        with mock.patch.object(self.bytesConfigFileTagsEvent, "_tagAction", new=123):
            assert self.bytesConfigFileTagsEvent.check_tagAction_conformity() == False

    def test_check_targetTag_conformity(self):
        assert self.bytesConfigFileTagsEvent.check_targetTag_conformity() == True
        with mock.patch.object(self.bytesConfigFileTagsEvent, "_targetTag", new=123):
            assert self.bytesConfigFileTagsEvent.check_targetTag_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileTagsEvent, 'check_tagAction_conformity', return_value=False):
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "tagAction": "removed",
            "targetTag": "obsolete_tag",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileTagsEvent.update(updateData) == True
        assert self.bytesConfigFileTagsEvent.id == 99
        assert self.bytesConfigFileTagsEvent.tagAction == "removed"
        assert self.bytesConfigFileTagsEvent.targetTag == "obsolete_tag"
        assert self.bytesConfigFileTagsEvent.targetId == 88

        assert self.bytesConfigFileTagsEvent.update(False) == False
        assert self.bytesConfigFileTagsEvent.update({"unknownOnly": 123}) == False

        self.bytesConfigFileTagsEvent._readOnly = True
        assert self.bytesConfigFileTagsEvent.update(updateData) == False
        self.bytesConfigFileTagsEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileTagsEvent.to_dict()
        assert data["id"] == 1
        assert data["tagAction"] == "added"
        assert data["targetTag"] == "critical_sensor"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileTagsEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileTagsEvent, 'check_conformity', return_value=False):
            assert self.bytesConfigFileTagsEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileTagsEvent.to_dict()
        data["tagAction"] = "updated"
        data["targetTag"] = "new_tag"
        assert self.bytesConfigFileTagsEvent.from_dict(data) == True
        assert self.bytesConfigFileTagsEvent.tagAction == "updated"
        assert self.bytesConfigFileTagsEvent.targetTag == "new_tag"

        assert self.bytesConfigFileTagsEvent.from_dict(False) == False
        assert self.bytesConfigFileTagsEvent.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileTagsEvent._readOnly = True
        assert self.bytesConfigFileTagsEvent.from_dict(data) == False
        self.bytesConfigFileTagsEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileTagsEvent)
        assert "id: 1" in strOutput
        assert "tagAction: added" in strOutput
        assert "targetTag: critical_sensor" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesConfigFileTagsEvent, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileTagsEvent) == "class not conform"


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

        for setTarget in (self.bytesConfigFileTagsEvent.set_target_from_file, self.bytesConfigFileTagsEvent.set_target_from_instance):
            self.bytesConfigFileTagsEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsEvent.targetId == 55
            assert self.bytesConfigFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsEvent.targetClassName == "CustomFile"
            assert self.bytesConfigFileTagsEvent.targetClassId == 12
            assert self.bytesConfigFileTagsEvent.targetClassCode == 0x120
            assert self.bytesConfigFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsEvent.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileTagsEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileTagsEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileTagsEvent.targetId == 55
            assert self.bytesConfigFileTagsEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileTagsEvent.lock()
        assert self.bytesConfigFileTagsEvent.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileTagsEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileTagsEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileTagsEvent.update({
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
        assert self.bytesConfigFileTagsEvent.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileTagsEvent.targetFileName == "updated.bin"
        assert self.bytesConfigFileTagsEvent.targetFileSize == 88
        assert self.bytesConfigFileTagsEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileTagsEvent.targetId == 43
        assert self.bytesConfigFileTagsEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesConfigFileTagsEvent, attrName, new=badValue):
                assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False
                assert self.bytesConfigFileTagsEvent.to_dict() == {}
                assert str(self.bytesConfigFileTagsEvent) == "class not conform"

        with patch.object(ClassTagsEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesConfigFileTagsEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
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
            eventType="fileTagsEvent_identity",
            event="bytes config file tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsEvent_identity",
            description="instance of bytes config file tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file tags event_identity",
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
                BytesConfigFileTagsEvent.__init_from_dict__(instance.to_dict()),
                BytesConfigFileTagsEvent.__init_from_json__(instance.to_json()),
                BytesConfigFileTagsEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.bytesConfigFileTagsEvent, FileEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, FileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, BytesFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, ConfigFileTagsEvent)
        assert isinstance(self.bytesConfigFileTagsEvent, BytesConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileTagsEvent.set_target_from_file, self.bytesConfigFileTagsEvent.set_target_from_instance):
            self.bytesConfigFileTagsEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileTagsEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileTagsEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagsEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileTagsEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagsEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagsEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileTagsEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagsEvent, attrName)
            assert getattr(self.bytesConfigFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileTagsEvent.to_dict() == {}
            assert str(self.bytesConfigFileTagsEvent) == "class not conform"

            setattr(self.bytesConfigFileTagsEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileTagsEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileTagsEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagsEvent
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

        for setTarget in (self.bytesConfigFileTagsEvent.set_target_from_file, self.bytesConfigFileTagsEvent.set_target_from_instance):
            self.bytesConfigFileTagsEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileTagsEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileTagsEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileTagsEvent.targetConfigIsValid == True
            assert self.bytesConfigFileTagsEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileTagsEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileTagsEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileTagsEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileTagsEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileTagsEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileTagsEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileTagsEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileTagsEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileTagsEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileTagsEvent, attrName)
            assert getattr(self.bytesConfigFileTagsEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileTagsEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileTagsEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileTagsEvent.to_dict() == {}
            assert str(self.bytesConfigFileTagsEvent) == "class not conform"

            setattr(self.bytesConfigFileTagsEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileTagsEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileTagsEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileTagsEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileTagsEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileTagsEvent.to_dict()
        checksum = self.bytesConfigFileTagsEvent.checksum

        assert self.bytesConfigFileTagsEvent.update("not_a_dict") == False
        assert self.bytesConfigFileTagsEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileTagsEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileTagsEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagsEvent.checksum == checksum

        with mock.patch.object(BytesFileTagsEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileTagsEvent.to_dict() == {}
        with mock.patch.object(BytesFileTagsEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileTagsEvent.from_dict(data) == False
        with mock.patch.object(BytesFileTagsEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileTagsEvent.check_attributes_conformity() == False

        self.bytesConfigFileTagsEvent.lock()
        assert self.bytesConfigFileTagsEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileTagsEvent.from_dict(data) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileMetadataEvents.bytesFileMetadataEvent import *

class Test_bytesFileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileMetadataEvent

            attribute:
                bytesFileMetadataEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    metadataField
                    modifiedKeys

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_metadataField_conformity
                        check_modifiedKeys_conformity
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
        self.bytesFileMetadataEvent = BytesFileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            eventType="bytesFileMetadataEvent",
            event="bytes file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileMetadataEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMetadataEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileMetadataEvent, BytesFileMetadataEvent)
        assert isinstance(self.bytesFileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.bytesFileMetadataEvent, BytesFileEvent)
        assert isinstance(self.bytesFileMetadataEvent, ClassEvent)
        assert isinstance(self.bytesFileMetadataEvent, Event)
        assert isinstance(self.bytesFileMetadataEvent, MainClass)
        assert isinstance(self.bytesFileMetadataEvent, Exception)

        assert self.bytesFileMetadataEvent.id == 1
        assert self.bytesFileMetadataEvent.metadataField == "extraData"
        assert self.bytesFileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.bytesFileMetadataEvent.targetFilePath == "data/report.bin"
        assert self.bytesFileMetadataEvent.targetFileName == "report.bin"
        assert self.bytesFileMetadataEvent.targetFileSize == 100
        assert self.bytesFileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileMetadataEvent.targetId == 42
        assert self.bytesFileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.bytesFileMetadataEvent.eventType == "bytesFileMetadataEvent"
        assert self.bytesFileMetadataEvent.classType == "BytesFileMetadataEvent"
        assert self.bytesFileMetadataEvent.className == "BytesFileMetadataEvent"
        assert self.bytesFileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = BytesFileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "bytesFileMetadataEvent"
        assert defaultEvent.event == "bytes file metadata event"
        assert defaultEvent.classType == "BytesFileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(BytesFileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(BytesFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileMetadataEvent.to_dict()
        createdEvent = BytesFileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileMetadataEvent.to_json()
        createdEvent = BytesFileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileMetadataEvent)
        assert createdEvent.metadataField == self.bytesFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.bytesFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileMetadataEvent.to_bytes()
        createdEvent = BytesFileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileMetadataEvent)
        assert createdEvent.metadataField == self.bytesFileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.bytesFileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.bytesFileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.bytesFileMetadataEvent.metadataField = "description"
        assert self.bytesFileMetadataEvent.metadataField == "description"

        self.bytesFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileMetadataEvent.metadataField = "blocked"
        self.bytesFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.bytesFileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.bytesFileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.bytesFileMetadataEvent.modifiedKeys == ["host", "port"]

        self.bytesFileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileMetadataEvent.modifiedKeys = ["blocked"]
        self.bytesFileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.bytesFileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.bytesFileMetadataEvent, "_metadataField", new=123):
            assert self.bytesFileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.bytesFileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.bytesFileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.bytesFileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.bytesFileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.bytesFileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileMetadataEvent.update(updateData) == True
        assert self.bytesFileMetadataEvent.id == 99
        assert self.bytesFileMetadataEvent.metadataField == "sourceName"
        assert self.bytesFileMetadataEvent.modifiedKeys == ["origin"]
        assert self.bytesFileMetadataEvent.targetId == 88

        assert self.bytesFileMetadataEvent.update(False) == False
        assert self.bytesFileMetadataEvent.update({"unknownOnly": 123}) == False

        self.bytesFileMetadataEvent._readOnly = True
        assert self.bytesFileMetadataEvent.update(updateData) == False
        self.bytesFileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.bytesFileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileMetadataEvent, 'check_conformity', return_value=False):
            assert self.bytesFileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.bytesFileMetadataEvent.from_dict(data) == True
        assert self.bytesFileMetadataEvent.metadataField == "description"
        assert self.bytesFileMetadataEvent.modifiedKeys == ["summary"]

        assert self.bytesFileMetadataEvent.from_dict(False) == False
        assert self.bytesFileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.bytesFileMetadataEvent._readOnly = True
        assert self.bytesFileMetadataEvent.from_dict(data) == False
        self.bytesFileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.bytesFileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.bytesFileMetadataEvent) == "class not conform"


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

        for setTarget in (self.bytesFileMetadataEvent.set_target_from_file, self.bytesFileMetadataEvent.set_target_from_instance):
            self.bytesFileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileMetadataEvent.targetId == 55
            assert self.bytesFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileMetadataEvent.targetClassName == "CustomFile"
            assert self.bytesFileMetadataEvent.targetClassId == 12
            assert self.bytesFileMetadataEvent.targetClassCode == 0x120
            assert self.bytesFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.bytesFileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.bytesFileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileMetadataEvent.targetId == 55
            assert self.bytesFileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.bytesFileMetadataEvent.lock()
        assert self.bytesFileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.bytesFileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileMetadataEvent.update({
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
        assert self.bytesFileMetadataEvent.targetFilePath == "data/updated.bin"
        assert self.bytesFileMetadataEvent.targetFileName == "updated.bin"
        assert self.bytesFileMetadataEvent.targetFileSize == 88
        assert self.bytesFileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileMetadataEvent.targetId == 43
        assert self.bytesFileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.bytesFileMetadataEvent, attrName, new=badValue):
                assert self.bytesFileMetadataEvent.check_attributes_conformity() == False
                assert self.bytesFileMetadataEvent.to_dict() == {}
                assert str(self.bytesFileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.bytesFileMetadataEvent)
        assert "targetFilePath: data/report.bin" in strOutput
        assert "targetFileName: report.bin" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            eventType="fileMetadataEvent_identity",
            event="bytes file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of bytes file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file metadata event_identity",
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
                BytesFileMetadataEvent.__init_from_dict__(instance.to_dict()),
                BytesFileMetadataEvent.__init_from_json__(instance.to_json()),
                BytesFileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_modifiedKeys(self):
        data = ["description"]
        instance = BytesFileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesFileMetadataEvent, FileEvent)
        assert isinstance(self.bytesFileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.bytesFileMetadataEvent, BytesFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileMetadataEvent.set_target_from_file, self.bytesFileMetadataEvent.set_target_from_instance):
            self.bytesFileMetadataEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileMetadataEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileMetadataEvent.targetBytesFormat == "png"
            assert self.bytesFileMetadataEvent.targetBytesIsBinary == True

            checksum = self.bytesFileMetadataEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileMetadataEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileMetadataEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileMetadataEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileMetadataEvent, attrName, newValue)
            assert getattr(self.bytesFileMetadataEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileMetadataEvent, attrName, badValue)

            assert getattr(self.bytesFileMetadataEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileMetadataEvent, attrName)
            assert getattr(self.bytesFileMetadataEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileMetadataEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileMetadataEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileMetadataEvent.check_attributes_conformity() == False
            assert self.bytesFileMetadataEvent.to_dict() == {}
            assert str(self.bytesFileMetadataEvent) == "class not conform"

            setattr(self.bytesFileMetadataEvent, f"_{attrName}", goodValue)
            assert self.bytesFileMetadataEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileMetadataEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileMetadataEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileMetadataEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileMetadataEvent.to_dict()
        checksum = self.bytesFileMetadataEvent.checksum

        assert self.bytesFileMetadataEvent.update("not_a_dict") == False
        assert self.bytesFileMetadataEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileMetadataEvent.from_dict("not_a_dict") == False
        assert self.bytesFileMetadataEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileMetadataEvent.checksum == checksum

        with mock.patch.object(FileMetadataEvent, "to_dict", return_value=False):
            assert self.bytesFileMetadataEvent.to_dict() == {}
        with mock.patch.object(FileMetadataEvent, "from_dict", return_value=False):
            assert self.bytesFileMetadataEvent.from_dict(data) == False
        with mock.patch.object(FileMetadataEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileMetadataEvent.check_attributes_conformity() == False

        self.bytesFileMetadataEvent.lock()
        assert self.bytesFileMetadataEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileMetadataEvent.from_dict(data) == False

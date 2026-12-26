"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileMetadataEvents.fileMetadataEvent import *

class Test_fileMetadataEvent_u(unittest.TestCase):
    """
        testing class of the FileMetadataEvent

            attribute:
                fileMetadataEvent: class to test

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
        self.fileMetadataEvent = FileMetadataEvent(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetFilePath="data/report.txt",
            targetFileName="report.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileMetadataEvent",
            event="file metadata event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileMetadataEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileMetadataEvent",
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
        assert isinstance(self.fileMetadataEvent, FileMetadataEvent)
        assert isinstance(self.fileMetadataEvent, ClassMetadataEvent)
        assert isinstance(self.fileMetadataEvent, FileEvent)
        assert isinstance(self.fileMetadataEvent, ClassEvent)
        assert isinstance(self.fileMetadataEvent, Event)
        assert isinstance(self.fileMetadataEvent, MainClass)
        assert isinstance(self.fileMetadataEvent, Exception)

        assert self.fileMetadataEvent.id == 1
        assert self.fileMetadataEvent.metadataField == "extraData"
        assert self.fileMetadataEvent.modifiedKeys == ["timeout", "retries"]
        assert self.fileMetadataEvent.targetFilePath == "data/report.txt"
        assert self.fileMetadataEvent.targetFileName == "report.txt"
        assert self.fileMetadataEvent.targetFileSize == 100
        assert self.fileMetadataEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileMetadataEvent.targetId == 42
        assert self.fileMetadataEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.fileMetadataEvent.eventType == "fileMetadataEvent"
        assert self.fileMetadataEvent.classType == "FileMetadataEvent"
        assert self.fileMetadataEvent.className == "FileMetadataEvent"
        assert self.fileMetadataEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = FileMetadataEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.metadataField == ""
        assert defaultEvent.modifiedKeys == []
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "fileMetadataEvent"
        assert defaultEvent.event == "file metadata event"
        assert defaultEvent.classType == "FileMetadataEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(FileMetadataEvent):
            raise defaultEvent
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvent
        with self.assertRaises(FileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            FileMetadataEvent(metadataField=123)
        with self.assertRaises(TypeError):
            FileMetadataEvent(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FileMetadataEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileMetadataEvent.to_dict()
        createdEvent = FileMetadataEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, FileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileMetadataEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileMetadataEvent.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.fileMetadataEvent.to_json()
        createdEvent = FileMetadataEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == self.fileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.fileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileMetadataEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FileMetadataEvent.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.fileMetadataEvent.to_bytes()
        createdEvent = FileMetadataEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == self.fileMetadataEvent.metadataField
        assert createdEvent.modifiedKeys == self.fileMetadataEvent.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FileMetadataEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FileMetadataEvent.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


    ###properties###
    def test_metadataField(self):
        assert self.fileMetadataEvent.metadataField == "extraData"

    def test_metadataField_setter(self):
        self.fileMetadataEvent.metadataField = "description"
        assert self.fileMetadataEvent.metadataField == "description"

        self.fileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileMetadataEvent.metadataField = "blocked"
        self.fileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileMetadataEvent.metadataField = 123

    def test_modifiedKeys(self):
        assert self.fileMetadataEvent.modifiedKeys == ["timeout", "retries"]

    def test_modifiedKeys_setter(self):
        self.fileMetadataEvent.modifiedKeys = ["host", "port"]
        assert self.fileMetadataEvent.modifiedKeys == ["host", "port"]

        self.fileMetadataEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.fileMetadataEvent.modifiedKeys = ["blocked"]
        self.fileMetadataEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.fileMetadataEvent.modifiedKeys = "not_a_list"


    ###methods###
    """check methods"""
    def test_check_metadataField_conformity(self):
        assert self.fileMetadataEvent.check_metadataField_conformity() == True
        with mock.patch.object(self.fileMetadataEvent, "_metadataField", new=123):
            assert self.fileMetadataEvent.check_metadataField_conformity() == False

    def test_check_modifiedKeys_conformity(self):
        assert self.fileMetadataEvent.check_modifiedKeys_conformity() == True
        with mock.patch.object(self.fileMetadataEvent, "_modifiedKeys", new="bad"):
            assert self.fileMetadataEvent.check_modifiedKeys_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.fileMetadataEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileMetadataEvent.check_attributes_conformity() == False

        with patch.object(self.fileMetadataEvent, 'check_metadataField_conformity', return_value=False):
            assert self.fileMetadataEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "metadataField": "sourceName",
            "modifiedKeys": ["origin"],
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.fileMetadataEvent.update(updateData) == True
        assert self.fileMetadataEvent.id == 99
        assert self.fileMetadataEvent.metadataField == "sourceName"
        assert self.fileMetadataEvent.modifiedKeys == ["origin"]
        assert self.fileMetadataEvent.targetId == 88

        assert self.fileMetadataEvent.update(False) == False
        assert self.fileMetadataEvent.update({"unknownOnly": 123}) == False

        self.fileMetadataEvent._readOnly = True
        assert self.fileMetadataEvent.update(updateData) == False
        self.fileMetadataEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.fileMetadataEvent.to_dict()
        assert data["id"] == 1
        assert data["metadataField"] == "extraData"
        assert data["modifiedKeys"] == ["timeout", "retries"]
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.fileMetadataEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.fileMetadataEvent, 'check_conformity', return_value=False):
            assert self.fileMetadataEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.fileMetadataEvent.to_dict()
        data["metadataField"] = "description"
        data["modifiedKeys"] = ["summary"]
        assert self.fileMetadataEvent.from_dict(data) == True
        assert self.fileMetadataEvent.metadataField == "description"
        assert self.fileMetadataEvent.modifiedKeys == ["summary"]

        assert self.fileMetadataEvent.from_dict(False) == False
        assert self.fileMetadataEvent.from_dict({"bad": "dict"}) == False

        self.fileMetadataEvent._readOnly = True
        assert self.fileMetadataEvent.from_dict(data) == False
        self.fileMetadataEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.fileMetadataEvent)
        assert "id: 1" in strOutput
        assert "metadataField: extraData" in strOutput
        assert "modifiedKeys: ['timeout', 'retries']" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.fileMetadataEvent, 'check_conformity', return_value=False):
            assert str(self.fileMetadataEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = File(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.fileMetadataEvent.set_target_from_file, self.fileMetadataEvent.set_target_from_instance):
            self.fileMetadataEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.fileMetadataEvent.targetId == 55
            assert self.fileMetadataEvent.targetClassUuid == sourceFile.uuid
            assert self.fileMetadataEvent.targetClassName == "CustomFile"
            assert self.fileMetadataEvent.targetClassId == 12
            assert self.fileMetadataEvent.targetClassCode == 0x120
            assert self.fileMetadataEvent.targetFilePath == sourceFile.filePath
            assert self.fileMetadataEvent.targetFileName == sourceFile.fileName
            assert self.fileMetadataEvent.targetFileSize == sourceFile.fileSize
            assert self.fileMetadataEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.fileMetadataEvent.targetId == 55
            assert self.fileMetadataEvent.targetFileSize == sourceFile.fileSize

        self.fileMetadataEvent.lock()
        assert self.fileMetadataEvent.set_target_from_file(sourceFile) == False
        assert self.fileMetadataEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.fileMetadataEvent.to_dict()
        assert data["targetFilePath"] == "data/report.txt"
        assert data["targetFileName"] == "report.txt"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FileMetadataEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.txt"
        assert rebuilt.targetFileName == "report.txt"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.fileMetadataEvent.update({
            "targetFilePath": "data/updated.txt",
            "targetFileName": "updated.txt",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.fileMetadataEvent.targetFilePath == "data/updated.txt"
        assert self.fileMetadataEvent.targetFileName == "updated.txt"
        assert self.fileMetadataEvent.targetFileSize == 88
        assert self.fileMetadataEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.fileMetadataEvent.targetId == 43
        assert self.fileMetadataEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            FileMetadataEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileMetadataEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileMetadataEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileMetadataEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.fileMetadataEvent, attrName, new=badValue):
                assert self.fileMetadataEvent.check_attributes_conformity() == False
                assert self.fileMetadataEvent.to_dict() == {}
                assert str(self.fileMetadataEvent) == "class not conform"

        with patch.object(ClassMetadataEvent, 'check_attributes_conformity', return_value=False):
            assert self.fileMetadataEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.fileMetadataEvent)
        assert "targetFilePath: data/report.txt" in strOutput
        assert "targetFileName: report.txt" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FileMetadataEvent(
            metadataField="_identity",
            modifiedKeys=['description', 'tags'],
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
            event="file metadata event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMetadataEvent_identity",
            description="instance of file metadata event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMetadataEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a file metadata event_identity",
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
                FileMetadataEvent.__init_from_dict__(instance.to_dict()),
                FileMetadataEvent.__init_from_json__(instance.to_json()),
                FileMetadataEvent.__init_from_bytes__(instance.to_bytes())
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
        instance = FileMetadataEvent(modifiedKeys=data, readOnly=False)

        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

        data = ["description"]
        instance.modifiedKeys = data
        data.append("intrus")
        assert "intrus" not in instance.modifiedKeys

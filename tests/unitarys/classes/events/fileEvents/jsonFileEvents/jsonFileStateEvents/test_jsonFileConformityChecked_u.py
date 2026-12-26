"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileConformityChecked import *

class Test_jsonFileConformityChecked_u(unittest.TestCase):
    """
        testing class of the JsonFileConformityChecked

            attribute:
                jsonFileConformityChecked: class to test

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
        self.jsonFileConformityChecked = JsonFileConformityChecked(
            id=1,
            stateName="isConform",
            oldState="False",
            newState="True",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileStateEvent",
            event="json file conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileConformityChecked, JsonFileConformityChecked)
        assert isinstance(self.jsonFileConformityChecked, FileStateChanged)
        assert isinstance(self.jsonFileConformityChecked, FileStateEvent)
        assert isinstance(self.jsonFileConformityChecked, ClassStateEvent)
        assert isinstance(self.jsonFileConformityChecked, JsonFileEvent)
        assert isinstance(self.jsonFileConformityChecked, ClassEvent)
        assert isinstance(self.jsonFileConformityChecked, Event)
        assert isinstance(self.jsonFileConformityChecked, MainClass)
        assert isinstance(self.jsonFileConformityChecked, Exception)

        assert self.jsonFileConformityChecked.id == 1
        assert self.jsonFileConformityChecked.stateName == "isConform"
        assert self.jsonFileConformityChecked.oldState == "False"
        assert self.jsonFileConformityChecked.newState == "True"
        assert self.jsonFileConformityChecked.targetFilePath == "data/report.json"
        assert self.jsonFileConformityChecked.targetFileName == "report.json"
        assert self.jsonFileConformityChecked.targetFileSize == 100
        assert self.jsonFileConformityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileConformityChecked.targetId == 42
        assert self.jsonFileConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileConformityChecked.eventType == "jsonFileStateEvent"
        assert self.jsonFileConformityChecked.event == "json file conformity checked"
        assert self.jsonFileConformityChecked.classType == "JsonFileConformityChecked"
        assert self.jsonFileConformityChecked.className == "JsonFileConformityChecked"
        assert self.jsonFileConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileStateEvent"
        assert defaultEvt.event == "json file conformity checked"
        assert defaultEvt.classType == "JsonFileConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileConformityChecked):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            JsonFileConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileConformityChecked.to_dict()
        createdEvent = JsonFileConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileConformityChecked.to_json()
        createdEvent = JsonFileConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileConformityChecked.to_bytes()
        createdEvent = JsonFileConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileConformityChecked.set_target_from_file, self.jsonFileConformityChecked.set_target_from_instance):
            self.jsonFileConformityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileConformityChecked.targetId == 55
            assert self.jsonFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileConformityChecked.targetClassName == "CustomFile"
            assert self.jsonFileConformityChecked.targetClassId == 12
            assert self.jsonFileConformityChecked.targetClassCode == 0x120
            assert self.jsonFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonFileConformityChecked.targetFileName == sourceFile.fileName
            assert self.jsonFileConformityChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonFileConformityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileConformityChecked.targetId == 55
            assert self.jsonFileConformityChecked.targetFileSize == sourceFile.fileSize

        self.jsonFileConformityChecked.lock()
        assert self.jsonFileConformityChecked.set_target_from_file(sourceFile) == False
        assert self.jsonFileConformityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileConformityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileConformityChecked.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileConformityChecked.targetFilePath == "data/updated.json"
        assert self.jsonFileConformityChecked.targetFileName == "updated.json"
        assert self.jsonFileConformityChecked.targetFileSize == 88
        assert self.jsonFileConformityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileConformityChecked.targetId == 43
        assert self.jsonFileConformityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileConformityChecked(
            stateName="isConform_identity",
            oldState="False_identity",
            newState="True_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileConformityChecked_identity",
            description="instance of json file conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file conformity checked event_identity",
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
                JsonFileConformityChecked.__init_from_dict__(instance.to_dict()),
                JsonFileConformityChecked.__init_from_json__(instance.to_json()),
                JsonFileConformityChecked.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFileConformityChecked, FileEvent)
        assert isinstance(self.jsonFileConformityChecked, FileStateEvent)
        assert isinstance(self.jsonFileConformityChecked, FileStateChanged)
        assert isinstance(self.jsonFileConformityChecked, FileConformityChecked)
        assert isinstance(self.jsonFileConformityChecked, JsonFileEvent)
        assert isinstance(self.jsonFileConformityChecked, JsonFileStateEvent)
        assert isinstance(self.jsonFileConformityChecked, JsonFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileConformityChecked.set_target_from_file, self.jsonFileConformityChecked.set_target_from_instance):
            self.jsonFileConformityChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.jsonFileConformityChecked.targetJsonIsValid == True
            assert self.jsonFileConformityChecked.targetJsonRootType == "object"
            assert self.jsonFileConformityChecked.targetJsonLength == 2

            checksum = self.jsonFileConformityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileConformityChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileConformityChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileConformityChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileConformityChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileConformityChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileConformityChecked, attrName, newValue)
            assert getattr(self.jsonFileConformityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileConformityChecked, attrName, badValue)

            assert getattr(self.jsonFileConformityChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileConformityChecked, attrName)
            assert getattr(self.jsonFileConformityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileConformityChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonFileConformityChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonFileConformityChecked.check_attributes_conformity() == False
            assert self.jsonFileConformityChecked.to_dict() == {}
            assert str(self.jsonFileConformityChecked) == "class not conform"

            setattr(self.jsonFileConformityChecked, f"_{attrName}", goodValue)
            assert self.jsonFileConformityChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileConformityChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileConformityChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileConformityChecked
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileConformityChecked.to_dict()
        checksum = self.jsonFileConformityChecked.checksum

        assert self.jsonFileConformityChecked.update("not_a_dict") == False
        assert self.jsonFileConformityChecked.update({"unknownKey": 1}) == False
        assert self.jsonFileConformityChecked.from_dict("not_a_dict") == False
        assert self.jsonFileConformityChecked.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileConformityChecked.checksum == checksum

        with mock.patch.object(FileConformityChecked, "to_dict", return_value=False):
            assert self.jsonFileConformityChecked.to_dict() == {}
        with mock.patch.object(FileConformityChecked, "from_dict", return_value=False):
            assert self.jsonFileConformityChecked.from_dict(data) == False
        with mock.patch.object(FileConformityChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonFileConformityChecked.check_attributes_conformity() == False

        self.jsonFileConformityChecked.lock()
        assert self.jsonFileConformityChecked.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileConformityChecked.from_dict(data) == False

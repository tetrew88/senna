"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCloned import *

class Test_jsonConfigFileCloned_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileCloned

            attribute:
                jsonConfigFileCloned: class to test

            test list:
                class conformity
                creation

                properties:
                    cloneId
                    cloneUuid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_cloneId_conformity
                        check_cloneUuid_conformity
                        check_attributes_conformity

                    set methods:
                        set_clone_from_instance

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonConfigFileCloned = JsonConfigFileCloned(
            id=1,
            cloneId=99,
            cloneUuid="test-clone-uuid-5678",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileLifeCycleEvent",
            event="json config file cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileCloned",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileCloned",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileClonedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileCloned, JsonConfigFileCloned)
        assert isinstance(self.jsonConfigFileCloned, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileCloned, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileCloned, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileCloned, ClassEvent)
        assert isinstance(self.jsonConfigFileCloned, Event)
        assert isinstance(self.jsonConfigFileCloned, MainClass)
        assert isinstance(self.jsonConfigFileCloned, Exception)

        assert self.jsonConfigFileCloned.id == 1
        assert self.jsonConfigFileCloned.cloneId == 99
        assert self.jsonConfigFileCloned.cloneUuid == "test-clone-uuid-5678"
        assert self.jsonConfigFileCloned.targetFilePath == "data/report.json"
        assert self.jsonConfigFileCloned.targetFileName == "report.json"
        assert self.jsonConfigFileCloned.targetFileSize == 100
        assert self.jsonConfigFileCloned.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileCloned.targetId == 42
        assert self.jsonConfigFileCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileCloned.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileCloned.targetClassId == 10
        assert self.jsonConfigFileCloned.targetClassCode == 0x100
        assert self.jsonConfigFileCloned.eventType == "jsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileCloned.event == "json config file cloned"
        assert self.jsonConfigFileCloned.classType == "JsonConfigFileCloned"
        assert self.jsonConfigFileCloned.className == "JsonConfigFileCloned"
        assert self.jsonConfigFileCloned.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileCloned = JsonConfigFileCloned(readOnly=False)
        assert defaultFileCloned.id == 0
        assert defaultFileCloned.cloneId == 0
        assert defaultFileCloned.cloneUuid == ""
        assert defaultFileCloned.targetId == 0
        assert defaultFileCloned.targetClassUuid == ""
        assert defaultFileCloned.eventType == "jsonConfigFileLifeCycleEvent"
        assert defaultFileCloned.event == "json config file cloned"
        assert defaultFileCloned.classType == "JsonConfigFileCloned"
        assert defaultFileCloned.className == "JsonConfigFileCloned"
        assert defaultFileCloned.isConform == True

        with self.assertRaises(JsonConfigFileCloned):
            raise defaultFileCloned
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileCloned
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileCloned
        with self.assertRaises(ClassEvent):
            raise defaultFileCloned
        with self.assertRaises(Event):
            raise defaultFileCloned

        with self.assertRaises(TypeError):
            JsonConfigFileCloned(cloneId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileCloned(cloneUuid=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileCloned.to_dict()
        createdEvent = JsonConfigFileCloned.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.cloneId == validDict["cloneId"]
        assert createdEvent.cloneUuid == validDict["cloneUuid"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonConfigFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCloned.__init_from_dict__({"cloneId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileCloned.to_json()
        createdEvent = JsonConfigFileCloned.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonConfigFileCloned.id
        assert createdEvent.cloneId == self.jsonConfigFileCloned.cloneId
        assert createdEvent.cloneUuid == self.jsonConfigFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCloned.__init_from_json__(json.dumps({"cloneId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileCloned.to_bytes()
        createdEvent = JsonConfigFileCloned.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileCloned)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonConfigFileCloned.id
        assert createdEvent.cloneId == self.jsonConfigFileCloned.cloneId
        assert createdEvent.cloneUuid == self.jsonConfigFileCloned.cloneUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileCloned.__init_from_bytes__(json.dumps({"cloneId": 1}).encode(BYTES_ENCODING))


    ###properties###
    def test_cloneId(self):
        assert self.jsonConfigFileCloned.cloneId == 99

    def test_cloneId_setter(self):
        self.jsonConfigFileCloned.cloneId = 150
        assert self.jsonConfigFileCloned.cloneId == 150

        self.jsonConfigFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileCloned.cloneId = 200
        self.jsonConfigFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileCloned.cloneId = "invalid"

    def test_cloneUuid(self):
        assert self.jsonConfigFileCloned.cloneUuid == "test-clone-uuid-5678"

    def test_cloneUuid_setter(self):
        self.jsonConfigFileCloned.cloneUuid = "new-clone-uuid-9999"
        assert self.jsonConfigFileCloned.cloneUuid == "new-clone-uuid-9999"

        self.jsonConfigFileCloned._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileCloned.cloneUuid = "blocked"
        self.jsonConfigFileCloned._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileCloned.cloneUuid = 123


    ###methods###
    """check methods"""
    def test_check_cloneId_conformity(self):
        assert self.jsonConfigFileCloned.check_cloneId_conformity() == True
        with mock.patch.object(self.jsonConfigFileCloned, "_cloneId", new="bad"):
            assert self.jsonConfigFileCloned.check_cloneId_conformity() == False

    def test_check_cloneUuid_conformity(self):
        assert self.jsonConfigFileCloned.check_cloneUuid_conformity() == True
        with mock.patch.object(self.jsonConfigFileCloned, "_cloneUuid", new=123):
            assert self.jsonConfigFileCloned.check_cloneUuid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileCloned.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileCloned.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileCloned, 'check_cloneId_conformity', return_value=False):
            assert self.jsonConfigFileCloned.check_attributes_conformity() == False

    """set methods"""
    def test_set_clone_from_instance(self):
        clonedObj = JsonConfigFile(id=202, className="ClonedSensor", classId=15, classCode=0x150)
        assert self.jsonConfigFileCloned.set_clone_from_instance(clonedObj) == True
        assert self.jsonConfigFileCloned.cloneId == 202
        assert self.jsonConfigFileCloned.cloneUuid == clonedObj.uuid

        assert self.jsonConfigFileCloned.set_clone_from_instance("not_a_mainclass") == False

        self.jsonConfigFileCloned._readOnly = True
        assert self.jsonConfigFileCloned.set_clone_from_instance(clonedObj) == False
        self.jsonConfigFileCloned._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "cloneId": 303,
            "cloneUuid": "updated-clone-uuid",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileCloned.update(updateData) == True
        assert self.jsonConfigFileCloned.id == 99
        assert self.jsonConfigFileCloned.cloneId == 303
        assert self.jsonConfigFileCloned.cloneUuid == "updated-clone-uuid"
        assert self.jsonConfigFileCloned.targetId == 88

        assert self.jsonConfigFileCloned.update(False) == False
        assert self.jsonConfigFileCloned.update({"unknownOnly": 123}) == False

        self.jsonConfigFileCloned._readOnly = True
        assert self.jsonConfigFileCloned.update(updateData) == False
        self.jsonConfigFileCloned._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileCloned.to_dict()
        assert data["id"] == 1
        assert data["cloneId"] == 99
        assert data["cloneUuid"] == "test-clone-uuid-5678"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileCloned.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileCloned, 'check_conformity', return_value=False):
            assert self.jsonConfigFileCloned.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileCloned.to_dict()
        data["cloneId"] = 404
        data["cloneUuid"] = "from-dict-clone-uuid"
        assert self.jsonConfigFileCloned.from_dict(data) == True
        assert self.jsonConfigFileCloned.cloneId == 404
        assert self.jsonConfigFileCloned.cloneUuid == "from-dict-clone-uuid"

        assert self.jsonConfigFileCloned.from_dict(False) == False
        assert self.jsonConfigFileCloned.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileCloned._readOnly = True
        assert self.jsonConfigFileCloned.from_dict(data) == False
        self.jsonConfigFileCloned._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileCloned)
        assert "id: 1" in strOutput
        assert "cloneId: 99" in strOutput
        assert "cloneUuid: test-clone-uuid-5678" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileCloned, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileCloned) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileCloned.set_target_from_file, self.jsonConfigFileCloned.set_target_from_instance):
            self.jsonConfigFileCloned.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCloned.targetId == 55
            assert self.jsonConfigFileCloned.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCloned.targetClassName == "CustomFile"
            assert self.jsonConfigFileCloned.targetClassId == 12
            assert self.jsonConfigFileCloned.targetClassCode == 0x120
            assert self.jsonConfigFileCloned.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCloned.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileCloned.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileCloned.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileCloned.targetId == 55
            assert self.jsonConfigFileCloned.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileCloned.lock()
        assert self.jsonConfigFileCloned.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileCloned.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileCloned.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileCloned.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileCloned.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileCloned.targetFileName == "updated.json"
        assert self.jsonConfigFileCloned.targetFileSize == 88
        assert self.jsonConfigFileCloned.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileCloned.targetId == 43
        assert self.jsonConfigFileCloned.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonConfigFileCloned.checksum

        assert self.jsonConfigFileCloned.set_clone_from_instance(MainClass(id=9)) == False
        assert self.jsonConfigFileCloned.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileCloned(
            cloneId=1,
            cloneUuid="_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            eventType="fileLifeCycleEvent_identity",
            event="json config file cloned_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCloned_identity",
            description="instance of json config file cloned event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCloned_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file cloned event_identity",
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
                JsonConfigFileCloned.__init_from_dict__(instance.to_dict()),
                JsonConfigFileCloned.__init_from_json__(instance.to_json()),
                JsonConfigFileCloned.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileCloned, FileEvent)
        assert isinstance(self.jsonConfigFileCloned, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileCloned, FileCloned)
        assert isinstance(self.jsonConfigFileCloned, JsonFileEvent)
        assert isinstance(self.jsonConfigFileCloned, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileCloned, JsonFileCloned)
        assert isinstance(self.jsonConfigFileCloned, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileCloned, ConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileCloned, ConfigFileCloned)
        assert isinstance(self.jsonConfigFileCloned, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileCloned, JsonConfigFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileCloned.set_target_from_file, self.jsonConfigFileCloned.set_target_from_instance):
            self.jsonConfigFileCloned.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCloned.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCloned.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCloned.targetJsonIsValid == True
            assert self.jsonConfigFileCloned.targetJsonRootType == "object"
            assert self.jsonConfigFileCloned.targetJsonLength == 2

            checksum = self.jsonConfigFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileCloned.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileCloned()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileCloned, attrName, newValue)
            assert getattr(self.jsonConfigFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileCloned, attrName, badValue)

            assert getattr(self.jsonConfigFileCloned, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileCloned, attrName)
            assert getattr(self.jsonConfigFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileCloned, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileCloned, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileCloned.check_attributes_conformity() == False
            assert self.jsonConfigFileCloned.to_dict() == {}
            assert str(self.jsonConfigFileCloned) == "class not conform"

            setattr(self.jsonConfigFileCloned, f"_{attrName}", goodValue)
            assert self.jsonConfigFileCloned.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileCloned.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileCloned.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileCloned
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileCloned.set_target_from_file, self.jsonConfigFileCloned.set_target_from_instance):
            self.jsonConfigFileCloned.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileCloned.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileCloned.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileCloned.targetConfigIsValid == True
            assert self.jsonConfigFileCloned.targetConfigFormat == "json"
            assert self.jsonConfigFileCloned.targetConfigIsComplete == True

            checksum = self.jsonConfigFileCloned.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileCloned.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileCloned()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileCloned(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileCloned, attrName, newValue)
            assert getattr(self.jsonConfigFileCloned, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileCloned, attrName, badValue)

            assert getattr(self.jsonConfigFileCloned, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileCloned, attrName)
            assert getattr(self.jsonConfigFileCloned, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileCloned, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileCloned, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileCloned.check_attributes_conformity() == False
            assert self.jsonConfigFileCloned.to_dict() == {}
            assert str(self.jsonConfigFileCloned) == "class not conform"

            setattr(self.jsonConfigFileCloned, f"_{attrName}", goodValue)
            assert self.jsonConfigFileCloned.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileCloned.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileCloned.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileCloned(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileCloned
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileCloned.to_dict()
        checksum = self.jsonConfigFileCloned.checksum

        assert self.jsonConfigFileCloned.update("not_a_dict") == False
        assert self.jsonConfigFileCloned.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileCloned.from_dict("not_a_dict") == False
        assert self.jsonConfigFileCloned.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileCloned.checksum == checksum

        with mock.patch.object(JsonFileCloned, "to_dict", return_value=False):
            assert self.jsonConfigFileCloned.to_dict() == {}
        with mock.patch.object(JsonFileCloned, "from_dict", return_value=False):
            assert self.jsonConfigFileCloned.from_dict(data) == False
        with mock.patch.object(JsonFileCloned, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileCloned.check_attributes_conformity() == False

        self.jsonConfigFileCloned.lock()
        assert self.jsonConfigFileCloned.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileCloned.from_dict(data) == False


    def test_basic_file_clone_is_refused(self):
        checksum = self.jsonConfigFileCloned.checksum
        assert self.jsonConfigFileCloned.set_clone_from_instance(File(id=2)) == False
        assert self.jsonConfigFileCloned.checksum == checksum

        assert self.jsonConfigFileCloned.set_clone_from_instance(JsonConfigFile(id=2)) == True
        assert self.jsonConfigFileCloned.cloneId == 2
        self.jsonConfigFileCloned.lock()
        assert self.jsonConfigFileCloned.set_clone_from_instance(JsonConfigFile(id=3)) == False
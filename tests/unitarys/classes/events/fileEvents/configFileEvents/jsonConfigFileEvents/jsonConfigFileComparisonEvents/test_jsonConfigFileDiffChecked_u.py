"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileComparisonEvents.jsonConfigFileDiffChecked import *

class Test_jsonConfigFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileDiffChecked

            attribute:
                jsonConfigFileDiffChecked: class to test

            test list:
                class conformity
                creation

                properties:
                    differences
                    isEqual

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_differences_conformity
                        check_isEqual_conformity
                        check_attributes_conformity

                    compare methods:
                        compare_instances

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
        self.jsonConfigFileDiffChecked = JsonConfigFileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="jsonConfigFileComparisonEvent",
            event="json config file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileDiffChecked, JsonConfigFileDiffChecked)
        assert isinstance(self.jsonConfigFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, ClassEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, Event)
        assert isinstance(self.jsonConfigFileDiffChecked, MainClass)
        assert isinstance(self.jsonConfigFileDiffChecked, Exception)

        assert self.jsonConfigFileDiffChecked.id == 1
        assert self.jsonConfigFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.jsonConfigFileDiffChecked.isEqual == False
        assert self.jsonConfigFileDiffChecked.comparedId == 99
        assert self.jsonConfigFileDiffChecked.targetFilePath == "data/report.json"
        assert self.jsonConfigFileDiffChecked.targetFileName == "report.json"
        assert self.jsonConfigFileDiffChecked.targetFileSize == 100
        assert self.jsonConfigFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileDiffChecked.targetId == 42
        assert self.jsonConfigFileDiffChecked.eventType == "jsonConfigFileComparisonEvent"
        assert self.jsonConfigFileDiffChecked.classType == "JsonConfigFileDiffChecked"
        assert self.jsonConfigFileDiffChecked.className == "JsonConfigFileDiffChecked"
        assert self.jsonConfigFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileComparisonEvent"
        assert defaultEvt.event == "json config file diff checked"
        assert defaultEvt.classType == "JsonConfigFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileDiffChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileDiffChecked.to_dict()
        createdEvent = JsonConfigFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileDiffChecked.to_json()
        createdEvent = JsonConfigFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileDiffChecked)
        assert createdEvent.differences == self.jsonConfigFileDiffChecked.differences
        assert createdEvent.isEqual == self.jsonConfigFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileDiffChecked.to_bytes()
        createdEvent = JsonConfigFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileDiffChecked)
        assert createdEvent.differences == self.jsonConfigFileDiffChecked.differences
        assert createdEvent.isEqual == self.jsonConfigFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.jsonConfigFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.jsonConfigFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.jsonConfigFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.jsonConfigFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileDiffChecked.differences = {}
        self.jsonConfigFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.jsonConfigFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.jsonConfigFileDiffChecked.isEqual = True
        assert self.jsonConfigFileDiffChecked.isEqual == True

        self.jsonConfigFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileDiffChecked.isEqual = False
        self.jsonConfigFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.jsonConfigFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.jsonConfigFileDiffChecked, "_differences", new="bad"):
            assert self.jsonConfigFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.jsonConfigFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.jsonConfigFileDiffChecked, "_isEqual", new="bad"):
            assert self.jsonConfigFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = JsonConfigFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = JsonConfigFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.jsonConfigFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.jsonConfigFileDiffChecked.targetId == 10
        assert self.jsonConfigFileDiffChecked.comparedId == 20
        assert self.jsonConfigFileDiffChecked.isEqual == False
        assert self.jsonConfigFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.jsonConfigFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.jsonConfigFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.jsonConfigFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.jsonConfigFileDiffChecked._readOnly = True
        assert self.jsonConfigFileDiffChecked.compare_instances(inst1, inst2) == False
        self.jsonConfigFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileDiffChecked.update(updateData) == True
        assert self.jsonConfigFileDiffChecked.id == 99
        assert self.jsonConfigFileDiffChecked.differences == {}
        assert self.jsonConfigFileDiffChecked.isEqual == True
        assert self.jsonConfigFileDiffChecked.comparedId == 88

        assert self.jsonConfigFileDiffChecked.update(False) == False
        assert self.jsonConfigFileDiffChecked.update({"unknownOnly": 123}) == False

        self.jsonConfigFileDiffChecked._readOnly = True
        assert self.jsonConfigFileDiffChecked.update(updateData) == False
        self.jsonConfigFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileDiffChecked, 'check_conformity', return_value=False):
            assert self.jsonConfigFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.jsonConfigFileDiffChecked.from_dict(data) == True
        assert self.jsonConfigFileDiffChecked.differences == {}
        assert self.jsonConfigFileDiffChecked.isEqual == True

        assert self.jsonConfigFileDiffChecked.from_dict(False) == False
        assert self.jsonConfigFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileDiffChecked._readOnly = True
        assert self.jsonConfigFileDiffChecked.from_dict(data) == False
        self.jsonConfigFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.jsonConfigFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileDiffChecked) == "class not conform"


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

        for setTarget in (self.jsonConfigFileDiffChecked.set_target_from_file, self.jsonConfigFileDiffChecked.set_target_from_instance):
            self.jsonConfigFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDiffChecked.targetId == 55
            assert self.jsonConfigFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDiffChecked.targetClassName == "CustomFile"
            assert self.jsonConfigFileDiffChecked.targetClassId == 12
            assert self.jsonConfigFileDiffChecked.targetClassCode == 0x120
            assert self.jsonConfigFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileDiffChecked.targetId == 55
            assert self.jsonConfigFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileDiffChecked.lock()
        assert self.jsonConfigFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileDiffChecked.update({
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
        assert self.jsonConfigFileDiffChecked.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileDiffChecked.targetFileName == "updated.json"
        assert self.jsonConfigFileDiffChecked.targetFileSize == 88
        assert self.jsonConfigFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileDiffChecked.targetId == 43
        assert self.jsonConfigFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.jsonConfigFileDiffChecked.checksum

        assert self.jsonConfigFileDiffChecked.compare_instances(JsonConfigFile(id=9), MainClass(id=9)) == False
        assert self.jsonConfigFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="json config file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of json config file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file diff checked event_identity",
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
                JsonConfigFileDiffChecked.__init_from_dict__(instance.to_dict()),
                JsonConfigFileDiffChecked.__init_from_json__(instance.to_json()),
                JsonConfigFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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

        assert instance.differences is instance.differences
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    def test_constructor_and_setter_copy_differences(self):
        data = {"audit": {"history": [1]}}
        instance = JsonConfigFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonConfigFileDiffChecked, FileEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, FileDiffChecked)
        assert isinstance(self.jsonConfigFileDiffChecked, JsonFileEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, JsonFileComparisonEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, JsonFileDiffChecked)
        assert isinstance(self.jsonConfigFileDiffChecked, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, ConfigFileComparisonEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, ConfigFileDiffChecked)
        assert isinstance(self.jsonConfigFileDiffChecked, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileDiffChecked, JsonConfigFileComparisonEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileDiffChecked.set_target_from_file, self.jsonConfigFileDiffChecked.set_target_from_instance):
            self.jsonConfigFileDiffChecked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDiffChecked.targetJsonIsValid == True
            assert self.jsonConfigFileDiffChecked.targetJsonRootType == "object"
            assert self.jsonConfigFileDiffChecked.targetJsonLength == 2

            checksum = self.jsonConfigFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileDiffChecked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileDiffChecked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileDiffChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileDiffChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileDiffChecked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileDiffChecked, attrName)
            assert getattr(self.jsonConfigFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileDiffChecked.to_dict() == {}
            assert str(self.jsonConfigFileDiffChecked) == "class not conform"

            setattr(self.jsonConfigFileDiffChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileDiffChecked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileDiffChecked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileDiffChecked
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

        for setTarget in (self.jsonConfigFileDiffChecked.set_target_from_file, self.jsonConfigFileDiffChecked.set_target_from_instance):
            self.jsonConfigFileDiffChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDiffChecked.targetConfigIsValid == True
            assert self.jsonConfigFileDiffChecked.targetConfigFormat == "json"
            assert self.jsonConfigFileDiffChecked.targetConfigIsComplete == True

            checksum = self.jsonConfigFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileDiffChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileDiffChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDiffChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileDiffChecked, attrName, newValue)
            assert getattr(self.jsonConfigFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileDiffChecked, attrName, badValue)

            assert getattr(self.jsonConfigFileDiffChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileDiffChecked, attrName)
            assert getattr(self.jsonConfigFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == False
            assert self.jsonConfigFileDiffChecked.to_dict() == {}
            assert str(self.jsonConfigFileDiffChecked) == "class not conform"

            setattr(self.jsonConfigFileDiffChecked, f"_{attrName}", goodValue)
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileDiffChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileDiffChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileDiffChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileDiffChecked.to_dict()
        checksum = self.jsonConfigFileDiffChecked.checksum

        assert self.jsonConfigFileDiffChecked.update("not_a_dict") == False
        assert self.jsonConfigFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileDiffChecked.from_dict("not_a_dict") == False
        assert self.jsonConfigFileDiffChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileDiffChecked.checksum == checksum

        with mock.patch.object(JsonFileDiffChecked, "to_dict", return_value=False):
            assert self.jsonConfigFileDiffChecked.to_dict() == {}
        with mock.patch.object(JsonFileDiffChecked, "from_dict", return_value=False):
            assert self.jsonConfigFileDiffChecked.from_dict(data) == False
        with mock.patch.object(JsonFileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileDiffChecked.check_attributes_conformity() == False

        self.jsonConfigFileDiffChecked.lock()
        assert self.jsonConfigFileDiffChecked.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.jsonConfigFileDiffChecked.checksum

        for primary, compared in [(File(id=1), JsonConfigFile(id=2)), (JsonConfigFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.jsonConfigFileDiffChecked.compare_instances(primary, compared) == False

        assert self.jsonConfigFileDiffChecked.checksum == checksum
        assert self.jsonConfigFileDiffChecked.compare_instances(JsonConfigFile(id=1), JsonConfigFile(id=2)) == True
        self.jsonConfigFileDiffChecked.lock()
        assert self.jsonConfigFileDiffChecked.compare_instances(JsonConfigFile(id=1), JsonConfigFile(id=2)) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileComparisonEvents.configFileDiffChecked import *

class Test_configFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the ConfigFileDiffChecked

            attribute:
                configFileDiffChecked: class to test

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
        self.configFileDiffChecked = ConfigFileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileComparisonEvent",
            event="config file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileDiffChecked",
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
        assert isinstance(self.configFileDiffChecked, ConfigFileDiffChecked)
        assert isinstance(self.configFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.configFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.configFileDiffChecked, ConfigFileEvent)
        assert isinstance(self.configFileDiffChecked, ClassEvent)
        assert isinstance(self.configFileDiffChecked, Event)
        assert isinstance(self.configFileDiffChecked, MainClass)
        assert isinstance(self.configFileDiffChecked, Exception)

        assert self.configFileDiffChecked.id == 1
        assert self.configFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.configFileDiffChecked.isEqual == False
        assert self.configFileDiffChecked.comparedId == 99
        assert self.configFileDiffChecked.targetFilePath == "data/report.toml"
        assert self.configFileDiffChecked.targetFileName == "report.toml"
        assert self.configFileDiffChecked.targetFileSize == 100
        assert self.configFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileDiffChecked.targetId == 42
        assert self.configFileDiffChecked.eventType == "configFileComparisonEvent"
        assert self.configFileDiffChecked.classType == "ConfigFileDiffChecked"
        assert self.configFileDiffChecked.className == "ConfigFileDiffChecked"
        assert self.configFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileComparisonEvent"
        assert defaultEvt.event == "config file diff checked"
        assert defaultEvt.classType == "ConfigFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileDiffChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            ConfigFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            ConfigFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileDiffChecked.to_dict()
        createdEvent = ConfigFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileDiffChecked.to_json()
        createdEvent = ConfigFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileDiffChecked)
        assert createdEvent.differences == self.configFileDiffChecked.differences
        assert createdEvent.isEqual == self.configFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileDiffChecked.to_bytes()
        createdEvent = ConfigFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileDiffChecked)
        assert createdEvent.differences == self.configFileDiffChecked.differences
        assert createdEvent.isEqual == self.configFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.configFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.configFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.configFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.configFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileDiffChecked.differences = {}
        self.configFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.configFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.configFileDiffChecked.isEqual = True
        assert self.configFileDiffChecked.isEqual == True

        self.configFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileDiffChecked.isEqual = False
        self.configFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.configFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.configFileDiffChecked, "_differences", new="bad"):
            assert self.configFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.configFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.configFileDiffChecked, "_isEqual", new="bad"):
            assert self.configFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.configFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.configFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = ConfigFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = ConfigFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.configFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.configFileDiffChecked.targetId == 10
        assert self.configFileDiffChecked.comparedId == 20
        assert self.configFileDiffChecked.isEqual == False
        assert self.configFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.configFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.configFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.configFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.configFileDiffChecked._readOnly = True
        assert self.configFileDiffChecked.compare_instances(inst1, inst2) == False
        self.configFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileDiffChecked.update(updateData) == True
        assert self.configFileDiffChecked.id == 99
        assert self.configFileDiffChecked.differences == {}
        assert self.configFileDiffChecked.isEqual == True
        assert self.configFileDiffChecked.comparedId == 88

        assert self.configFileDiffChecked.update(False) == False
        assert self.configFileDiffChecked.update({"unknownOnly": 123}) == False

        self.configFileDiffChecked._readOnly = True
        assert self.configFileDiffChecked.update(updateData) == False
        self.configFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.configFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileDiffChecked, 'check_conformity', return_value=False):
            assert self.configFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.configFileDiffChecked.from_dict(data) == True
        assert self.configFileDiffChecked.differences == {}
        assert self.configFileDiffChecked.isEqual == True

        assert self.configFileDiffChecked.from_dict(False) == False
        assert self.configFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.configFileDiffChecked._readOnly = True
        assert self.configFileDiffChecked.from_dict(data) == False
        self.configFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.configFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.configFileDiffChecked) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.configFileDiffChecked.set_target_from_file, self.configFileDiffChecked.set_target_from_instance):
            self.configFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileDiffChecked.targetId == 55
            assert self.configFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.configFileDiffChecked.targetClassName == "CustomFile"
            assert self.configFileDiffChecked.targetClassId == 12
            assert self.configFileDiffChecked.targetClassCode == 0x120
            assert self.configFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.configFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.configFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.configFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileDiffChecked.targetId == 55
            assert self.configFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.configFileDiffChecked.lock()
        assert self.configFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.configFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileDiffChecked.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileDiffChecked.targetFilePath == "data/updated.toml"
        assert self.configFileDiffChecked.targetFileName == "updated.toml"
        assert self.configFileDiffChecked.targetFileSize == 88
        assert self.configFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileDiffChecked.targetId == 43
        assert self.configFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.configFileDiffChecked.checksum

        assert self.configFileDiffChecked.compare_instances(ConfigFile(id=9), MainClass(id=9)) == False
        assert self.configFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            event="config file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of config file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file diff checked event_identity",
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
                ConfigFileDiffChecked.__init_from_dict__(instance.to_dict()),
                ConfigFileDiffChecked.__init_from_json__(instance.to_json()),
                ConfigFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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
        instance = ConfigFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileDiffChecked, FileEvent)
        assert isinstance(self.configFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.configFileDiffChecked, FileDiffChecked)
        assert isinstance(self.configFileDiffChecked, ConfigFileEvent)
        assert isinstance(self.configFileDiffChecked, ConfigFileComparisonEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileDiffChecked.set_target_from_file, self.configFileDiffChecked.set_target_from_instance):
            self.configFileDiffChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.configFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.configFileDiffChecked.targetConfigIsValid == True
            assert self.configFileDiffChecked.targetConfigFormat == "toml"
            assert self.configFileDiffChecked.targetConfigIsComplete == True

            checksum = self.configFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.configFileDiffChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileDiffChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileDiffChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileDiffChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileDiffChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileDiffChecked, attrName, newValue)
            assert getattr(self.configFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileDiffChecked, attrName, badValue)

            assert getattr(self.configFileDiffChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileDiffChecked, attrName)
            assert getattr(self.configFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.configFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.configFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.configFileDiffChecked.check_attributes_conformity() == False
            assert self.configFileDiffChecked.to_dict() == {}
            assert str(self.configFileDiffChecked) == "class not conform"

            setattr(self.configFileDiffChecked, f"_{attrName}", goodValue)
            assert self.configFileDiffChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileDiffChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileDiffChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileDiffChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileDiffChecked.to_dict()
        checksum = self.configFileDiffChecked.checksum

        assert self.configFileDiffChecked.update("not_a_dict") == False
        assert self.configFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.configFileDiffChecked.from_dict("not_a_dict") == False
        assert self.configFileDiffChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileDiffChecked.checksum == checksum

        with mock.patch.object(FileDiffChecked, "to_dict", return_value=False):
            assert self.configFileDiffChecked.to_dict() == {}
        with mock.patch.object(FileDiffChecked, "from_dict", return_value=False):
            assert self.configFileDiffChecked.from_dict(data) == False
        with mock.patch.object(FileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.configFileDiffChecked.check_attributes_conformity() == False

        self.configFileDiffChecked.lock()
        assert self.configFileDiffChecked.update({"targetConfigIsValid": False}) == False
        assert self.configFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.configFileDiffChecked.checksum

        for primary, compared in [(File(id=1), ConfigFile(id=2)), (ConfigFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.configFileDiffChecked.compare_instances(primary, compared) == False

        assert self.configFileDiffChecked.checksum == checksum
        assert self.configFileDiffChecked.compare_instances(ConfigFile(id=1), ConfigFile(id=2)) == True
        self.configFileDiffChecked.lock()
        assert self.configFileDiffChecked.compare_instances(ConfigFile(id=1), ConfigFile(id=2)) == False
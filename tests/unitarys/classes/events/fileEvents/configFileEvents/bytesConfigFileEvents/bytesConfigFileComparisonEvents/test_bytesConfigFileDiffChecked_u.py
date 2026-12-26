"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileDiffChecked import *

class Test_bytesConfigFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileDiffChecked

            attribute:
                bytesConfigFileDiffChecked: class to test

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
        self.bytesConfigFileDiffChecked = BytesConfigFileDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFile",
            comparedClassId=11,
            comparedClassCode=0x101,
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
            eventType="bytesConfigFileComparisonEvent",
            event="bytes config file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileDiffChecked",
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
        assert isinstance(self.bytesConfigFileDiffChecked, BytesConfigFileDiffChecked)
        assert isinstance(self.bytesConfigFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, ClassEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, Event)
        assert isinstance(self.bytesConfigFileDiffChecked, MainClass)
        assert isinstance(self.bytesConfigFileDiffChecked, Exception)

        assert self.bytesConfigFileDiffChecked.id == 1
        assert self.bytesConfigFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.bytesConfigFileDiffChecked.isEqual == False
        assert self.bytesConfigFileDiffChecked.comparedId == 99
        assert self.bytesConfigFileDiffChecked.targetFilePath == "data/report.bin"
        assert self.bytesConfigFileDiffChecked.targetFileName == "report.bin"
        assert self.bytesConfigFileDiffChecked.targetFileSize == 100
        assert self.bytesConfigFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileDiffChecked.targetId == 42
        assert self.bytesConfigFileDiffChecked.eventType == "bytesConfigFileComparisonEvent"
        assert self.bytesConfigFileDiffChecked.classType == "BytesConfigFileDiffChecked"
        assert self.bytesConfigFileDiffChecked.className == "BytesConfigFileDiffChecked"
        assert self.bytesConfigFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesConfigFileComparisonEvent"
        assert defaultEvt.event == "bytes config file diff checked"
        assert defaultEvt.classType == "BytesConfigFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileDiffChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileDiffChecked.to_dict()
        createdEvent = BytesConfigFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesConfigFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesConfigFileDiffChecked.to_json()
        createdEvent = BytesConfigFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesConfigFileDiffChecked)
        assert createdEvent.differences == self.bytesConfigFileDiffChecked.differences
        assert createdEvent.isEqual == self.bytesConfigFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesConfigFileDiffChecked.to_bytes()
        createdEvent = BytesConfigFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesConfigFileDiffChecked)
        assert createdEvent.differences == self.bytesConfigFileDiffChecked.differences
        assert createdEvent.isEqual == self.bytesConfigFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.bytesConfigFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.bytesConfigFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.bytesConfigFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.bytesConfigFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileDiffChecked.differences = {}
        self.bytesConfigFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.bytesConfigFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.bytesConfigFileDiffChecked.isEqual = True
        assert self.bytesConfigFileDiffChecked.isEqual == True

        self.bytesConfigFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesConfigFileDiffChecked.isEqual = False
        self.bytesConfigFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesConfigFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.bytesConfigFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.bytesConfigFileDiffChecked, "_differences", new="bad"):
            assert self.bytesConfigFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.bytesConfigFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.bytesConfigFileDiffChecked, "_isEqual", new="bad"):
            assert self.bytesConfigFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.bytesConfigFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = BytesConfigFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = BytesConfigFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.bytesConfigFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.bytesConfigFileDiffChecked.targetId == 10
        assert self.bytesConfigFileDiffChecked.comparedId == 20
        assert self.bytesConfigFileDiffChecked.isEqual == False
        assert self.bytesConfigFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.bytesConfigFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.bytesConfigFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.bytesConfigFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.bytesConfigFileDiffChecked._readOnly = True
        assert self.bytesConfigFileDiffChecked.compare_instances(inst1, inst2) == False
        self.bytesConfigFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesConfigFileDiffChecked.update(updateData) == True
        assert self.bytesConfigFileDiffChecked.id == 99
        assert self.bytesConfigFileDiffChecked.differences == {}
        assert self.bytesConfigFileDiffChecked.isEqual == True
        assert self.bytesConfigFileDiffChecked.comparedId == 88

        assert self.bytesConfigFileDiffChecked.update(False) == False
        assert self.bytesConfigFileDiffChecked.update({"unknownOnly": 123}) == False

        self.bytesConfigFileDiffChecked._readOnly = True
        assert self.bytesConfigFileDiffChecked.update(updateData) == False
        self.bytesConfigFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesConfigFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.bytesConfigFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesConfigFileDiffChecked, 'check_conformity', return_value=False):
            assert self.bytesConfigFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesConfigFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.bytesConfigFileDiffChecked.from_dict(data) == True
        assert self.bytesConfigFileDiffChecked.differences == {}
        assert self.bytesConfigFileDiffChecked.isEqual == True

        assert self.bytesConfigFileDiffChecked.from_dict(False) == False
        assert self.bytesConfigFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.bytesConfigFileDiffChecked._readOnly = True
        assert self.bytesConfigFileDiffChecked.from_dict(data) == False
        self.bytesConfigFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesConfigFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.bytesConfigFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.bytesConfigFileDiffChecked) == "class not conform"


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

        for setTarget in (self.bytesConfigFileDiffChecked.set_target_from_file, self.bytesConfigFileDiffChecked.set_target_from_instance):
            self.bytesConfigFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDiffChecked.targetId == 55
            assert self.bytesConfigFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDiffChecked.targetClassName == "CustomFile"
            assert self.bytesConfigFileDiffChecked.targetClassId == 12
            assert self.bytesConfigFileDiffChecked.targetClassCode == 0x120
            assert self.bytesConfigFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.bytesConfigFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesConfigFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesConfigFileDiffChecked.targetId == 55
            assert self.bytesConfigFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileDiffChecked.lock()
        assert self.bytesConfigFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.bytesConfigFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesConfigFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesConfigFileDiffChecked.update({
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
        assert self.bytesConfigFileDiffChecked.targetFilePath == "data/updated.bin"
        assert self.bytesConfigFileDiffChecked.targetFileName == "updated.bin"
        assert self.bytesConfigFileDiffChecked.targetFileSize == 88
        assert self.bytesConfigFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesConfigFileDiffChecked.targetId == 43
        assert self.bytesConfigFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesConfigFileDiffChecked.checksum

        assert self.bytesConfigFileDiffChecked.compare_instances(BytesConfigFile(id=9), MainClass(id=9)) == False
        assert self.bytesConfigFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesConfigFileDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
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
            eventType="fileComparisonEvent_identity",
            event="bytes config file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of bytes config file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes config file diff checked event_identity",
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
                BytesConfigFileDiffChecked.__init_from_dict__(instance.to_dict()),
                BytesConfigFileDiffChecked.__init_from_json__(instance.to_json()),
                BytesConfigFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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
        instance = BytesConfigFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesConfigFileDiffChecked, FileEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, FileDiffChecked)
        assert isinstance(self.bytesConfigFileDiffChecked, BytesFileEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, BytesFileComparisonEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, BytesFileDiffChecked)
        assert isinstance(self.bytesConfigFileDiffChecked, ConfigFileEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, ConfigFileComparisonEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, ConfigFileDiffChecked)
        assert isinstance(self.bytesConfigFileDiffChecked, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileDiffChecked, BytesConfigFileComparisonEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileDiffChecked.set_target_from_file, self.bytesConfigFileDiffChecked.set_target_from_instance):
            self.bytesConfigFileDiffChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDiffChecked.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileDiffChecked.targetBytesFormat == "png"
            assert self.bytesConfigFileDiffChecked.targetBytesIsBinary == True

            checksum = self.bytesConfigFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileDiffChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileDiffChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileDiffChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileDiffChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileDiffChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileDiffChecked, attrName)
            assert getattr(self.bytesConfigFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileDiffChecked.to_dict() == {}
            assert str(self.bytesConfigFileDiffChecked) == "class not conform"

            setattr(self.bytesConfigFileDiffChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileDiffChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileDiffChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileDiffChecked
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

        for setTarget in (self.bytesConfigFileDiffChecked.set_target_from_file, self.bytesConfigFileDiffChecked.set_target_from_instance):
            self.bytesConfigFileDiffChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileDiffChecked.targetConfigIsValid == True
            assert self.bytesConfigFileDiffChecked.targetConfigFormat == "bytes"
            assert self.bytesConfigFileDiffChecked.targetConfigIsComplete == True

            checksum = self.bytesConfigFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileDiffChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileDiffChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileDiffChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileDiffChecked, attrName, newValue)
            assert getattr(self.bytesConfigFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileDiffChecked, attrName, badValue)

            assert getattr(self.bytesConfigFileDiffChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileDiffChecked, attrName)
            assert getattr(self.bytesConfigFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == False
            assert self.bytesConfigFileDiffChecked.to_dict() == {}
            assert str(self.bytesConfigFileDiffChecked) == "class not conform"

            setattr(self.bytesConfigFileDiffChecked, f"_{attrName}", goodValue)
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileDiffChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileDiffChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileDiffChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileDiffChecked.to_dict()
        checksum = self.bytesConfigFileDiffChecked.checksum

        assert self.bytesConfigFileDiffChecked.update("not_a_dict") == False
        assert self.bytesConfigFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileDiffChecked.from_dict("not_a_dict") == False
        assert self.bytesConfigFileDiffChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileDiffChecked.checksum == checksum

        with mock.patch.object(BytesFileDiffChecked, "to_dict", return_value=False):
            assert self.bytesConfigFileDiffChecked.to_dict() == {}
        with mock.patch.object(BytesFileDiffChecked, "from_dict", return_value=False):
            assert self.bytesConfigFileDiffChecked.from_dict(data) == False
        with mock.patch.object(BytesFileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileDiffChecked.check_attributes_conformity() == False

        self.bytesConfigFileDiffChecked.lock()
        assert self.bytesConfigFileDiffChecked.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.bytesConfigFileDiffChecked.checksum

        for primary, compared in [(File(id=1), BytesConfigFile(id=2)), (BytesConfigFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.bytesConfigFileDiffChecked.compare_instances(primary, compared) == False

        assert self.bytesConfigFileDiffChecked.checksum == checksum
        assert self.bytesConfigFileDiffChecked.compare_instances(BytesConfigFile(id=1), BytesConfigFile(id=2)) == True
        self.bytesConfigFileDiffChecked.lock()
        assert self.bytesConfigFileDiffChecked.compare_instances(BytesConfigFile(id=1), BytesConfigFile(id=2)) == False
"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileDiffChecked import *

class Test_bytesFileDiffChecked_u(unittest.TestCase):
    """
        testing class of the BytesFileDiffChecked

            attribute:
                bytesFileDiffChecked: class to test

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
        self.bytesFileDiffChecked = BytesFileDiffChecked(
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
            eventType="bytesFileComparisonEvent",
            event="bytes file diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileDiffChecked",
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
        assert isinstance(self.bytesFileDiffChecked, BytesFileDiffChecked)
        assert isinstance(self.bytesFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.bytesFileDiffChecked, ClassComparisonEvent)
        assert isinstance(self.bytesFileDiffChecked, BytesFileEvent)
        assert isinstance(self.bytesFileDiffChecked, ClassEvent)
        assert isinstance(self.bytesFileDiffChecked, Event)
        assert isinstance(self.bytesFileDiffChecked, MainClass)
        assert isinstance(self.bytesFileDiffChecked, Exception)

        assert self.bytesFileDiffChecked.id == 1
        assert self.bytesFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.bytesFileDiffChecked.isEqual == False
        assert self.bytesFileDiffChecked.comparedId == 99
        assert self.bytesFileDiffChecked.targetFilePath == "data/report.bin"
        assert self.bytesFileDiffChecked.targetFileName == "report.bin"
        assert self.bytesFileDiffChecked.targetFileSize == 100
        assert self.bytesFileDiffChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileDiffChecked.targetId == 42
        assert self.bytesFileDiffChecked.eventType == "bytesFileComparisonEvent"
        assert self.bytesFileDiffChecked.classType == "BytesFileDiffChecked"
        assert self.bytesFileDiffChecked.className == "BytesFileDiffChecked"
        assert self.bytesFileDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "bytesFileComparisonEvent"
        assert defaultEvt.event == "bytes file diff checked"
        assert defaultEvt.classType == "BytesFileDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileDiffChecked):
            raise defaultEvt
        with self.assertRaises(FileComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            BytesFileDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            BytesFileDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileDiffChecked.to_dict()
        createdEvent = BytesFileDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, BytesFileDiffChecked)
        assert isinstance(createdEvent, FileComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, BytesFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.bytesFileDiffChecked.to_json()
        createdEvent = BytesFileDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, BytesFileDiffChecked)
        assert createdEvent.differences == self.bytesFileDiffChecked.differences
        assert createdEvent.isEqual == self.bytesFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            BytesFileDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.bytesFileDiffChecked.to_bytes()
        createdEvent = BytesFileDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, BytesFileDiffChecked)
        assert createdEvent.differences == self.bytesFileDiffChecked.differences
        assert createdEvent.isEqual == self.bytesFileDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            BytesFileDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            BytesFileDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.bytesFileDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.bytesFileDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.bytesFileDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.bytesFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileDiffChecked.differences = {}
        self.bytesFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.bytesFileDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.bytesFileDiffChecked.isEqual = True
        assert self.bytesFileDiffChecked.isEqual == True

        self.bytesFileDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.bytesFileDiffChecked.isEqual = False
        self.bytesFileDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.bytesFileDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.bytesFileDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.bytesFileDiffChecked, "_differences", new="bad"):
            assert self.bytesFileDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.bytesFileDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.bytesFileDiffChecked, "_isEqual", new="bad"):
            assert self.bytesFileDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.bytesFileDiffChecked.check_attributes_conformity() == True

        with patch.object(FileComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.bytesFileDiffChecked.check_attributes_conformity() == False

        with patch.object(self.bytesFileDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.bytesFileDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = BytesFile(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = BytesFile(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.bytesFileDiffChecked.compare_instances(inst1, inst2) == True
        assert self.bytesFileDiffChecked.targetId == 10
        assert self.bytesFileDiffChecked.comparedId == 20
        assert self.bytesFileDiffChecked.isEqual == False
        assert self.bytesFileDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.bytesFileDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.bytesFileDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.bytesFileDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.bytesFileDiffChecked._readOnly = True
        assert self.bytesFileDiffChecked.compare_instances(inst1, inst2) == False
        self.bytesFileDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.bytesFileDiffChecked.update(updateData) == True
        assert self.bytesFileDiffChecked.id == 99
        assert self.bytesFileDiffChecked.differences == {}
        assert self.bytesFileDiffChecked.isEqual == True
        assert self.bytesFileDiffChecked.comparedId == 88

        assert self.bytesFileDiffChecked.update(False) == False
        assert self.bytesFileDiffChecked.update({"unknownOnly": 123}) == False

        self.bytesFileDiffChecked._readOnly = True
        assert self.bytesFileDiffChecked.update(updateData) == False
        self.bytesFileDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.bytesFileDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.bytesFileDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.bytesFileDiffChecked, 'check_conformity', return_value=False):
            assert self.bytesFileDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.bytesFileDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.bytesFileDiffChecked.from_dict(data) == True
        assert self.bytesFileDiffChecked.differences == {}
        assert self.bytesFileDiffChecked.isEqual == True

        assert self.bytesFileDiffChecked.from_dict(False) == False
        assert self.bytesFileDiffChecked.from_dict({"bad": "dict"}) == False

        self.bytesFileDiffChecked._readOnly = True
        assert self.bytesFileDiffChecked.from_dict(data) == False
        self.bytesFileDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.bytesFileDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.bytesFileDiffChecked, 'check_conformity', return_value=False):
            assert str(self.bytesFileDiffChecked) == "class not conform"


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

        for setTarget in (self.bytesFileDiffChecked.set_target_from_file, self.bytesFileDiffChecked.set_target_from_instance):
            self.bytesFileDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDiffChecked.targetId == 55
            assert self.bytesFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDiffChecked.targetClassName == "CustomFile"
            assert self.bytesFileDiffChecked.targetClassId == 12
            assert self.bytesFileDiffChecked.targetClassCode == 0x120
            assert self.bytesFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesFileDiffChecked.targetFileName == sourceFile.fileName
            assert self.bytesFileDiffChecked.targetFileSize == sourceFile.fileSize
            assert self.bytesFileDiffChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.bytesFileDiffChecked.targetId == 55
            assert self.bytesFileDiffChecked.targetFileSize == sourceFile.fileSize

        self.bytesFileDiffChecked.lock()
        assert self.bytesFileDiffChecked.set_target_from_file(sourceFile) == False
        assert self.bytesFileDiffChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.bytesFileDiffChecked.to_dict()
        assert data["targetFilePath"] == "data/report.bin"
        assert data["targetFileName"] == "report.bin"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = BytesFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.bin"
        assert rebuilt.targetFileName == "report.bin"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.bytesFileDiffChecked.update({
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
        assert self.bytesFileDiffChecked.targetFilePath == "data/updated.bin"
        assert self.bytesFileDiffChecked.targetFileName == "updated.bin"
        assert self.bytesFileDiffChecked.targetFileSize == 88
        assert self.bytesFileDiffChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.bytesFileDiffChecked.targetId == 43
        assert self.bytesFileDiffChecked.readOnly == True


    def test_not_file_instance_is_refused(self):
        checksum = self.bytesFileDiffChecked.checksum

        assert self.bytesFileDiffChecked.compare_instances(BytesFile(id=9), MainClass(id=9)) == False
        assert self.bytesFileDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return BytesFileDiffChecked(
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
            event="bytes file diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDiffChecked_identity",
            description="instance of bytes file diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a bytes file diff checked event_identity",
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
                BytesFileDiffChecked.__init_from_dict__(instance.to_dict()),
                BytesFileDiffChecked.__init_from_json__(instance.to_json()),
                BytesFileDiffChecked.__init_from_bytes__(instance.to_bytes())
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
        instance = BytesFileDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesFileDiffChecked, FileEvent)
        assert isinstance(self.bytesFileDiffChecked, FileComparisonEvent)
        assert isinstance(self.bytesFileDiffChecked, FileDiffChecked)
        assert isinstance(self.bytesFileDiffChecked, BytesFileEvent)
        assert isinstance(self.bytesFileDiffChecked, BytesFileComparisonEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileDiffChecked.set_target_from_file, self.bytesFileDiffChecked.set_target_from_instance):
            self.bytesFileDiffChecked.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileDiffChecked.targetClassUuid == sourceFile.uuid
            assert self.bytesFileDiffChecked.targetFilePath == sourceFile.filePath
            assert self.bytesFileDiffChecked.targetBytesIsAnalyzed == True
            assert self.bytesFileDiffChecked.targetBytesFormat == "png"
            assert self.bytesFileDiffChecked.targetBytesIsBinary == True

            checksum = self.bytesFileDiffChecked.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileDiffChecked.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileDiffChecked()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileDiffChecked(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileDiffChecked(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileDiffChecked(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileDiffChecked, attrName, newValue)
            assert getattr(self.bytesFileDiffChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileDiffChecked, attrName, badValue)

            assert getattr(self.bytesFileDiffChecked, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileDiffChecked, attrName)
            assert getattr(self.bytesFileDiffChecked, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileDiffChecked, f"_{attrName}", badValue)
            assert getattr(self.bytesFileDiffChecked, f"check_{attrName}_conformity")() == False
            assert self.bytesFileDiffChecked.check_attributes_conformity() == False
            assert self.bytesFileDiffChecked.to_dict() == {}
            assert str(self.bytesFileDiffChecked) == "class not conform"

            setattr(self.bytesFileDiffChecked, f"_{attrName}", goodValue)
            assert self.bytesFileDiffChecked.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileDiffChecked.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileDiffChecked.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileDiffChecked
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileDiffChecked.to_dict()
        checksum = self.bytesFileDiffChecked.checksum

        assert self.bytesFileDiffChecked.update("not_a_dict") == False
        assert self.bytesFileDiffChecked.update({"unknownKey": 1}) == False
        assert self.bytesFileDiffChecked.from_dict("not_a_dict") == False
        assert self.bytesFileDiffChecked.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDiffChecked.checksum == checksum

        with mock.patch.object(FileDiffChecked, "to_dict", return_value=False):
            assert self.bytesFileDiffChecked.to_dict() == {}
        with mock.patch.object(FileDiffChecked, "from_dict", return_value=False):
            assert self.bytesFileDiffChecked.from_dict(data) == False
        with mock.patch.object(FileDiffChecked, "check_attributes_conformity", return_value=False):
            assert self.bytesFileDiffChecked.check_attributes_conformity() == False

        self.bytesFileDiffChecked.lock()
        assert self.bytesFileDiffChecked.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileDiffChecked.from_dict(data) == False


    def test_basic_file_comparison_is_refused(self):
        checksum = self.bytesFileDiffChecked.checksum

        for primary, compared in [(File(id=1), BytesFile(id=2)), (BytesFile(id=1), File(id=2)), (File(id=1), File(id=2))]:
            assert self.bytesFileDiffChecked.compare_instances(primary, compared) == False

        assert self.bytesFileDiffChecked.checksum == checksum
        assert self.bytesFileDiffChecked.compare_instances(BytesFile(id=1), BytesFile(id=2)) == True
        self.bytesFileDiffChecked.lock()
        assert self.bytesFileDiffChecked.compare_instances(BytesFile(id=1), BytesFile(id=2)) == False

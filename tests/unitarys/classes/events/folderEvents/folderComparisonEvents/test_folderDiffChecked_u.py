"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderComparisonEvents.folderDiffChecked import *

class Test_folderDiffChecked_u(unittest.TestCase):
    """
        testing class of the FolderDiffChecked

            attribute:
                folderDiffChecked: class to test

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

                target folder:
                    set_target_from_folder
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.folderDiffChecked = FolderDiffChecked(
            id=1,
            differences={"priority": {"old": 1, "new": 3}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="test-compared-uuid-5678",
            comparedClassName="TestComparedFolder",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderComparisonEvent",
            event="folder diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderDiffChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderDiffCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderDiffChecked, FolderDiffChecked)
        assert isinstance(self.folderDiffChecked, FolderComparisonEvent)
        assert isinstance(self.folderDiffChecked, ClassComparisonEvent)
        assert isinstance(self.folderDiffChecked, FolderEvent)
        assert isinstance(self.folderDiffChecked, ClassEvent)
        assert isinstance(self.folderDiffChecked, Event)
        assert isinstance(self.folderDiffChecked, MainClass)
        assert isinstance(self.folderDiffChecked, Exception)

        assert self.folderDiffChecked.id == 1
        assert self.folderDiffChecked.differences == {"priority": {"old": 1, "new": 3}}
        assert self.folderDiffChecked.isEqual == False
        assert self.folderDiffChecked.comparedId == 99
        assert self.folderDiffChecked.targetFolderPath == "data/reports"
        assert self.folderDiffChecked.targetFolderName == "reports"
        assert self.folderDiffChecked.targetFolderSize == 100
        assert self.folderDiffChecked.targetFolderFileCount == 12
        assert self.folderDiffChecked.targetId == 42
        assert self.folderDiffChecked.eventType == "folderComparisonEvent"
        assert self.folderDiffChecked.classType == "FolderDiffChecked"
        assert self.folderDiffChecked.className == "FolderDiffChecked"
        assert self.folderDiffChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderDiffChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.differences == {}
        assert defaultEvt.isEqual == True
        assert defaultEvt.comparedId == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderComparisonEvent"
        assert defaultEvt.event == "folder diff checked"
        assert defaultEvt.classType == "FolderDiffChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderDiffChecked):
            raise defaultEvt
        with self.assertRaises(FolderComparisonEvent):
            raise defaultEvt
        with self.assertRaises(ClassComparisonEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderDiffChecked(differences="not_a_dict")
        with self.assertRaises(TypeError):
            FolderDiffChecked(isEqual="not_a_bool")
        with self.assertRaises(TypeError):
            FolderDiffChecked(comparedId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderDiffChecked.to_dict()
        createdEvent = FolderDiffChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderDiffChecked)
        assert isinstance(createdEvent, FolderComparisonEvent)
        assert isinstance(createdEvent, ClassComparisonEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.differences == validDict["differences"]
        assert createdEvent.isEqual == validDict["isEqual"]
        assert createdEvent.comparedId == validDict["comparedId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderDiffChecked.__init_from_dict__({"differences": {}})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderDiffChecked.to_json()
        createdEvent = FolderDiffChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderDiffChecked)
        assert createdEvent.differences == self.folderDiffChecked.differences
        assert createdEvent.isEqual == self.folderDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderDiffChecked.__init_from_json__(json.dumps({"differences": {}}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderDiffChecked.to_bytes()
        createdEvent = FolderDiffChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderDiffChecked)
        assert createdEvent.differences == self.folderDiffChecked.differences
        assert createdEvent.isEqual == self.folderDiffChecked.isEqual
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderDiffChecked.__init_from_bytes__(json.dumps({"differences": {}}).encode(BYTES_ENCODING))


    ###properties###
    def test_differences(self):
        assert self.folderDiffChecked.differences == {"priority": {"old": 1, "new": 3}}

    def test_differences_setter(self):
        self.folderDiffChecked.differences = {"id": {"old": 1, "new": 2}}
        assert self.folderDiffChecked.differences == {"id": {"old": 1, "new": 2}}

        self.folderDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderDiffChecked.differences = {}
        self.folderDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.folderDiffChecked.differences = "invalid"

    def test_isEqual(self):
        assert self.folderDiffChecked.isEqual == False

    def test_isEqual_setter(self):
        self.folderDiffChecked.isEqual = True
        assert self.folderDiffChecked.isEqual == True

        self.folderDiffChecked._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderDiffChecked.isEqual = False
        self.folderDiffChecked._readOnly = False

        with self.assertRaises(TypeError):
            self.folderDiffChecked.isEqual = "invalid"


    ###methods###
    """check methods"""
    def test_check_differences_conformity(self):
        assert self.folderDiffChecked.check_differences_conformity() == True
        with mock.patch.object(self.folderDiffChecked, "_differences", new="bad"):
            assert self.folderDiffChecked.check_differences_conformity() == False

    def test_check_isEqual_conformity(self):
        assert self.folderDiffChecked.check_isEqual_conformity() == True
        with mock.patch.object(self.folderDiffChecked, "_isEqual", new="bad"):
            assert self.folderDiffChecked.check_isEqual_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderDiffChecked.check_attributes_conformity() == True

        with patch.object(FolderComparisonEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderDiffChecked.check_attributes_conformity() == False

        with patch.object(self.folderDiffChecked, 'check_differences_conformity', return_value=False):
            assert self.folderDiffChecked.check_attributes_conformity() == False

    """compare methods"""
    def test_compare_instances(self):
        inst1 = Folder(id=10, readOnly=False, className="Sensor", priority=1)
        inst2 = Folder(id=20, readOnly=False, className="Sensor", priority=3)

        assert self.folderDiffChecked.compare_instances(inst1, inst2) == True
        assert self.folderDiffChecked.targetId == 10
        assert self.folderDiffChecked.comparedId == 20
        assert self.folderDiffChecked.isEqual == False
        assert self.folderDiffChecked.differences["id"] == {"old": 10, "new": 20}
        assert self.folderDiffChecked.differences["priority"] == {"old": 1, "new": 3}

        assert self.folderDiffChecked.compare_instances("not_a_mainclass", inst2) == False
        assert self.folderDiffChecked.compare_instances(inst1, "not_a_mainclass") == False

        self.folderDiffChecked._readOnly = True
        assert self.folderDiffChecked.compare_instances(inst1, inst2) == False
        self.folderDiffChecked._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "differences": {},
            "isEqual": True,
            "comparedId": 88,
            "unknownKey": "ignored"
        }

        assert self.folderDiffChecked.update(updateData) == True
        assert self.folderDiffChecked.id == 99
        assert self.folderDiffChecked.differences == {}
        assert self.folderDiffChecked.isEqual == True
        assert self.folderDiffChecked.comparedId == 88

        assert self.folderDiffChecked.update(False) == False
        assert self.folderDiffChecked.update({"unknownOnly": 123}) == False

        self.folderDiffChecked._readOnly = True
        assert self.folderDiffChecked.update(updateData) == False
        self.folderDiffChecked._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderDiffChecked.to_dict()
        assert data["id"] == 1
        assert data["differences"] == {"priority": {"old": 1, "new": 3}}
        assert data["isEqual"] == False
        assert "checksum" in data

        dataNoChecksum = self.folderDiffChecked.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderDiffChecked, 'check_conformity', return_value=False):
            assert self.folderDiffChecked.to_dict() == {}

    def test_from_dict(self):
        data = self.folderDiffChecked.to_dict()
        data["differences"] = {}
        data["isEqual"] = True
        assert self.folderDiffChecked.from_dict(data) == True
        assert self.folderDiffChecked.differences == {}
        assert self.folderDiffChecked.isEqual == True

        assert self.folderDiffChecked.from_dict(False) == False
        assert self.folderDiffChecked.from_dict({"bad": "dict"}) == False

        self.folderDiffChecked._readOnly = True
        assert self.folderDiffChecked.from_dict(data) == False
        self.folderDiffChecked._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderDiffChecked)
        assert "id: 1" in strOutput
        assert "differences: {'priority': {'old': 1, 'new': 3}}" in strOutput
        assert "isEqual: False" in strOutput

        with patch.object(self.folderDiffChecked, 'check_conformity', return_value=False):
            assert str(self.folderDiffChecked) == "class not conform"


    """target folder tests"""
    def test_set_target_from_folder(self):
        sourceFolder = Folder(
            id=55,
            className="CustomFolder",
            classId=12,
            classCode=0x120,
            folderPath=str(Path(__file__).parent),
            includeContent=True
        )
        assert sourceFolder.folderExists == True

        for setTarget in (self.folderDiffChecked.set_target_from_folder, self.folderDiffChecked.set_target_from_instance):
            self.folderDiffChecked.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderDiffChecked.targetId == 55
            assert self.folderDiffChecked.targetClassUuid == sourceFolder.uuid
            assert self.folderDiffChecked.targetClassName == "CustomFolder"
            assert self.folderDiffChecked.targetClassId == 12
            assert self.folderDiffChecked.targetClassCode == 0x120
            assert self.folderDiffChecked.targetFolderPath == sourceFolder.folderPath
            assert self.folderDiffChecked.targetFolderName == sourceFolder.folderName
            assert self.folderDiffChecked.targetFolderSize == sourceFolder.folderSize
            assert self.folderDiffChecked.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderDiffChecked.targetId == 55
            assert self.folderDiffChecked.targetFolderSize == sourceFolder.folderSize

        self.folderDiffChecked.lock()
        assert self.folderDiffChecked.set_target_from_folder(sourceFolder) == False
        assert self.folderDiffChecked.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderDiffChecked.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderDiffChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderDiffChecked.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderDiffChecked.targetFolderPath == "data/updated"
        assert self.folderDiffChecked.targetFolderName == "updated"
        assert self.folderDiffChecked.targetFolderSize == 88
        assert self.folderDiffChecked.targetFolderFileCount == 8
        assert self.folderDiffChecked.targetId == 43
        assert self.folderDiffChecked.readOnly == True


    def test_not_folder_instance_is_refused(self):
        checksum = self.folderDiffChecked.checksum

        assert self.folderDiffChecked.compare_instances(Folder(id=9), MainClass(id=9)) == False
        assert self.folderDiffChecked.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderDiffChecked(
            differences={'description': {'old': 'a', 'new': 'b'}},
            isEqual=False,
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderComparisonEvent_identity",
            event="folder diff checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderDiffChecked_identity",
            description="instance of folder diff checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderDiffChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder diff checked event_identity",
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
                FolderDiffChecked.__init_from_dict__(instance.to_dict()),
                FolderDiffChecked.__init_from_json__(instance.to_json()),
                FolderDiffChecked.__init_from_bytes__(instance.to_bytes())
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
        instance = FolderDiffChecked(differences=data, readOnly=False)

        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance.differences = data
        data["audit"]["history"].append(2)
        assert instance.differences["audit"]["history"] == [1]

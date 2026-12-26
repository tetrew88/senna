"""extra import"""
import json
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderAccessEvents.folderChecksumVerified import *

class Test_folderChecksumVerified_u(unittest.TestCase):
    """
        testing class of the FolderChecksumVerified

            attribute:
                folderChecksumVerified: class to test

            test list:
                class conformity
                creation

                properties:
                    isValid

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_isValid_conformity
                        check_attributes_conformity

                    verify methods:
                        verify_instance_checksum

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
        self.folderChecksumVerified = FolderChecksumVerified(
            id=1,
            isValid=False,
            accessorName="integrity_checker",
            accessType="verify",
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
            eventType="folderAccessEvent",
            event="folder checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderChecksumVerified",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderChecksumVerified",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderChecksumVerifiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderChecksumVerified, FolderChecksumVerified)
        assert isinstance(self.folderChecksumVerified, FolderAccessEvent)
        assert isinstance(self.folderChecksumVerified, ClassAccessEvent)
        assert isinstance(self.folderChecksumVerified, FolderEvent)
        assert isinstance(self.folderChecksumVerified, ClassEvent)
        assert isinstance(self.folderChecksumVerified, Event)
        assert isinstance(self.folderChecksumVerified, MainClass)
        assert isinstance(self.folderChecksumVerified, Exception)

        assert self.folderChecksumVerified.id == 1
        assert self.folderChecksumVerified.isValid == False
        assert self.folderChecksumVerified.accessorName == "integrity_checker"
        assert self.folderChecksumVerified.accessType == "verify"
        assert self.folderChecksumVerified.targetFolderPath == "data/reports"
        assert self.folderChecksumVerified.targetFolderName == "reports"
        assert self.folderChecksumVerified.targetFolderSize == 100
        assert self.folderChecksumVerified.targetFolderFileCount == 12
        assert self.folderChecksumVerified.targetId == 42
        assert self.folderChecksumVerified.eventType == "folderAccessEvent"
        assert self.folderChecksumVerified.classType == "FolderChecksumVerified"
        assert self.folderChecksumVerified.className == "FolderChecksumVerified"
        assert self.folderChecksumVerified.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderChecksumVerified(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.isValid == True
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "verify"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "folderAccessEvent"
        assert defaultEvt.event == "folder checksum verified"
        assert defaultEvt.classType == "FolderChecksumVerified"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderChecksumVerified):
            raise defaultEvt
        with self.assertRaises(FolderAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderChecksumVerified(isValid="not_a_bool")
        with self.assertRaises(TypeError):
            FolderChecksumVerified(accessorName=123)
        with self.assertRaises(TypeError):
            FolderChecksumVerified(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderChecksumVerified.to_dict()
        createdEvent = FolderChecksumVerified.__init_from_dict__(validDict)

        assert isinstance(createdEvent, FolderChecksumVerified)
        assert isinstance(createdEvent, FolderAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, FolderEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.isValid == validDict["isValid"]
        assert createdEvent.accessorName == "integrity_checker"
        assert createdEvent.accessType == "verify"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderChecksumVerified.__init_from_dict__({"isValid": True})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.folderChecksumVerified.to_json()
        createdEvent = FolderChecksumVerified.__init_from_json__(validJson)

        assert isinstance(createdEvent, FolderChecksumVerified)
        assert createdEvent.isValid == self.folderChecksumVerified.isValid
        assert createdEvent.accessorName == self.folderChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FolderChecksumVerified.__init_from_json__(json.dumps({"isValid": True}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.folderChecksumVerified.to_bytes()
        createdEvent = FolderChecksumVerified.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, FolderChecksumVerified)
        assert createdEvent.isValid == self.folderChecksumVerified.isValid
        assert createdEvent.accessorName == self.folderChecksumVerified.accessorName
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            FolderChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FolderChecksumVerified.__init_from_bytes__(json.dumps({"isValid": True}).encode(BYTES_ENCODING))

    ###properties###
    def test_isValid(self):
        assert self.folderChecksumVerified.isValid == False

    def test_isValid_setter(self):
        self.folderChecksumVerified.isValid = True
        assert self.folderChecksumVerified.isValid == True

        self.folderChecksumVerified._readOnly = True
        with self.assertRaises(PermissionError):
            self.folderChecksumVerified.isValid = False
        self.folderChecksumVerified._readOnly = False

        with self.assertRaises(TypeError):
            self.folderChecksumVerified.isValid = "invalid"

    ###methods###
    """check methods"""
    def test_check_isValid_conformity(self):
        assert self.folderChecksumVerified.check_isValid_conformity() == True
        with mock.patch.object(self.folderChecksumVerified, "_isValid", new="bad"):
            assert self.folderChecksumVerified.check_isValid_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.folderChecksumVerified.check_attributes_conformity() == True

        with patch.object(FolderAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.folderChecksumVerified.check_attributes_conformity() == False

        with patch.object(self.folderChecksumVerified, 'check_isValid_conformity', return_value=False):
            assert self.folderChecksumVerified.check_attributes_conformity() == False

    """verify methods"""
    def test_verify_instance_checksum(self):
        targetObj = Folder(id=202, readOnly=False, className="VerifiedSensor", classId=15, classCode=0x150)
        validChecksum = targetObj.checksum

        assert self.folderChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == True
        assert self.folderChecksumVerified.targetId == 202
        assert self.folderChecksumVerified.isValid == True

        assert self.folderChecksumVerified.verify_instance_checksum(targetObj, "0" * 64) == True
        assert self.folderChecksumVerified.isValid == False

        assert self.folderChecksumVerified.verify_instance_checksum("not_a_mainclass", validChecksum) == False
        assert self.folderChecksumVerified.verify_instance_checksum(targetObj, 123) == False

        self.folderChecksumVerified._readOnly = True
        assert self.folderChecksumVerified.verify_instance_checksum(targetObj, validChecksum) == False
        self.folderChecksumVerified._readOnly = False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "isValid": True,
            "accessorName": "security_guard",
            "unknownKey": "ignored"
        }

        assert self.folderChecksumVerified.update(updateData) == True
        assert self.folderChecksumVerified.id == 99
        assert self.folderChecksumVerified.isValid == True
        assert self.folderChecksumVerified.accessorName == "security_guard"

        assert self.folderChecksumVerified.update(False) == False
        assert self.folderChecksumVerified.update({"unknownOnly": 123}) == False

        self.folderChecksumVerified._readOnly = True
        assert self.folderChecksumVerified.update(updateData) == False
        self.folderChecksumVerified._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.folderChecksumVerified.to_dict()
        assert data["id"] == 1
        assert data["isValid"] == False
        assert data["accessorName"] == "integrity_checker"
        assert "checksum" in data

        dataNoChecksum = self.folderChecksumVerified.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.folderChecksumVerified, 'check_conformity', return_value=False):
            assert self.folderChecksumVerified.to_dict() == {}

    def test_from_dict(self):
        data = self.folderChecksumVerified.to_dict()
        data["isValid"] = True
        assert self.folderChecksumVerified.from_dict(data) == True
        assert self.folderChecksumVerified.isValid == True

        assert self.folderChecksumVerified.from_dict(False) == False
        assert self.folderChecksumVerified.from_dict({"bad": "dict"}) == False

        self.folderChecksumVerified._readOnly = True
        assert self.folderChecksumVerified.from_dict(data) == False
        self.folderChecksumVerified._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.folderChecksumVerified)
        assert "id: 1" in strOutput
        assert "isValid: False" in strOutput
        assert "accessorName: integrity_checker" in strOutput

        with patch.object(self.folderChecksumVerified, 'check_conformity', return_value=False):
            assert str(self.folderChecksumVerified) == "class not conform"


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

        for setTarget in (self.folderChecksumVerified.set_target_from_folder, self.folderChecksumVerified.set_target_from_instance):
            self.folderChecksumVerified.update({"targetId": 0, "targetClassUuid": "", "targetFolderSize": 0, "targetFolderName": ""})

            assert setTarget(sourceFolder) == True
            assert self.folderChecksumVerified.targetId == 55
            assert self.folderChecksumVerified.targetClassUuid == sourceFolder.uuid
            assert self.folderChecksumVerified.targetClassName == "CustomFolder"
            assert self.folderChecksumVerified.targetClassId == 12
            assert self.folderChecksumVerified.targetClassCode == 0x120
            assert self.folderChecksumVerified.targetFolderPath == sourceFolder.folderPath
            assert self.folderChecksumVerified.targetFolderName == sourceFolder.folderName
            assert self.folderChecksumVerified.targetFolderSize == sourceFolder.folderSize
            assert self.folderChecksumVerified.targetFolderFileCount == sourceFolder.folderFileCount

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_folder") == False
            assert self.folderChecksumVerified.targetId == 55
            assert self.folderChecksumVerified.targetFolderSize == sourceFolder.folderSize

        self.folderChecksumVerified.lock()
        assert self.folderChecksumVerified.set_target_from_folder(sourceFolder) == False
        assert self.folderChecksumVerified.set_target_from_instance(sourceFolder) == False


    def test_target_folder_transfer(self):
        data = self.folderChecksumVerified.to_dict()
        assert data["targetFolderPath"] == "data/reports"
        assert data["targetFolderName"] == "reports"
        assert data["targetFolderSize"] == 100
        assert data["targetFolderFileCount"] == 12

        data["readOnly"] = True
        rebuilt = FolderChecksumVerified(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFolderPath == "data/reports"
        assert rebuilt.targetFolderName == "reports"
        assert rebuilt.targetFolderSize == 100
        assert rebuilt.targetFolderFileCount == 12
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_folder_update(self):
        assert self.folderChecksumVerified.update({
            "targetFolderPath": "data/updated",
            "targetFolderName": "updated",
            "targetFolderSize": 88,
            "targetFolderFileCount": 8,
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.folderChecksumVerified.targetFolderPath == "data/updated"
        assert self.folderChecksumVerified.targetFolderName == "updated"
        assert self.folderChecksumVerified.targetFolderSize == 88
        assert self.folderChecksumVerified.targetFolderFileCount == 8
        assert self.folderChecksumVerified.targetId == 43
        assert self.folderChecksumVerified.readOnly == True


    def test_not_folder_instance_is_refused(self):
        checksum = self.folderChecksumVerified.checksum

        assert self.folderChecksumVerified.verify_instance_checksum(MainClass(id=9), "expected") == False
        assert self.folderChecksumVerified.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderChecksumVerified(
            isValid=False,
            accessorName="_identity",
            accessType="verify_identity",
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
            eventType="folderAccessEvent_identity",
            event="folder checksum verified_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderChecksumVerified_identity",
            description="instance of folder checksum verified event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderChecksumVerified_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder checksum verified event_identity",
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
                FolderChecksumVerified.__init_from_dict__(instance.to_dict()),
                FolderChecksumVerified.__init_from_json__(instance.to_json()),
                FolderChecksumVerified.__init_from_bytes__(instance.to_bytes())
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

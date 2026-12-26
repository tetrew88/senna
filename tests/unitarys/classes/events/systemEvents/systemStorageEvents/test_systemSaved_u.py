"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemSaved import *

class Test_systemSaved_u(unittest.TestCase):
    """
        testing class of the SystemSaved

            attribute:
                systemSaved: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemSaved(self, readOnly: bool = False):
        return SystemSaved(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemSaved",
            event="system saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.systemSaved = self.build_systemSaved()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemSaved, SystemSaved)
        assert isinstance(self.systemSaved, SystemStorageEvent)
        assert isinstance(self.systemSaved, SystemEvent)
        assert isinstance(self.systemSaved, ClassStorageEvent)
        assert isinstance(self.systemSaved, ClassEvent)
        assert isinstance(self.systemSaved, Event)
        assert isinstance(self.systemSaved, MainClass)
        assert isinstance(self.systemSaved, Exception)

        assert self.systemSaved.id == 1
        assert self.systemSaved.storageName == "test storage"
        assert self.systemSaved.storageAction == "saved"
        assert self.systemSaved.targetSystemName == "office-computer"
        assert self.systemSaved.targetSystemMachine == "AMD64"
        assert self.systemSaved.targetSystemComponentCount == 4
        assert self.systemSaved.targetId == 42
        assert self.systemSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.systemSaved.targetClassName == "TestTarget"
        assert self.systemSaved.targetClassId == 10
        assert self.systemSaved.targetClassCode == 256
        assert self.systemSaved.eventType == "systemSaved"
        assert self.systemSaved.event == "system saved"
        assert self.systemSaved.classType == "SystemSaved"
        assert self.systemSaved.className == "SystemSaved"
        assert self.systemSaved.isConform == True

    def test_creation(self):
        defaultSystemSaved = SystemSaved()
        assert defaultSystemSaved.id == 0
        assert defaultSystemSaved.readOnly == True
        assert defaultSystemSaved.storageName == ""
        assert defaultSystemSaved.storageAction == "save"
        assert defaultSystemSaved.targetSystemName == ""
        assert defaultSystemSaved.targetSystemMachine == ""
        assert defaultSystemSaved.targetSystemComponentCount == 0
        assert defaultSystemSaved.targetId == 0
        assert defaultSystemSaved.targetClassUuid == ""
        assert defaultSystemSaved.targetClassName == ""
        assert defaultSystemSaved.targetClassId == 0
        assert defaultSystemSaved.targetClassCode == 0
        assert defaultSystemSaved.eventType == "systemStorageEvent"
        assert defaultSystemSaved.event == "system saved"
        assert defaultSystemSaved.eventCode == 0
        assert defaultSystemSaved.eventLevel == 0
        assert defaultSystemSaved.classType == "SystemSaved"
        assert defaultSystemSaved.className == "SystemSaved"
        assert defaultSystemSaved.isConform == True

        with self.assertRaises(SystemSaved):
            raise defaultSystemSaved
        with self.assertRaises(SystemStorageEvent):
            raise defaultSystemSaved
        with self.assertRaises(SystemEvent):
            raise defaultSystemSaved
        with self.assertRaises(ClassStorageEvent):
            raise defaultSystemSaved
        with self.assertRaises(ClassEvent):
            raise defaultSystemSaved
        with self.assertRaises(Event):
            raise defaultSystemSaved

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                SystemSaved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemSaved.to_dict()
        createdSystemSaved = SystemSaved.__init_from_dict__(validDict)
        assert isinstance(createdSystemSaved, SystemSaved)
        assert createdSystemSaved == self.systemSaved
        assert createdSystemSaved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemSaved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemSaved = SystemSaved.__init_from_json__(self.systemSaved.to_json())
        assert isinstance(createdSystemSaved, SystemSaved)
        assert createdSystemSaved == self.systemSaved

        with self.assertRaises(TypeError):
            SystemSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemSaved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemSaved = SystemSaved.__init_from_bytes__(self.systemSaved.to_bytes())
        assert isinstance(createdSystemSaved, SystemSaved)
        assert createdSystemSaved == self.systemSaved

        with self.assertRaises(TypeError):
            SystemSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemSaved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemSaved, attributeName, newValue)
            assert getattr(self.systemSaved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemSaved, attributeName, badValue)
            assert getattr(self.systemSaved, attributeName) == newValue

            self.systemSaved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemSaved, attributeName, newValue)
            self.systemSaved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemSaved.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemSaved, attributeName)
            setattr(self.systemSaved, f"_{attributeName}", badValue)
            assert getattr(self.systemSaved, f"check_{attributeName}_conformity")() == False
            assert self.systemSaved.check_attributes_conformity() == False
            assert self.systemSaved.isConform == False
            assert str(self.systemSaved) == NOT_CONFORM_TEXT

            setattr(self.systemSaved, f"_{attributeName}", value)
            assert getattr(self.systemSaved, f"check_{attributeName}_conformity")() == True
            assert self.systemSaved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemSaved.set_target_from_instance(source) == True
        assert self.systemSaved.targetId == 55
        assert self.systemSaved.targetClassUuid == source.uuid
        assert self.systemSaved.targetClassName == source.className
        assert self.systemSaved.targetClassId == 12
        assert self.systemSaved.targetClassCode == 0x120
        assert self.systemSaved.targetSystemName == source.systemName
        assert self.systemSaved.targetSystemMachine == source.systemMachine
        assert self.systemSaved.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSaved.set_target_from_instance(badSource) == False
        assert self.systemSaved.targetId == 55

        source._systemName = 123
        assert self.systemSaved.set_target_from_instance(source) == False

        self.systemSaved.lock()
        assert self.systemSaved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemSaved.set_target_from_system(source) == True
        assert self.systemSaved.targetId == 55
        assert self.systemSaved.targetClassUuid == source.uuid
        assert self.systemSaved.targetClassName == source.className
        assert self.systemSaved.targetClassId == 12
        assert self.systemSaved.targetClassCode == 0x120
        assert self.systemSaved.targetSystemName == source.systemName
        assert self.systemSaved.targetSystemMachine == source.systemMachine
        assert self.systemSaved.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemSaved.set_target_from_system(badSource) == False
        assert self.systemSaved.targetId == 55

        source._systemName = 123
        assert self.systemSaved.set_target_from_system(source) == False

        self.systemSaved.lock()
        assert self.systemSaved.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemSaved.update({
            "storageName": "new storage",
            "storageAction": "loaded",
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.systemSaved.storageName == "new storage"
        assert self.systemSaved.storageAction == "loaded"
        assert self.systemSaved.targetSystemName == "new-computer"
        assert self.systemSaved.targetSystemMachine == "arm64"
        assert self.systemSaved.targetSystemComponentCount == 5
        assert self.systemSaved.targetId == 43
        assert self.systemSaved.targetClassUuid == "new-target-uuid"
        assert self.systemSaved.targetClassName == "NewTarget"
        assert self.systemSaved.targetClassId == 11
        assert self.systemSaved.targetClassCode == 257
        assert self.systemSaved.description == "updated"

        assert self.systemSaved.update({"unknownKey": 1}) == False
        assert self.systemSaved.update("not_a_dict") == False
        assert self.systemSaved.update({"readOnly": True}) == True
        assert self.systemSaved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemSaved.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemSaved.checksum
        assert "checksum" not in self.systemSaved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemSaved(readOnly=False)
        assert target.from_dict(self.systemSaved.to_dict()) == True
        assert target == self.systemSaved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemSaved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemSaved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemSaved)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.systemSaved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemSaved.uuid == "restored-uuid"
        assert self.systemSaved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemSaved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemSaved.checksum
        assert self.systemSaved.restore_identity({}) == False
        assert self.systemSaved.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemSaved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemSaved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemSaved.clone()
            assert clone.uuid != self.systemSaved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemSaved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemSaved = self.build_systemSaved(readOnly=True)
        assert lockedSystemSaved.unlock() == True
        assert lockedSystemSaved.instanceVersion == 2
        assert lockedSystemSaved.unlock() == False
        assert lockedSystemSaved.instanceVersion == 2

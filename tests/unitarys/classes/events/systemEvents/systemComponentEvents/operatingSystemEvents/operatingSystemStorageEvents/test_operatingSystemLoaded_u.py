"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemLoaded import *

class Test_operatingSystemLoaded_u(unittest.TestCase):
    """
        testing class of the OperatingSystemLoaded

            attribute:
                operatingSystemLoaded: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemLoaded(self, readOnly: bool = False):
        return OperatingSystemLoaded(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemLoaded",
            event="operating system loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLoaded",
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
            self.operatingSystemLoaded = self.build_operatingSystemLoaded()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemLoaded, OperatingSystemLoaded)
        assert isinstance(self.operatingSystemLoaded, OperatingSystemStorageEvent)
        assert isinstance(self.operatingSystemLoaded, OperatingSystemEvent)
        assert isinstance(self.operatingSystemLoaded, SystemComponentLoaded)
        assert isinstance(self.operatingSystemLoaded, SystemComponentStorageEvent)
        assert isinstance(self.operatingSystemLoaded, SystemComponentEvent)
        assert isinstance(self.operatingSystemLoaded, ClassStorageEvent)
        assert isinstance(self.operatingSystemLoaded, ClassEvent)
        assert isinstance(self.operatingSystemLoaded, Event)
        assert isinstance(self.operatingSystemLoaded, MainClass)
        assert isinstance(self.operatingSystemLoaded, Exception)

        assert self.operatingSystemLoaded.id == 1
        assert self.operatingSystemLoaded.storageName == "test storage"
        assert self.operatingSystemLoaded.storageAction == "saved"
        assert self.operatingSystemLoaded.targetOperatingSystemRelease == "11"
        assert self.operatingSystemLoaded.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemLoaded.targetComponentName == "test component"
        assert self.operatingSystemLoaded.targetComponentType == "graphicCard"
        assert self.operatingSystemLoaded.targetSystemId == 7
        assert self.operatingSystemLoaded.targetId == 42
        assert self.operatingSystemLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemLoaded.targetClassName == "TestTarget"
        assert self.operatingSystemLoaded.targetClassId == 10
        assert self.operatingSystemLoaded.targetClassCode == 256
        assert self.operatingSystemLoaded.eventType == "operatingSystemLoaded"
        assert self.operatingSystemLoaded.event == "operating system loaded"
        assert self.operatingSystemLoaded.classType == "OperatingSystemLoaded"
        assert self.operatingSystemLoaded.className == "OperatingSystemLoaded"
        assert self.operatingSystemLoaded.isConform == True

    def test_creation(self):
        defaultOperatingSystemLoaded = OperatingSystemLoaded()
        assert defaultOperatingSystemLoaded.id == 0
        assert defaultOperatingSystemLoaded.readOnly == True
        assert defaultOperatingSystemLoaded.storageName == ""
        assert defaultOperatingSystemLoaded.storageAction == "load"
        assert defaultOperatingSystemLoaded.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemLoaded.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemLoaded.targetComponentName == ""
        assert defaultOperatingSystemLoaded.targetComponentType == ""
        assert defaultOperatingSystemLoaded.targetSystemId == 0
        assert defaultOperatingSystemLoaded.targetId == 0
        assert defaultOperatingSystemLoaded.targetClassUuid == ""
        assert defaultOperatingSystemLoaded.targetClassName == ""
        assert defaultOperatingSystemLoaded.targetClassId == 0
        assert defaultOperatingSystemLoaded.targetClassCode == 0
        assert defaultOperatingSystemLoaded.eventType == "operatingSystemStorageEvent"
        assert defaultOperatingSystemLoaded.event == "operating system loaded"
        assert defaultOperatingSystemLoaded.eventCode == 0
        assert defaultOperatingSystemLoaded.eventLevel == 0
        assert defaultOperatingSystemLoaded.classType == "OperatingSystemLoaded"
        assert defaultOperatingSystemLoaded.className == "OperatingSystemLoaded"
        assert defaultOperatingSystemLoaded.isConform == True

        with self.assertRaises(OperatingSystemLoaded):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(OperatingSystemStorageEvent):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(SystemComponentLoaded):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(ClassStorageEvent):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemLoaded
        with self.assertRaises(Event):
            raise defaultOperatingSystemLoaded

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                OperatingSystemLoaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemLoaded.to_dict()
        createdOperatingSystemLoaded = OperatingSystemLoaded.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemLoaded, OperatingSystemLoaded)
        assert createdOperatingSystemLoaded == self.operatingSystemLoaded
        assert createdOperatingSystemLoaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLoaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemLoaded = OperatingSystemLoaded.__init_from_json__(self.operatingSystemLoaded.to_json())
        assert isinstance(createdOperatingSystemLoaded, OperatingSystemLoaded)
        assert createdOperatingSystemLoaded == self.operatingSystemLoaded

        with self.assertRaises(TypeError):
            OperatingSystemLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLoaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemLoaded = OperatingSystemLoaded.__init_from_bytes__(self.operatingSystemLoaded.to_bytes())
        assert isinstance(createdOperatingSystemLoaded, OperatingSystemLoaded)
        assert createdOperatingSystemLoaded == self.operatingSystemLoaded

        with self.assertRaises(TypeError):
            OperatingSystemLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLoaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemLoaded, attributeName, newValue)
            assert getattr(self.operatingSystemLoaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemLoaded, attributeName, badValue)
            assert getattr(self.operatingSystemLoaded, attributeName) == newValue

            self.operatingSystemLoaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemLoaded, attributeName, newValue)
            self.operatingSystemLoaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemLoaded.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemLoaded, attributeName)
            setattr(self.operatingSystemLoaded, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemLoaded, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemLoaded.check_attributes_conformity() == False
            assert self.operatingSystemLoaded.isConform == False
            assert str(self.operatingSystemLoaded) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemLoaded, f"_{attributeName}", value)
            assert getattr(self.operatingSystemLoaded, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemLoaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemLoaded.set_target_from_instance(source) == True
        assert self.operatingSystemLoaded.targetId == 55
        assert self.operatingSystemLoaded.targetClassUuid == source.uuid
        assert self.operatingSystemLoaded.targetClassName == source.className
        assert self.operatingSystemLoaded.targetClassId == 12
        assert self.operatingSystemLoaded.targetClassCode == 0x120
        assert self.operatingSystemLoaded.targetComponentName == source.componentName
        assert self.operatingSystemLoaded.targetComponentType == source.componentType
        assert self.operatingSystemLoaded.targetSystemId == source.systemId
        assert self.operatingSystemLoaded.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLoaded.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLoaded.set_target_from_instance(badSource) == False
        assert self.operatingSystemLoaded.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLoaded.set_target_from_instance(source) == False

        self.operatingSystemLoaded.lock()
        assert self.operatingSystemLoaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemLoaded.set_target_from_component(source) == True
        assert self.operatingSystemLoaded.targetId == 55
        assert self.operatingSystemLoaded.targetClassUuid == source.uuid
        assert self.operatingSystemLoaded.targetClassName == source.className
        assert self.operatingSystemLoaded.targetClassId == 12
        assert self.operatingSystemLoaded.targetClassCode == 0x120
        assert self.operatingSystemLoaded.targetComponentName == source.componentName
        assert self.operatingSystemLoaded.targetComponentType == source.componentType
        assert self.operatingSystemLoaded.targetSystemId == source.systemId
        assert self.operatingSystemLoaded.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLoaded.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLoaded.set_target_from_component(badSource) == False
        assert self.operatingSystemLoaded.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLoaded.set_target_from_component(source) == False

        self.operatingSystemLoaded.lock()
        assert self.operatingSystemLoaded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemLoaded.update({
            "storageName": "new storage",
            "storageAction": "loaded",
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.operatingSystemLoaded.storageName == "new storage"
        assert self.operatingSystemLoaded.storageAction == "loaded"
        assert self.operatingSystemLoaded.targetOperatingSystemRelease == "12"
        assert self.operatingSystemLoaded.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemLoaded.targetComponentName == "new component"
        assert self.operatingSystemLoaded.targetComponentType == "soundCard"
        assert self.operatingSystemLoaded.targetSystemId == 8
        assert self.operatingSystemLoaded.targetId == 43
        assert self.operatingSystemLoaded.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemLoaded.targetClassName == "NewTarget"
        assert self.operatingSystemLoaded.targetClassId == 11
        assert self.operatingSystemLoaded.targetClassCode == 257
        assert self.operatingSystemLoaded.description == "updated"

        assert self.operatingSystemLoaded.update({"unknownKey": 1}) == False
        assert self.operatingSystemLoaded.update("not_a_dict") == False
        assert self.operatingSystemLoaded.update({"readOnly": True}) == True
        assert self.operatingSystemLoaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemLoaded.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemLoaded.checksum
        assert "checksum" not in self.operatingSystemLoaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemLoaded(readOnly=False)
        assert target.from_dict(self.operatingSystemLoaded.to_dict()) == True
        assert target == self.operatingSystemLoaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemLoaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemLoaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemLoaded)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.operatingSystemLoaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemLoaded.uuid == "restored-uuid"
        assert self.operatingSystemLoaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemLoaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemLoaded.checksum
        assert self.operatingSystemLoaded.restore_identity({}) == False
        assert self.operatingSystemLoaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemLoaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemLoaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemLoaded.clone()
            assert clone.uuid != self.operatingSystemLoaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemLoaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemLoaded = self.build_operatingSystemLoaded(readOnly=True)
        assert lockedOperatingSystemLoaded.unlock() == True
        assert lockedOperatingSystemLoaded.instanceVersion == 2
        assert lockedOperatingSystemLoaded.unlock() == False
        assert lockedOperatingSystemLoaded.instanceVersion == 2

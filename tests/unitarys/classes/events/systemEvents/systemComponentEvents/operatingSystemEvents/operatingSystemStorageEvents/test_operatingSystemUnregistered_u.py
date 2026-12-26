"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemUnregistered import *

class Test_operatingSystemUnregistered_u(unittest.TestCase):
    """
        testing class of the OperatingSystemUnregistered

            attribute:
                operatingSystemUnregistered: class to test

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

    def build_operatingSystemUnregistered(self, readOnly: bool = False):
        return OperatingSystemUnregistered(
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
            eventType="operatingSystemUnregistered",
            event="operating system unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUnregistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUnregistered",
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
            self.operatingSystemUnregistered = self.build_operatingSystemUnregistered()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemUnregistered, OperatingSystemUnregistered)
        assert isinstance(self.operatingSystemUnregistered, OperatingSystemStorageEvent)
        assert isinstance(self.operatingSystemUnregistered, OperatingSystemEvent)
        assert isinstance(self.operatingSystemUnregistered, SystemComponentUnregistered)
        assert isinstance(self.operatingSystemUnregistered, SystemComponentStorageEvent)
        assert isinstance(self.operatingSystemUnregistered, SystemComponentEvent)
        assert isinstance(self.operatingSystemUnregistered, ClassStorageEvent)
        assert isinstance(self.operatingSystemUnregistered, ClassEvent)
        assert isinstance(self.operatingSystemUnregistered, Event)
        assert isinstance(self.operatingSystemUnregistered, MainClass)
        assert isinstance(self.operatingSystemUnregistered, Exception)

        assert self.operatingSystemUnregistered.id == 1
        assert self.operatingSystemUnregistered.storageName == "test storage"
        assert self.operatingSystemUnregistered.storageAction == "saved"
        assert self.operatingSystemUnregistered.targetOperatingSystemRelease == "11"
        assert self.operatingSystemUnregistered.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemUnregistered.targetComponentName == "test component"
        assert self.operatingSystemUnregistered.targetComponentType == "graphicCard"
        assert self.operatingSystemUnregistered.targetSystemId == 7
        assert self.operatingSystemUnregistered.targetId == 42
        assert self.operatingSystemUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemUnregistered.targetClassName == "TestTarget"
        assert self.operatingSystemUnregistered.targetClassId == 10
        assert self.operatingSystemUnregistered.targetClassCode == 256
        assert self.operatingSystemUnregistered.eventType == "operatingSystemUnregistered"
        assert self.operatingSystemUnregistered.event == "operating system unregistered"
        assert self.operatingSystemUnregistered.classType == "OperatingSystemUnregistered"
        assert self.operatingSystemUnregistered.className == "OperatingSystemUnregistered"
        assert self.operatingSystemUnregistered.isConform == True

    def test_creation(self):
        defaultOperatingSystemUnregistered = OperatingSystemUnregistered()
        assert defaultOperatingSystemUnregistered.id == 0
        assert defaultOperatingSystemUnregistered.readOnly == True
        assert defaultOperatingSystemUnregistered.storageName == ""
        assert defaultOperatingSystemUnregistered.storageAction == "unregister"
        assert defaultOperatingSystemUnregistered.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemUnregistered.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemUnregistered.targetComponentName == ""
        assert defaultOperatingSystemUnregistered.targetComponentType == ""
        assert defaultOperatingSystemUnregistered.targetSystemId == 0
        assert defaultOperatingSystemUnregistered.targetId == 0
        assert defaultOperatingSystemUnregistered.targetClassUuid == ""
        assert defaultOperatingSystemUnregistered.targetClassName == ""
        assert defaultOperatingSystemUnregistered.targetClassId == 0
        assert defaultOperatingSystemUnregistered.targetClassCode == 0
        assert defaultOperatingSystemUnregistered.eventType == "operatingSystemStorageEvent"
        assert defaultOperatingSystemUnregistered.event == "operating system unregistered"
        assert defaultOperatingSystemUnregistered.eventCode == 0
        assert defaultOperatingSystemUnregistered.eventLevel == 0
        assert defaultOperatingSystemUnregistered.classType == "OperatingSystemUnregistered"
        assert defaultOperatingSystemUnregistered.className == "OperatingSystemUnregistered"
        assert defaultOperatingSystemUnregistered.isConform == True

        with self.assertRaises(OperatingSystemUnregistered):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(OperatingSystemStorageEvent):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(SystemComponentUnregistered):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(ClassStorageEvent):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemUnregistered
        with self.assertRaises(Event):
            raise defaultOperatingSystemUnregistered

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
                OperatingSystemUnregistered(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemUnregistered.to_dict()
        createdOperatingSystemUnregistered = OperatingSystemUnregistered.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemUnregistered, OperatingSystemUnregistered)
        assert createdOperatingSystemUnregistered == self.operatingSystemUnregistered
        assert createdOperatingSystemUnregistered.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnregistered.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemUnregistered = OperatingSystemUnregistered.__init_from_json__(self.operatingSystemUnregistered.to_json())
        assert isinstance(createdOperatingSystemUnregistered, OperatingSystemUnregistered)
        assert createdOperatingSystemUnregistered == self.operatingSystemUnregistered

        with self.assertRaises(TypeError):
            OperatingSystemUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnregistered.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemUnregistered = OperatingSystemUnregistered.__init_from_bytes__(self.operatingSystemUnregistered.to_bytes())
        assert isinstance(createdOperatingSystemUnregistered, OperatingSystemUnregistered)
        assert createdOperatingSystemUnregistered == self.operatingSystemUnregistered

        with self.assertRaises(TypeError):
            OperatingSystemUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUnregistered.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemUnregistered, attributeName, newValue)
            assert getattr(self.operatingSystemUnregistered, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemUnregistered, attributeName, badValue)
            assert getattr(self.operatingSystemUnregistered, attributeName) == newValue

            self.operatingSystemUnregistered.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemUnregistered, attributeName, newValue)
            self.operatingSystemUnregistered.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemUnregistered.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemUnregistered, attributeName)
            setattr(self.operatingSystemUnregistered, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemUnregistered, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemUnregistered.check_attributes_conformity() == False
            assert self.operatingSystemUnregistered.isConform == False
            assert str(self.operatingSystemUnregistered) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemUnregistered, f"_{attributeName}", value)
            assert getattr(self.operatingSystemUnregistered, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemUnregistered.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemUnregistered.set_target_from_instance(source) == True
        assert self.operatingSystemUnregistered.targetId == 55
        assert self.operatingSystemUnregistered.targetClassUuid == source.uuid
        assert self.operatingSystemUnregistered.targetClassName == source.className
        assert self.operatingSystemUnregistered.targetClassId == 12
        assert self.operatingSystemUnregistered.targetClassCode == 0x120
        assert self.operatingSystemUnregistered.targetComponentName == source.componentName
        assert self.operatingSystemUnregistered.targetComponentType == source.componentType
        assert self.operatingSystemUnregistered.targetSystemId == source.systemId
        assert self.operatingSystemUnregistered.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnregistered.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUnregistered.set_target_from_instance(badSource) == False
        assert self.operatingSystemUnregistered.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUnregistered.set_target_from_instance(source) == False

        self.operatingSystemUnregistered.lock()
        assert self.operatingSystemUnregistered.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemUnregistered.set_target_from_component(source) == True
        assert self.operatingSystemUnregistered.targetId == 55
        assert self.operatingSystemUnregistered.targetClassUuid == source.uuid
        assert self.operatingSystemUnregistered.targetClassName == source.className
        assert self.operatingSystemUnregistered.targetClassId == 12
        assert self.operatingSystemUnregistered.targetClassCode == 0x120
        assert self.operatingSystemUnregistered.targetComponentName == source.componentName
        assert self.operatingSystemUnregistered.targetComponentType == source.componentType
        assert self.operatingSystemUnregistered.targetSystemId == source.systemId
        assert self.operatingSystemUnregistered.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUnregistered.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUnregistered.set_target_from_component(badSource) == False
        assert self.operatingSystemUnregistered.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUnregistered.set_target_from_component(source) == False

        self.operatingSystemUnregistered.lock()
        assert self.operatingSystemUnregistered.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemUnregistered.update({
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
        assert self.operatingSystemUnregistered.storageName == "new storage"
        assert self.operatingSystemUnregistered.storageAction == "loaded"
        assert self.operatingSystemUnregistered.targetOperatingSystemRelease == "12"
        assert self.operatingSystemUnregistered.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemUnregistered.targetComponentName == "new component"
        assert self.operatingSystemUnregistered.targetComponentType == "soundCard"
        assert self.operatingSystemUnregistered.targetSystemId == 8
        assert self.operatingSystemUnregistered.targetId == 43
        assert self.operatingSystemUnregistered.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemUnregistered.targetClassName == "NewTarget"
        assert self.operatingSystemUnregistered.targetClassId == 11
        assert self.operatingSystemUnregistered.targetClassCode == 257
        assert self.operatingSystemUnregistered.description == "updated"

        assert self.operatingSystemUnregistered.update({"unknownKey": 1}) == False
        assert self.operatingSystemUnregistered.update("not_a_dict") == False
        assert self.operatingSystemUnregistered.update({"readOnly": True}) == True
        assert self.operatingSystemUnregistered.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemUnregistered.to_dict()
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
        assert data["checksum"] == self.operatingSystemUnregistered.checksum
        assert "checksum" not in self.operatingSystemUnregistered.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemUnregistered(readOnly=False)
        assert target.from_dict(self.operatingSystemUnregistered.to_dict()) == True
        assert target == self.operatingSystemUnregistered

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemUnregistered.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemUnregistered.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemUnregistered)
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
        assert self.operatingSystemUnregistered.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemUnregistered.uuid == "restored-uuid"
        assert self.operatingSystemUnregistered.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemUnregistered.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemUnregistered.checksum
        assert self.operatingSystemUnregistered.restore_identity({}) == False
        assert self.operatingSystemUnregistered.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemUnregistered.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemUnregistered.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemUnregistered.clone()
            assert clone.uuid != self.operatingSystemUnregistered.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemUnregistered.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemUnregistered = self.build_operatingSystemUnregistered(readOnly=True)
        assert lockedOperatingSystemUnregistered.unlock() == True
        assert lockedOperatingSystemUnregistered.instanceVersion == 2
        assert lockedOperatingSystemUnregistered.unlock() == False
        assert lockedOperatingSystemUnregistered.instanceVersion == 2

"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemSaved import *

class Test_operatingSystemSaved_u(unittest.TestCase):
    """
        testing class of the OperatingSystemSaved

            attribute:
                operatingSystemSaved: class to test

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

    def build_operatingSystemSaved(self, readOnly: bool = False):
        return OperatingSystemSaved(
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
            eventType="operatingSystemSaved",
            event="operating system saved",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSaved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSaved",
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
            self.operatingSystemSaved = self.build_operatingSystemSaved()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemSaved, OperatingSystemSaved)
        assert isinstance(self.operatingSystemSaved, OperatingSystemStorageEvent)
        assert isinstance(self.operatingSystemSaved, OperatingSystemEvent)
        assert isinstance(self.operatingSystemSaved, SystemComponentSaved)
        assert isinstance(self.operatingSystemSaved, SystemComponentStorageEvent)
        assert isinstance(self.operatingSystemSaved, SystemComponentEvent)
        assert isinstance(self.operatingSystemSaved, ClassStorageEvent)
        assert isinstance(self.operatingSystemSaved, ClassEvent)
        assert isinstance(self.operatingSystemSaved, Event)
        assert isinstance(self.operatingSystemSaved, MainClass)
        assert isinstance(self.operatingSystemSaved, Exception)

        assert self.operatingSystemSaved.id == 1
        assert self.operatingSystemSaved.storageName == "test storage"
        assert self.operatingSystemSaved.storageAction == "saved"
        assert self.operatingSystemSaved.targetOperatingSystemRelease == "11"
        assert self.operatingSystemSaved.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemSaved.targetComponentName == "test component"
        assert self.operatingSystemSaved.targetComponentType == "graphicCard"
        assert self.operatingSystemSaved.targetSystemId == 7
        assert self.operatingSystemSaved.targetId == 42
        assert self.operatingSystemSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemSaved.targetClassName == "TestTarget"
        assert self.operatingSystemSaved.targetClassId == 10
        assert self.operatingSystemSaved.targetClassCode == 256
        assert self.operatingSystemSaved.eventType == "operatingSystemSaved"
        assert self.operatingSystemSaved.event == "operating system saved"
        assert self.operatingSystemSaved.classType == "OperatingSystemSaved"
        assert self.operatingSystemSaved.className == "OperatingSystemSaved"
        assert self.operatingSystemSaved.isConform == True

    def test_creation(self):
        defaultOperatingSystemSaved = OperatingSystemSaved()
        assert defaultOperatingSystemSaved.id == 0
        assert defaultOperatingSystemSaved.readOnly == True
        assert defaultOperatingSystemSaved.storageName == ""
        assert defaultOperatingSystemSaved.storageAction == "save"
        assert defaultOperatingSystemSaved.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemSaved.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemSaved.targetComponentName == ""
        assert defaultOperatingSystemSaved.targetComponentType == ""
        assert defaultOperatingSystemSaved.targetSystemId == 0
        assert defaultOperatingSystemSaved.targetId == 0
        assert defaultOperatingSystemSaved.targetClassUuid == ""
        assert defaultOperatingSystemSaved.targetClassName == ""
        assert defaultOperatingSystemSaved.targetClassId == 0
        assert defaultOperatingSystemSaved.targetClassCode == 0
        assert defaultOperatingSystemSaved.eventType == "operatingSystemStorageEvent"
        assert defaultOperatingSystemSaved.event == "operating system saved"
        assert defaultOperatingSystemSaved.eventCode == 0
        assert defaultOperatingSystemSaved.eventLevel == 0
        assert defaultOperatingSystemSaved.classType == "OperatingSystemSaved"
        assert defaultOperatingSystemSaved.className == "OperatingSystemSaved"
        assert defaultOperatingSystemSaved.isConform == True

        with self.assertRaises(OperatingSystemSaved):
            raise defaultOperatingSystemSaved
        with self.assertRaises(OperatingSystemStorageEvent):
            raise defaultOperatingSystemSaved
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemSaved
        with self.assertRaises(SystemComponentSaved):
            raise defaultOperatingSystemSaved
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultOperatingSystemSaved
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemSaved
        with self.assertRaises(ClassStorageEvent):
            raise defaultOperatingSystemSaved
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemSaved
        with self.assertRaises(Event):
            raise defaultOperatingSystemSaved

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
                OperatingSystemSaved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemSaved.to_dict()
        createdOperatingSystemSaved = OperatingSystemSaved.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemSaved, OperatingSystemSaved)
        assert createdOperatingSystemSaved == self.operatingSystemSaved
        assert createdOperatingSystemSaved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSaved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemSaved = OperatingSystemSaved.__init_from_json__(self.operatingSystemSaved.to_json())
        assert isinstance(createdOperatingSystemSaved, OperatingSystemSaved)
        assert createdOperatingSystemSaved == self.operatingSystemSaved

        with self.assertRaises(TypeError):
            OperatingSystemSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSaved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemSaved = OperatingSystemSaved.__init_from_bytes__(self.operatingSystemSaved.to_bytes())
        assert isinstance(createdOperatingSystemSaved, OperatingSystemSaved)
        assert createdOperatingSystemSaved == self.operatingSystemSaved

        with self.assertRaises(TypeError):
            OperatingSystemSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSaved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemSaved, attributeName, newValue)
            assert getattr(self.operatingSystemSaved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemSaved, attributeName, badValue)
            assert getattr(self.operatingSystemSaved, attributeName) == newValue

            self.operatingSystemSaved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemSaved, attributeName, newValue)
            self.operatingSystemSaved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemSaved.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemSaved, attributeName)
            setattr(self.operatingSystemSaved, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemSaved, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemSaved.check_attributes_conformity() == False
            assert self.operatingSystemSaved.isConform == False
            assert str(self.operatingSystemSaved) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemSaved, f"_{attributeName}", value)
            assert getattr(self.operatingSystemSaved, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemSaved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemSaved.set_target_from_instance(source) == True
        assert self.operatingSystemSaved.targetId == 55
        assert self.operatingSystemSaved.targetClassUuid == source.uuid
        assert self.operatingSystemSaved.targetClassName == source.className
        assert self.operatingSystemSaved.targetClassId == 12
        assert self.operatingSystemSaved.targetClassCode == 0x120
        assert self.operatingSystemSaved.targetComponentName == source.componentName
        assert self.operatingSystemSaved.targetComponentType == source.componentType
        assert self.operatingSystemSaved.targetSystemId == source.systemId
        assert self.operatingSystemSaved.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSaved.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSaved.set_target_from_instance(badSource) == False
        assert self.operatingSystemSaved.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSaved.set_target_from_instance(source) == False

        self.operatingSystemSaved.lock()
        assert self.operatingSystemSaved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemSaved.set_target_from_component(source) == True
        assert self.operatingSystemSaved.targetId == 55
        assert self.operatingSystemSaved.targetClassUuid == source.uuid
        assert self.operatingSystemSaved.targetClassName == source.className
        assert self.operatingSystemSaved.targetClassId == 12
        assert self.operatingSystemSaved.targetClassCode == 0x120
        assert self.operatingSystemSaved.targetComponentName == source.componentName
        assert self.operatingSystemSaved.targetComponentType == source.componentType
        assert self.operatingSystemSaved.targetSystemId == source.systemId
        assert self.operatingSystemSaved.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSaved.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSaved.set_target_from_component(badSource) == False
        assert self.operatingSystemSaved.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSaved.set_target_from_component(source) == False

        self.operatingSystemSaved.lock()
        assert self.operatingSystemSaved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemSaved.update({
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
        assert self.operatingSystemSaved.storageName == "new storage"
        assert self.operatingSystemSaved.storageAction == "loaded"
        assert self.operatingSystemSaved.targetOperatingSystemRelease == "12"
        assert self.operatingSystemSaved.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemSaved.targetComponentName == "new component"
        assert self.operatingSystemSaved.targetComponentType == "soundCard"
        assert self.operatingSystemSaved.targetSystemId == 8
        assert self.operatingSystemSaved.targetId == 43
        assert self.operatingSystemSaved.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemSaved.targetClassName == "NewTarget"
        assert self.operatingSystemSaved.targetClassId == 11
        assert self.operatingSystemSaved.targetClassCode == 257
        assert self.operatingSystemSaved.description == "updated"

        assert self.operatingSystemSaved.update({"unknownKey": 1}) == False
        assert self.operatingSystemSaved.update("not_a_dict") == False
        assert self.operatingSystemSaved.update({"readOnly": True}) == True
        assert self.operatingSystemSaved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemSaved.to_dict()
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
        assert data["checksum"] == self.operatingSystemSaved.checksum
        assert "checksum" not in self.operatingSystemSaved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemSaved(readOnly=False)
        assert target.from_dict(self.operatingSystemSaved.to_dict()) == True
        assert target == self.operatingSystemSaved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemSaved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemSaved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemSaved)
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
        assert self.operatingSystemSaved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemSaved.uuid == "restored-uuid"
        assert self.operatingSystemSaved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemSaved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemSaved.checksum
        assert self.operatingSystemSaved.restore_identity({}) == False
        assert self.operatingSystemSaved.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemSaved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemSaved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemSaved.clone()
            assert clone.uuid != self.operatingSystemSaved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemSaved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemSaved = self.build_operatingSystemSaved(readOnly=True)
        assert lockedOperatingSystemSaved.unlock() == True
        assert lockedOperatingSystemSaved.instanceVersion == 2
        assert lockedOperatingSystemSaved.unlock() == False
        assert lockedOperatingSystemSaved.instanceVersion == 2

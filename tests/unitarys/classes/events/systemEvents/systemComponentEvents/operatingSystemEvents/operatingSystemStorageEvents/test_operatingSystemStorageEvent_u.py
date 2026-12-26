"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemStorageEvents.operatingSystemStorageEvent import *

class Test_operatingSystemStorageEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemStorageEvent

            attribute:
                operatingSystemStorageEvent: class to test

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

    def build_operatingSystemStorageEvent(self, readOnly: bool = False):
        return OperatingSystemStorageEvent(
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
            eventType="operatingSystemStorageEvent",
            event="operating system storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStorageEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStorageEvent",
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
            self.operatingSystemStorageEvent = self.build_operatingSystemStorageEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemStorageEvent, OperatingSystemStorageEvent)
        assert isinstance(self.operatingSystemStorageEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemStorageEvent, SystemComponentStorageEvent)
        assert isinstance(self.operatingSystemStorageEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemStorageEvent, ClassStorageEvent)
        assert isinstance(self.operatingSystemStorageEvent, ClassEvent)
        assert isinstance(self.operatingSystemStorageEvent, Event)
        assert isinstance(self.operatingSystemStorageEvent, MainClass)
        assert isinstance(self.operatingSystemStorageEvent, Exception)

        assert self.operatingSystemStorageEvent.id == 1
        assert self.operatingSystemStorageEvent.storageName == "test storage"
        assert self.operatingSystemStorageEvent.storageAction == "saved"
        assert self.operatingSystemStorageEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemStorageEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemStorageEvent.targetComponentName == "test component"
        assert self.operatingSystemStorageEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemStorageEvent.targetSystemId == 7
        assert self.operatingSystemStorageEvent.targetId == 42
        assert self.operatingSystemStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemStorageEvent.targetClassName == "TestTarget"
        assert self.operatingSystemStorageEvent.targetClassId == 10
        assert self.operatingSystemStorageEvent.targetClassCode == 256
        assert self.operatingSystemStorageEvent.eventType == "operatingSystemStorageEvent"
        assert self.operatingSystemStorageEvent.event == "operating system storage event"
        assert self.operatingSystemStorageEvent.classType == "OperatingSystemStorageEvent"
        assert self.operatingSystemStorageEvent.className == "OperatingSystemStorageEvent"
        assert self.operatingSystemStorageEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemStorageEvent = OperatingSystemStorageEvent()
        assert defaultOperatingSystemStorageEvent.id == 0
        assert defaultOperatingSystemStorageEvent.readOnly == True
        assert defaultOperatingSystemStorageEvent.storageName == ""
        assert defaultOperatingSystemStorageEvent.storageAction == ""
        assert defaultOperatingSystemStorageEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemStorageEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemStorageEvent.targetComponentName == ""
        assert defaultOperatingSystemStorageEvent.targetComponentType == ""
        assert defaultOperatingSystemStorageEvent.targetSystemId == 0
        assert defaultOperatingSystemStorageEvent.targetId == 0
        assert defaultOperatingSystemStorageEvent.targetClassUuid == ""
        assert defaultOperatingSystemStorageEvent.targetClassName == ""
        assert defaultOperatingSystemStorageEvent.targetClassId == 0
        assert defaultOperatingSystemStorageEvent.targetClassCode == 0
        assert defaultOperatingSystemStorageEvent.eventType == "operatingSystemStorageEvent"
        assert defaultOperatingSystemStorageEvent.event == "operating system storage event"
        assert defaultOperatingSystemStorageEvent.eventCode == 0
        assert defaultOperatingSystemStorageEvent.eventLevel == 0
        assert defaultOperatingSystemStorageEvent.classType == "OperatingSystemStorageEvent"
        assert defaultOperatingSystemStorageEvent.className == "OperatingSystemStorageEvent"
        assert defaultOperatingSystemStorageEvent.isConform == True

        with self.assertRaises(OperatingSystemStorageEvent):
            raise defaultOperatingSystemStorageEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemStorageEvent
        with self.assertRaises(SystemComponentStorageEvent):
            raise defaultOperatingSystemStorageEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemStorageEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultOperatingSystemStorageEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemStorageEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemStorageEvent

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
                OperatingSystemStorageEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemStorageEvent.to_dict()
        createdOperatingSystemStorageEvent = OperatingSystemStorageEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemStorageEvent, OperatingSystemStorageEvent)
        assert createdOperatingSystemStorageEvent == self.operatingSystemStorageEvent
        assert createdOperatingSystemStorageEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStorageEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemStorageEvent = OperatingSystemStorageEvent.__init_from_json__(self.operatingSystemStorageEvent.to_json())
        assert isinstance(createdOperatingSystemStorageEvent, OperatingSystemStorageEvent)
        assert createdOperatingSystemStorageEvent == self.operatingSystemStorageEvent

        with self.assertRaises(TypeError):
            OperatingSystemStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStorageEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemStorageEvent = OperatingSystemStorageEvent.__init_from_bytes__(self.operatingSystemStorageEvent.to_bytes())
        assert isinstance(createdOperatingSystemStorageEvent, OperatingSystemStorageEvent)
        assert createdOperatingSystemStorageEvent == self.operatingSystemStorageEvent

        with self.assertRaises(TypeError):
            OperatingSystemStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStorageEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemStorageEvent, attributeName, newValue)
            assert getattr(self.operatingSystemStorageEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemStorageEvent, attributeName, badValue)
            assert getattr(self.operatingSystemStorageEvent, attributeName) == newValue

            self.operatingSystemStorageEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemStorageEvent, attributeName, newValue)
            self.operatingSystemStorageEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemStorageEvent.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemStorageEvent, attributeName)
            setattr(self.operatingSystemStorageEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemStorageEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemStorageEvent.check_attributes_conformity() == False
            assert self.operatingSystemStorageEvent.isConform == False
            assert str(self.operatingSystemStorageEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemStorageEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemStorageEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemStorageEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemStorageEvent.set_target_from_instance(source) == True
        assert self.operatingSystemStorageEvent.targetId == 55
        assert self.operatingSystemStorageEvent.targetClassUuid == source.uuid
        assert self.operatingSystemStorageEvent.targetClassName == source.className
        assert self.operatingSystemStorageEvent.targetClassId == 12
        assert self.operatingSystemStorageEvent.targetClassCode == 0x120
        assert self.operatingSystemStorageEvent.targetComponentName == source.componentName
        assert self.operatingSystemStorageEvent.targetComponentType == source.componentType
        assert self.operatingSystemStorageEvent.targetSystemId == source.systemId
        assert self.operatingSystemStorageEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStorageEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStorageEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemStorageEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStorageEvent.set_target_from_instance(source) == False

        self.operatingSystemStorageEvent.lock()
        assert self.operatingSystemStorageEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemStorageEvent.set_target_from_component(source) == True
        assert self.operatingSystemStorageEvent.targetId == 55
        assert self.operatingSystemStorageEvent.targetClassUuid == source.uuid
        assert self.operatingSystemStorageEvent.targetClassName == source.className
        assert self.operatingSystemStorageEvent.targetClassId == 12
        assert self.operatingSystemStorageEvent.targetClassCode == 0x120
        assert self.operatingSystemStorageEvent.targetComponentName == source.componentName
        assert self.operatingSystemStorageEvent.targetComponentType == source.componentType
        assert self.operatingSystemStorageEvent.targetSystemId == source.systemId
        assert self.operatingSystemStorageEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStorageEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStorageEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemStorageEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStorageEvent.set_target_from_component(source) == False

        self.operatingSystemStorageEvent.lock()
        assert self.operatingSystemStorageEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemStorageEvent.update({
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
        assert self.operatingSystemStorageEvent.storageName == "new storage"
        assert self.operatingSystemStorageEvent.storageAction == "loaded"
        assert self.operatingSystemStorageEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemStorageEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemStorageEvent.targetComponentName == "new component"
        assert self.operatingSystemStorageEvent.targetComponentType == "soundCard"
        assert self.operatingSystemStorageEvent.targetSystemId == 8
        assert self.operatingSystemStorageEvent.targetId == 43
        assert self.operatingSystemStorageEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemStorageEvent.targetClassName == "NewTarget"
        assert self.operatingSystemStorageEvent.targetClassId == 11
        assert self.operatingSystemStorageEvent.targetClassCode == 257
        assert self.operatingSystemStorageEvent.description == "updated"

        assert self.operatingSystemStorageEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemStorageEvent.update("not_a_dict") == False
        assert self.operatingSystemStorageEvent.update({"readOnly": True}) == True
        assert self.operatingSystemStorageEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemStorageEvent.to_dict()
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
        assert data["checksum"] == self.operatingSystemStorageEvent.checksum
        assert "checksum" not in self.operatingSystemStorageEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemStorageEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemStorageEvent.to_dict()) == True
        assert target == self.operatingSystemStorageEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemStorageEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemStorageEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemStorageEvent)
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
        assert self.operatingSystemStorageEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemStorageEvent.uuid == "restored-uuid"
        assert self.operatingSystemStorageEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemStorageEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemStorageEvent.checksum
        assert self.operatingSystemStorageEvent.restore_identity({}) == False
        assert self.operatingSystemStorageEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemStorageEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemStorageEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemStorageEvent.clone()
            assert clone.uuid != self.operatingSystemStorageEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemStorageEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemStorageEvent = self.build_operatingSystemStorageEvent(readOnly=True)
        assert lockedOperatingSystemStorageEvent.unlock() == True
        assert lockedOperatingSystemStorageEvent.instanceVersion == 2
        assert lockedOperatingSystemStorageEvent.unlock() == False
        assert lockedOperatingSystemStorageEvent.instanceVersion == 2

"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemInitialized import *

class Test_operatingSystemInitialized_u(unittest.TestCase):
    """
        testing class of the OperatingSystemInitialized

            attribute:
                operatingSystemInitialized: class to test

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

    def build_operatingSystemInitialized(self, readOnly: bool = False):
        return OperatingSystemInitialized(
            id=1,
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
            eventType="operatingSystemInitialized",
            event="operating system initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInitialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInitialized",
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
            self.operatingSystemInitialized = self.build_operatingSystemInitialized()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemInitialized, OperatingSystemInitialized)
        assert isinstance(self.operatingSystemInitialized, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemInitialized, OperatingSystemEvent)
        assert isinstance(self.operatingSystemInitialized, SystemComponentInitialized)
        assert isinstance(self.operatingSystemInitialized, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemInitialized, SystemComponentEvent)
        assert isinstance(self.operatingSystemInitialized, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemInitialized, ClassEvent)
        assert isinstance(self.operatingSystemInitialized, Event)
        assert isinstance(self.operatingSystemInitialized, MainClass)
        assert isinstance(self.operatingSystemInitialized, Exception)

        assert self.operatingSystemInitialized.id == 1
        assert self.operatingSystemInitialized.targetOperatingSystemRelease == "11"
        assert self.operatingSystemInitialized.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemInitialized.targetComponentName == "test component"
        assert self.operatingSystemInitialized.targetComponentType == "graphicCard"
        assert self.operatingSystemInitialized.targetSystemId == 7
        assert self.operatingSystemInitialized.targetId == 42
        assert self.operatingSystemInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemInitialized.targetClassName == "TestTarget"
        assert self.operatingSystemInitialized.targetClassId == 10
        assert self.operatingSystemInitialized.targetClassCode == 256
        assert self.operatingSystemInitialized.eventType == "operatingSystemInitialized"
        assert self.operatingSystemInitialized.event == "operating system initialized"
        assert self.operatingSystemInitialized.classType == "OperatingSystemInitialized"
        assert self.operatingSystemInitialized.className == "OperatingSystemInitialized"
        assert self.operatingSystemInitialized.isConform == True

    def test_creation(self):
        defaultOperatingSystemInitialized = OperatingSystemInitialized()
        assert defaultOperatingSystemInitialized.id == 0
        assert defaultOperatingSystemInitialized.readOnly == True
        assert defaultOperatingSystemInitialized.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemInitialized.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemInitialized.targetComponentName == ""
        assert defaultOperatingSystemInitialized.targetComponentType == ""
        assert defaultOperatingSystemInitialized.targetSystemId == 0
        assert defaultOperatingSystemInitialized.targetId == 0
        assert defaultOperatingSystemInitialized.targetClassUuid == ""
        assert defaultOperatingSystemInitialized.targetClassName == ""
        assert defaultOperatingSystemInitialized.targetClassId == 0
        assert defaultOperatingSystemInitialized.targetClassCode == 0
        assert defaultOperatingSystemInitialized.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemInitialized.event == "operating system initialized"
        assert defaultOperatingSystemInitialized.eventCode == 0
        assert defaultOperatingSystemInitialized.eventLevel == 0
        assert defaultOperatingSystemInitialized.classType == "OperatingSystemInitialized"
        assert defaultOperatingSystemInitialized.className == "OperatingSystemInitialized"
        assert defaultOperatingSystemInitialized.isConform == True

        with self.assertRaises(OperatingSystemInitialized):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(SystemComponentInitialized):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemInitialized
        with self.assertRaises(Event):
            raise defaultOperatingSystemInitialized

        for attributeName, badValue in [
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
                OperatingSystemInitialized(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemInitialized.to_dict()
        createdOperatingSystemInitialized = OperatingSystemInitialized.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemInitialized, OperatingSystemInitialized)
        assert createdOperatingSystemInitialized == self.operatingSystemInitialized
        assert createdOperatingSystemInitialized.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInitialized.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemInitialized = OperatingSystemInitialized.__init_from_json__(self.operatingSystemInitialized.to_json())
        assert isinstance(createdOperatingSystemInitialized, OperatingSystemInitialized)
        assert createdOperatingSystemInitialized == self.operatingSystemInitialized

        with self.assertRaises(TypeError):
            OperatingSystemInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInitialized.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemInitialized = OperatingSystemInitialized.__init_from_bytes__(self.operatingSystemInitialized.to_bytes())
        assert isinstance(createdOperatingSystemInitialized, OperatingSystemInitialized)
        assert createdOperatingSystemInitialized == self.operatingSystemInitialized

        with self.assertRaises(TypeError):
            OperatingSystemInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInitialized.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.operatingSystemInitialized, attributeName, newValue)
            assert getattr(self.operatingSystemInitialized, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemInitialized, attributeName, badValue)
            assert getattr(self.operatingSystemInitialized, attributeName) == newValue

            self.operatingSystemInitialized.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemInitialized, attributeName, newValue)
            self.operatingSystemInitialized.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemInitialized.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.operatingSystemInitialized, attributeName)
            setattr(self.operatingSystemInitialized, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemInitialized, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemInitialized.check_attributes_conformity() == False
            assert self.operatingSystemInitialized.isConform == False
            assert str(self.operatingSystemInitialized) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemInitialized, f"_{attributeName}", value)
            assert getattr(self.operatingSystemInitialized, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemInitialized.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemInitialized.set_target_from_instance(source) == True
        assert self.operatingSystemInitialized.targetId == 55
        assert self.operatingSystemInitialized.targetClassUuid == source.uuid
        assert self.operatingSystemInitialized.targetClassName == source.className
        assert self.operatingSystemInitialized.targetClassId == 12
        assert self.operatingSystemInitialized.targetClassCode == 0x120
        assert self.operatingSystemInitialized.targetComponentName == source.componentName
        assert self.operatingSystemInitialized.targetComponentType == source.componentType
        assert self.operatingSystemInitialized.targetSystemId == source.systemId
        assert self.operatingSystemInitialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInitialized.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemInitialized.set_target_from_instance(badSource) == False
        assert self.operatingSystemInitialized.targetId == 55

        source._componentName = 123
        assert self.operatingSystemInitialized.set_target_from_instance(source) == False

        self.operatingSystemInitialized.lock()
        assert self.operatingSystemInitialized.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemInitialized.set_target_from_component(source) == True
        assert self.operatingSystemInitialized.targetId == 55
        assert self.operatingSystemInitialized.targetClassUuid == source.uuid
        assert self.operatingSystemInitialized.targetClassName == source.className
        assert self.operatingSystemInitialized.targetClassId == 12
        assert self.operatingSystemInitialized.targetClassCode == 0x120
        assert self.operatingSystemInitialized.targetComponentName == source.componentName
        assert self.operatingSystemInitialized.targetComponentType == source.componentType
        assert self.operatingSystemInitialized.targetSystemId == source.systemId
        assert self.operatingSystemInitialized.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInitialized.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemInitialized.set_target_from_component(badSource) == False
        assert self.operatingSystemInitialized.targetId == 55

        source._componentName = 123
        assert self.operatingSystemInitialized.set_target_from_component(source) == False

        self.operatingSystemInitialized.lock()
        assert self.operatingSystemInitialized.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemInitialized.update({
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
        assert self.operatingSystemInitialized.targetOperatingSystemRelease == "12"
        assert self.operatingSystemInitialized.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemInitialized.targetComponentName == "new component"
        assert self.operatingSystemInitialized.targetComponentType == "soundCard"
        assert self.operatingSystemInitialized.targetSystemId == 8
        assert self.operatingSystemInitialized.targetId == 43
        assert self.operatingSystemInitialized.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemInitialized.targetClassName == "NewTarget"
        assert self.operatingSystemInitialized.targetClassId == 11
        assert self.operatingSystemInitialized.targetClassCode == 257
        assert self.operatingSystemInitialized.description == "updated"

        assert self.operatingSystemInitialized.update({"unknownKey": 1}) == False
        assert self.operatingSystemInitialized.update("not_a_dict") == False
        assert self.operatingSystemInitialized.update({"readOnly": True}) == True
        assert self.operatingSystemInitialized.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemInitialized.to_dict()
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
        assert data["checksum"] == self.operatingSystemInitialized.checksum
        assert "checksum" not in self.operatingSystemInitialized.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemInitialized(readOnly=False)
        assert target.from_dict(self.operatingSystemInitialized.to_dict()) == True
        assert target == self.operatingSystemInitialized

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemInitialized.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemInitialized.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemInitialized)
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
        assert self.operatingSystemInitialized.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemInitialized.uuid == "restored-uuid"
        assert self.operatingSystemInitialized.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemInitialized.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemInitialized.checksum
        assert self.operatingSystemInitialized.restore_identity({}) == False
        assert self.operatingSystemInitialized.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemInitialized.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemInitialized.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemInitialized.clone()
            assert clone.uuid != self.operatingSystemInitialized.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemInitialized.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemInitialized = self.build_operatingSystemInitialized(readOnly=True)
        assert lockedOperatingSystemInitialized.unlock() == True
        assert lockedOperatingSystemInitialized.instanceVersion == 2
        assert lockedOperatingSystemInitialized.unlock() == False
        assert lockedOperatingSystemInitialized.instanceVersion == 2

"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemExpired import *

class Test_operatingSystemExpired_u(unittest.TestCase):
    """
        testing class of the OperatingSystemExpired

            attribute:
                operatingSystemExpired: class to test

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

    def build_operatingSystemExpired(self, readOnly: bool = False):
        return OperatingSystemExpired(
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
            eventType="operatingSystemExpired",
            event="operating system expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemExpired",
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
            self.operatingSystemExpired = self.build_operatingSystemExpired()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemExpired, OperatingSystemExpired)
        assert isinstance(self.operatingSystemExpired, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemExpired, OperatingSystemEvent)
        assert isinstance(self.operatingSystemExpired, SystemComponentExpired)
        assert isinstance(self.operatingSystemExpired, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemExpired, SystemComponentEvent)
        assert isinstance(self.operatingSystemExpired, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemExpired, ClassEvent)
        assert isinstance(self.operatingSystemExpired, Event)
        assert isinstance(self.operatingSystemExpired, MainClass)
        assert isinstance(self.operatingSystemExpired, Exception)

        assert self.operatingSystemExpired.id == 1
        assert self.operatingSystemExpired.targetOperatingSystemRelease == "11"
        assert self.operatingSystemExpired.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemExpired.targetComponentName == "test component"
        assert self.operatingSystemExpired.targetComponentType == "graphicCard"
        assert self.operatingSystemExpired.targetSystemId == 7
        assert self.operatingSystemExpired.targetId == 42
        assert self.operatingSystemExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemExpired.targetClassName == "TestTarget"
        assert self.operatingSystemExpired.targetClassId == 10
        assert self.operatingSystemExpired.targetClassCode == 256
        assert self.operatingSystemExpired.eventType == "operatingSystemExpired"
        assert self.operatingSystemExpired.event == "operating system expired"
        assert self.operatingSystemExpired.classType == "OperatingSystemExpired"
        assert self.operatingSystemExpired.className == "OperatingSystemExpired"
        assert self.operatingSystemExpired.isConform == True

    def test_creation(self):
        defaultOperatingSystemExpired = OperatingSystemExpired()
        assert defaultOperatingSystemExpired.id == 0
        assert defaultOperatingSystemExpired.readOnly == True
        assert defaultOperatingSystemExpired.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemExpired.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemExpired.targetComponentName == ""
        assert defaultOperatingSystemExpired.targetComponentType == ""
        assert defaultOperatingSystemExpired.targetSystemId == 0
        assert defaultOperatingSystemExpired.targetId == 0
        assert defaultOperatingSystemExpired.targetClassUuid == ""
        assert defaultOperatingSystemExpired.targetClassName == ""
        assert defaultOperatingSystemExpired.targetClassId == 0
        assert defaultOperatingSystemExpired.targetClassCode == 0
        assert defaultOperatingSystemExpired.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemExpired.event == "operating system expired"
        assert defaultOperatingSystemExpired.eventCode == 0
        assert defaultOperatingSystemExpired.eventLevel == 0
        assert defaultOperatingSystemExpired.classType == "OperatingSystemExpired"
        assert defaultOperatingSystemExpired.className == "OperatingSystemExpired"
        assert defaultOperatingSystemExpired.isConform == True

        with self.assertRaises(OperatingSystemExpired):
            raise defaultOperatingSystemExpired
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemExpired
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemExpired
        with self.assertRaises(SystemComponentExpired):
            raise defaultOperatingSystemExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemExpired
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemExpired
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemExpired
        with self.assertRaises(Event):
            raise defaultOperatingSystemExpired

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
                OperatingSystemExpired(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemExpired.to_dict()
        createdOperatingSystemExpired = OperatingSystemExpired.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemExpired, OperatingSystemExpired)
        assert createdOperatingSystemExpired == self.operatingSystemExpired
        assert createdOperatingSystemExpired.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExpired.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemExpired = OperatingSystemExpired.__init_from_json__(self.operatingSystemExpired.to_json())
        assert isinstance(createdOperatingSystemExpired, OperatingSystemExpired)
        assert createdOperatingSystemExpired == self.operatingSystemExpired

        with self.assertRaises(TypeError):
            OperatingSystemExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExpired.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemExpired = OperatingSystemExpired.__init_from_bytes__(self.operatingSystemExpired.to_bytes())
        assert isinstance(createdOperatingSystemExpired, OperatingSystemExpired)
        assert createdOperatingSystemExpired == self.operatingSystemExpired

        with self.assertRaises(TypeError):
            OperatingSystemExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExpired.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemExpired, attributeName, newValue)
            assert getattr(self.operatingSystemExpired, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemExpired, attributeName, badValue)
            assert getattr(self.operatingSystemExpired, attributeName) == newValue

            self.operatingSystemExpired.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemExpired, attributeName, newValue)
            self.operatingSystemExpired.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemExpired.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemExpired, attributeName)
            setattr(self.operatingSystemExpired, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemExpired, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemExpired.check_attributes_conformity() == False
            assert self.operatingSystemExpired.isConform == False
            assert str(self.operatingSystemExpired) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemExpired, f"_{attributeName}", value)
            assert getattr(self.operatingSystemExpired, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemExpired.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemExpired.set_target_from_instance(source) == True
        assert self.operatingSystemExpired.targetId == 55
        assert self.operatingSystemExpired.targetClassUuid == source.uuid
        assert self.operatingSystemExpired.targetClassName == source.className
        assert self.operatingSystemExpired.targetClassId == 12
        assert self.operatingSystemExpired.targetClassCode == 0x120
        assert self.operatingSystemExpired.targetComponentName == source.componentName
        assert self.operatingSystemExpired.targetComponentType == source.componentType
        assert self.operatingSystemExpired.targetSystemId == source.systemId
        assert self.operatingSystemExpired.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExpired.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemExpired.set_target_from_instance(badSource) == False
        assert self.operatingSystemExpired.targetId == 55

        source._componentName = 123
        assert self.operatingSystemExpired.set_target_from_instance(source) == False

        self.operatingSystemExpired.lock()
        assert self.operatingSystemExpired.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemExpired.set_target_from_component(source) == True
        assert self.operatingSystemExpired.targetId == 55
        assert self.operatingSystemExpired.targetClassUuid == source.uuid
        assert self.operatingSystemExpired.targetClassName == source.className
        assert self.operatingSystemExpired.targetClassId == 12
        assert self.operatingSystemExpired.targetClassCode == 0x120
        assert self.operatingSystemExpired.targetComponentName == source.componentName
        assert self.operatingSystemExpired.targetComponentType == source.componentType
        assert self.operatingSystemExpired.targetSystemId == source.systemId
        assert self.operatingSystemExpired.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExpired.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemExpired.set_target_from_component(badSource) == False
        assert self.operatingSystemExpired.targetId == 55

        source._componentName = 123
        assert self.operatingSystemExpired.set_target_from_component(source) == False

        self.operatingSystemExpired.lock()
        assert self.operatingSystemExpired.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemExpired.update({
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
        assert self.operatingSystemExpired.targetOperatingSystemRelease == "12"
        assert self.operatingSystemExpired.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemExpired.targetComponentName == "new component"
        assert self.operatingSystemExpired.targetComponentType == "soundCard"
        assert self.operatingSystemExpired.targetSystemId == 8
        assert self.operatingSystemExpired.targetId == 43
        assert self.operatingSystemExpired.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemExpired.targetClassName == "NewTarget"
        assert self.operatingSystemExpired.targetClassId == 11
        assert self.operatingSystemExpired.targetClassCode == 257
        assert self.operatingSystemExpired.description == "updated"

        assert self.operatingSystemExpired.update({"unknownKey": 1}) == False
        assert self.operatingSystemExpired.update("not_a_dict") == False
        assert self.operatingSystemExpired.update({"readOnly": True}) == True
        assert self.operatingSystemExpired.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemExpired.to_dict()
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
        assert data["checksum"] == self.operatingSystemExpired.checksum
        assert "checksum" not in self.operatingSystemExpired.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemExpired(readOnly=False)
        assert target.from_dict(self.operatingSystemExpired.to_dict()) == True
        assert target == self.operatingSystemExpired

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemExpired.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemExpired.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemExpired)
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
        assert self.operatingSystemExpired.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemExpired.uuid == "restored-uuid"
        assert self.operatingSystemExpired.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemExpired.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemExpired.checksum
        assert self.operatingSystemExpired.restore_identity({}) == False
        assert self.operatingSystemExpired.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemExpired.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemExpired.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemExpired.clone()
            assert clone.uuid != self.operatingSystemExpired.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemExpired.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemExpired = self.build_operatingSystemExpired(readOnly=True)
        assert lockedOperatingSystemExpired.unlock() == True
        assert lockedOperatingSystemExpired.instanceVersion == 2
        assert lockedOperatingSystemExpired.unlock() == False
        assert lockedOperatingSystemExpired.instanceVersion == 2

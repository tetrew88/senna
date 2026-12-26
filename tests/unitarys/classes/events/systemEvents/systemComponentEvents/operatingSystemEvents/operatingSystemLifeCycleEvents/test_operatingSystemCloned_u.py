"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCloned import *

class Test_operatingSystemCloned_u(unittest.TestCase):
    """
        testing class of the OperatingSystemCloned

            attribute:
                operatingSystemCloned: class to test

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
                set_clone_from_instance
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_operatingSystemCloned(self, readOnly: bool = False):
        return OperatingSystemCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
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
            eventType="operatingSystemCloned",
            event="operating system cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemCloned",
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
            self.operatingSystemCloned = self.build_operatingSystemCloned()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemCloned, OperatingSystemCloned)
        assert isinstance(self.operatingSystemCloned, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemCloned, OperatingSystemEvent)
        assert isinstance(self.operatingSystemCloned, SystemComponentCloned)
        assert isinstance(self.operatingSystemCloned, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemCloned, SystemComponentEvent)
        assert isinstance(self.operatingSystemCloned, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemCloned, ClassEvent)
        assert isinstance(self.operatingSystemCloned, Event)
        assert isinstance(self.operatingSystemCloned, MainClass)
        assert isinstance(self.operatingSystemCloned, Exception)

        assert self.operatingSystemCloned.id == 1
        assert self.operatingSystemCloned.cloneId == 60
        assert self.operatingSystemCloned.cloneUuid == "test-clone-uuid"
        assert self.operatingSystemCloned.targetOperatingSystemRelease == "11"
        assert self.operatingSystemCloned.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemCloned.targetComponentName == "test component"
        assert self.operatingSystemCloned.targetComponentType == "graphicCard"
        assert self.operatingSystemCloned.targetSystemId == 7
        assert self.operatingSystemCloned.targetId == 42
        assert self.operatingSystemCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemCloned.targetClassName == "TestTarget"
        assert self.operatingSystemCloned.targetClassId == 10
        assert self.operatingSystemCloned.targetClassCode == 256
        assert self.operatingSystemCloned.eventType == "operatingSystemCloned"
        assert self.operatingSystemCloned.event == "operating system cloned"
        assert self.operatingSystemCloned.classType == "OperatingSystemCloned"
        assert self.operatingSystemCloned.className == "OperatingSystemCloned"
        assert self.operatingSystemCloned.isConform == True

    def test_creation(self):
        defaultOperatingSystemCloned = OperatingSystemCloned()
        assert defaultOperatingSystemCloned.id == 0
        assert defaultOperatingSystemCloned.readOnly == True
        assert defaultOperatingSystemCloned.cloneId == 0
        assert defaultOperatingSystemCloned.cloneUuid == ""
        assert defaultOperatingSystemCloned.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemCloned.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemCloned.targetComponentName == ""
        assert defaultOperatingSystemCloned.targetComponentType == ""
        assert defaultOperatingSystemCloned.targetSystemId == 0
        assert defaultOperatingSystemCloned.targetId == 0
        assert defaultOperatingSystemCloned.targetClassUuid == ""
        assert defaultOperatingSystemCloned.targetClassName == ""
        assert defaultOperatingSystemCloned.targetClassId == 0
        assert defaultOperatingSystemCloned.targetClassCode == 0
        assert defaultOperatingSystemCloned.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemCloned.event == "operating system cloned"
        assert defaultOperatingSystemCloned.eventCode == 0
        assert defaultOperatingSystemCloned.eventLevel == 0
        assert defaultOperatingSystemCloned.classType == "OperatingSystemCloned"
        assert defaultOperatingSystemCloned.className == "OperatingSystemCloned"
        assert defaultOperatingSystemCloned.isConform == True

        with self.assertRaises(OperatingSystemCloned):
            raise defaultOperatingSystemCloned
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemCloned
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemCloned
        with self.assertRaises(SystemComponentCloned):
            raise defaultOperatingSystemCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemCloned
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemCloned
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemCloned
        with self.assertRaises(Event):
            raise defaultOperatingSystemCloned

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
                OperatingSystemCloned(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemCloned.to_dict()
        createdOperatingSystemCloned = OperatingSystemCloned.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemCloned, OperatingSystemCloned)
        assert createdOperatingSystemCloned == self.operatingSystemCloned
        assert createdOperatingSystemCloned.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemCloned.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemCloned = OperatingSystemCloned.__init_from_json__(self.operatingSystemCloned.to_json())
        assert isinstance(createdOperatingSystemCloned, OperatingSystemCloned)
        assert createdOperatingSystemCloned == self.operatingSystemCloned

        with self.assertRaises(TypeError):
            OperatingSystemCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemCloned.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemCloned = OperatingSystemCloned.__init_from_bytes__(self.operatingSystemCloned.to_bytes())
        assert isinstance(createdOperatingSystemCloned, OperatingSystemCloned)
        assert createdOperatingSystemCloned == self.operatingSystemCloned

        with self.assertRaises(TypeError):
            OperatingSystemCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemCloned.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("cloneId", 61, "bad_int"),
            ("cloneUuid", "new-clone-uuid", 123),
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
            setattr(self.operatingSystemCloned, attributeName, newValue)
            assert getattr(self.operatingSystemCloned, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemCloned, attributeName, badValue)
            assert getattr(self.operatingSystemCloned, attributeName) == newValue

            self.operatingSystemCloned.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemCloned, attributeName, newValue)
            self.operatingSystemCloned.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemCloned.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
            value = getattr(self.operatingSystemCloned, attributeName)
            setattr(self.operatingSystemCloned, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemCloned, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemCloned.check_attributes_conformity() == False
            assert self.operatingSystemCloned.isConform == False
            assert str(self.operatingSystemCloned) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemCloned, f"_{attributeName}", value)
            assert getattr(self.operatingSystemCloned, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemCloned.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemCloned.set_target_from_instance(source) == True
        assert self.operatingSystemCloned.targetId == 55
        assert self.operatingSystemCloned.targetClassUuid == source.uuid
        assert self.operatingSystemCloned.targetClassName == source.className
        assert self.operatingSystemCloned.targetClassId == 12
        assert self.operatingSystemCloned.targetClassCode == 0x120
        assert self.operatingSystemCloned.targetComponentName == source.componentName
        assert self.operatingSystemCloned.targetComponentType == source.componentType
        assert self.operatingSystemCloned.targetSystemId == source.systemId
        assert self.operatingSystemCloned.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemCloned.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemCloned.set_target_from_instance(badSource) == False
        assert self.operatingSystemCloned.targetId == 55

        source._componentName = 123
        assert self.operatingSystemCloned.set_target_from_instance(source) == False

        self.operatingSystemCloned.lock()
        assert self.operatingSystemCloned.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemCloned.set_target_from_component(source) == True
        assert self.operatingSystemCloned.targetId == 55
        assert self.operatingSystemCloned.targetClassUuid == source.uuid
        assert self.operatingSystemCloned.targetClassName == source.className
        assert self.operatingSystemCloned.targetClassId == 12
        assert self.operatingSystemCloned.targetClassCode == 0x120
        assert self.operatingSystemCloned.targetComponentName == source.componentName
        assert self.operatingSystemCloned.targetComponentType == source.componentType
        assert self.operatingSystemCloned.targetSystemId == source.systemId
        assert self.operatingSystemCloned.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemCloned.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemCloned.set_target_from_component(badSource) == False
        assert self.operatingSystemCloned.targetId == 55

        source._componentName = 123
        assert self.operatingSystemCloned.set_target_from_component(source) == False

        self.operatingSystemCloned.lock()
        assert self.operatingSystemCloned.set_target_from_component(self.build_source()) == False

    def test_set_clone_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemCloned.set_clone_from_instance(source) == True
        assert self.operatingSystemCloned.cloneId == 55
        assert self.operatingSystemCloned.cloneUuid == source.uuid
        assert self.operatingSystemCloned.set_clone_from_instance(SystemComponent()) == False

        source._componentName = 123
        assert self.operatingSystemCloned.set_clone_from_instance(source) == False

        self.operatingSystemCloned.lock()
        assert self.operatingSystemCloned.set_clone_from_instance(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemCloned.update({
            "cloneId": 61,
            "cloneUuid": "new-clone-uuid",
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
        assert self.operatingSystemCloned.cloneId == 61
        assert self.operatingSystemCloned.cloneUuid == "new-clone-uuid"
        assert self.operatingSystemCloned.targetOperatingSystemRelease == "12"
        assert self.operatingSystemCloned.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemCloned.targetComponentName == "new component"
        assert self.operatingSystemCloned.targetComponentType == "soundCard"
        assert self.operatingSystemCloned.targetSystemId == 8
        assert self.operatingSystemCloned.targetId == 43
        assert self.operatingSystemCloned.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemCloned.targetClassName == "NewTarget"
        assert self.operatingSystemCloned.targetClassId == 11
        assert self.operatingSystemCloned.targetClassCode == 257
        assert self.operatingSystemCloned.description == "updated"

        assert self.operatingSystemCloned.update({"unknownKey": 1}) == False
        assert self.operatingSystemCloned.update("not_a_dict") == False
        assert self.operatingSystemCloned.update({"readOnly": True}) == True
        assert self.operatingSystemCloned.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemCloned.to_dict()
        assert data["cloneId"] == 60
        assert data["cloneUuid"] == "test-clone-uuid"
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
        assert data["checksum"] == self.operatingSystemCloned.checksum
        assert "checksum" not in self.operatingSystemCloned.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemCloned(readOnly=False)
        assert target.from_dict(self.operatingSystemCloned.to_dict()) == True
        assert target == self.operatingSystemCloned

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemCloned.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemCloned.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemCloned)
        assert "cloneId: 60" in text
        assert "cloneUuid: test-clone-uuid" in text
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
        assert self.operatingSystemCloned.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemCloned.uuid == "restored-uuid"
        assert self.operatingSystemCloned.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemCloned.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemCloned.checksum
        assert self.operatingSystemCloned.restore_identity({}) == False
        assert self.operatingSystemCloned.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemCloned.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemCloned.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemCloned.clone()
            assert clone.uuid != self.operatingSystemCloned.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemCloned.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemCloned = self.build_operatingSystemCloned(readOnly=True)
        assert lockedOperatingSystemCloned.unlock() == True
        assert lockedOperatingSystemCloned.instanceVersion == 2
        assert lockedOperatingSystemCloned.unlock() == False
        assert lockedOperatingSystemCloned.instanceVersion == 2

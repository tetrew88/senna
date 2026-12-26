"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedRefreshOperatingSystem import *

class Test_failedRefreshOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedRefreshOperatingSystem

            attribute:
                failedRefreshOperatingSystem: class to test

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

    def build_failedRefreshOperatingSystem(self, readOnly: bool = False):
        return FailedRefreshOperatingSystem(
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
            eventType="failedRefreshOperatingSystem",
            event="failed refresh operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRefreshOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRefreshOperatingSystem",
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
            self.failedRefreshOperatingSystem = self.build_failedRefreshOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRefreshOperatingSystem, FailedRefreshOperatingSystem)
        assert isinstance(self.failedRefreshOperatingSystem, OperatingSystemLifeCycleError)
        assert isinstance(self.failedRefreshOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedRefreshOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedRefreshOperatingSystem, FailedRefreshSystemComponent)
        assert isinstance(self.failedRefreshOperatingSystem, SystemComponentLifeCycleError)
        assert isinstance(self.failedRefreshOperatingSystem, SystemComponentError)
        assert isinstance(self.failedRefreshOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedRefreshOperatingSystem, ClassLifeCycleError)
        assert isinstance(self.failedRefreshOperatingSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedRefreshOperatingSystem, ClassError)
        assert isinstance(self.failedRefreshOperatingSystem, ClassEvent)
        assert isinstance(self.failedRefreshOperatingSystem, Error)
        assert isinstance(self.failedRefreshOperatingSystem, Event)
        assert isinstance(self.failedRefreshOperatingSystem, MainClass)
        assert isinstance(self.failedRefreshOperatingSystem, Exception)

        assert self.failedRefreshOperatingSystem.id == 1
        assert self.failedRefreshOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedRefreshOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedRefreshOperatingSystem.targetComponentName == "test component"
        assert self.failedRefreshOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedRefreshOperatingSystem.targetSystemId == 7
        assert self.failedRefreshOperatingSystem.targetId == 42
        assert self.failedRefreshOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRefreshOperatingSystem.targetClassName == "TestTarget"
        assert self.failedRefreshOperatingSystem.targetClassId == 10
        assert self.failedRefreshOperatingSystem.targetClassCode == 256
        assert self.failedRefreshOperatingSystem.eventType == "failedRefreshOperatingSystem"
        assert self.failedRefreshOperatingSystem.event == "failed refresh operating system"
        assert self.failedRefreshOperatingSystem.classType == "FailedRefreshOperatingSystem"
        assert self.failedRefreshOperatingSystem.className == "FailedRefreshOperatingSystem"
        assert self.failedRefreshOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedRefreshOperatingSystem = FailedRefreshOperatingSystem()
        assert defaultFailedRefreshOperatingSystem.id == 0
        assert defaultFailedRefreshOperatingSystem.readOnly == True
        assert defaultFailedRefreshOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedRefreshOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedRefreshOperatingSystem.targetComponentName == ""
        assert defaultFailedRefreshOperatingSystem.targetComponentType == ""
        assert defaultFailedRefreshOperatingSystem.targetSystemId == 0
        assert defaultFailedRefreshOperatingSystem.targetId == 0
        assert defaultFailedRefreshOperatingSystem.targetClassUuid == ""
        assert defaultFailedRefreshOperatingSystem.targetClassName == ""
        assert defaultFailedRefreshOperatingSystem.targetClassId == 0
        assert defaultFailedRefreshOperatingSystem.targetClassCode == 0
        assert defaultFailedRefreshOperatingSystem.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedRefreshOperatingSystem.event == "failed refresh operating system"
        assert defaultFailedRefreshOperatingSystem.eventCode == 500
        assert defaultFailedRefreshOperatingSystem.eventLevel == 2
        assert defaultFailedRefreshOperatingSystem.classType == "FailedRefreshOperatingSystem"
        assert defaultFailedRefreshOperatingSystem.className == "FailedRefreshOperatingSystem"
        assert defaultFailedRefreshOperatingSystem.isConform == True

        with self.assertRaises(FailedRefreshOperatingSystem):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(FailedRefreshSystemComponent):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedRefreshOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedRefreshOperatingSystem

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
                FailedRefreshOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRefreshOperatingSystem.to_dict()
        createdFailedRefreshOperatingSystem = FailedRefreshOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedRefreshOperatingSystem, FailedRefreshOperatingSystem)
        assert createdFailedRefreshOperatingSystem == self.failedRefreshOperatingSystem
        assert createdFailedRefreshOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRefreshOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRefreshOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRefreshOperatingSystem = FailedRefreshOperatingSystem.__init_from_json__(self.failedRefreshOperatingSystem.to_json())
        assert isinstance(createdFailedRefreshOperatingSystem, FailedRefreshOperatingSystem)
        assert createdFailedRefreshOperatingSystem == self.failedRefreshOperatingSystem

        with self.assertRaises(TypeError):
            FailedRefreshOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRefreshOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRefreshOperatingSystem = FailedRefreshOperatingSystem.__init_from_bytes__(self.failedRefreshOperatingSystem.to_bytes())
        assert isinstance(createdFailedRefreshOperatingSystem, FailedRefreshOperatingSystem)
        assert createdFailedRefreshOperatingSystem == self.failedRefreshOperatingSystem

        with self.assertRaises(TypeError):
            FailedRefreshOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRefreshOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedRefreshOperatingSystem, attributeName, newValue)
            assert getattr(self.failedRefreshOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRefreshOperatingSystem, attributeName, badValue)
            assert getattr(self.failedRefreshOperatingSystem, attributeName) == newValue

            self.failedRefreshOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRefreshOperatingSystem, attributeName, newValue)
            self.failedRefreshOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRefreshOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedRefreshOperatingSystem, attributeName)
            setattr(self.failedRefreshOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedRefreshOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedRefreshOperatingSystem.check_attributes_conformity() == False
            assert self.failedRefreshOperatingSystem.isConform == False
            assert str(self.failedRefreshOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedRefreshOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedRefreshOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedRefreshOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRefreshOperatingSystem.set_target_from_instance(source) == True
        assert self.failedRefreshOperatingSystem.targetId == 55
        assert self.failedRefreshOperatingSystem.targetClassUuid == source.uuid
        assert self.failedRefreshOperatingSystem.targetClassName == source.className
        assert self.failedRefreshOperatingSystem.targetClassId == 12
        assert self.failedRefreshOperatingSystem.targetClassCode == 0x120
        assert self.failedRefreshOperatingSystem.targetComponentName == source.componentName
        assert self.failedRefreshOperatingSystem.targetComponentType == source.componentType
        assert self.failedRefreshOperatingSystem.targetSystemId == source.systemId
        assert self.failedRefreshOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRefreshOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedRefreshOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedRefreshOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedRefreshOperatingSystem.set_target_from_instance(source) == False

        self.failedRefreshOperatingSystem.lock()
        assert self.failedRefreshOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRefreshOperatingSystem.set_target_from_component(source) == True
        assert self.failedRefreshOperatingSystem.targetId == 55
        assert self.failedRefreshOperatingSystem.targetClassUuid == source.uuid
        assert self.failedRefreshOperatingSystem.targetClassName == source.className
        assert self.failedRefreshOperatingSystem.targetClassId == 12
        assert self.failedRefreshOperatingSystem.targetClassCode == 0x120
        assert self.failedRefreshOperatingSystem.targetComponentName == source.componentName
        assert self.failedRefreshOperatingSystem.targetComponentType == source.componentType
        assert self.failedRefreshOperatingSystem.targetSystemId == source.systemId
        assert self.failedRefreshOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedRefreshOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedRefreshOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedRefreshOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedRefreshOperatingSystem.set_target_from_component(source) == False

        self.failedRefreshOperatingSystem.lock()
        assert self.failedRefreshOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRefreshOperatingSystem.update({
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
        assert self.failedRefreshOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedRefreshOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedRefreshOperatingSystem.targetComponentName == "new component"
        assert self.failedRefreshOperatingSystem.targetComponentType == "soundCard"
        assert self.failedRefreshOperatingSystem.targetSystemId == 8
        assert self.failedRefreshOperatingSystem.targetId == 43
        assert self.failedRefreshOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedRefreshOperatingSystem.targetClassName == "NewTarget"
        assert self.failedRefreshOperatingSystem.targetClassId == 11
        assert self.failedRefreshOperatingSystem.targetClassCode == 257
        assert self.failedRefreshOperatingSystem.description == "updated"

        assert self.failedRefreshOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedRefreshOperatingSystem.update("not_a_dict") == False
        assert self.failedRefreshOperatingSystem.update({"readOnly": True}) == True
        assert self.failedRefreshOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRefreshOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedRefreshOperatingSystem.checksum
        assert "checksum" not in self.failedRefreshOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRefreshOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedRefreshOperatingSystem.to_dict()) == True
        assert target == self.failedRefreshOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRefreshOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRefreshOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRefreshOperatingSystem)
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
        assert self.failedRefreshOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRefreshOperatingSystem.uuid == "restored-uuid"
        assert self.failedRefreshOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRefreshOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRefreshOperatingSystem.checksum
        assert self.failedRefreshOperatingSystem.restore_identity({}) == False
        assert self.failedRefreshOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRefreshOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRefreshOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRefreshOperatingSystem.clone()
            assert clone.uuid != self.failedRefreshOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRefreshOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRefreshOperatingSystem = self.build_failedRefreshOperatingSystem(readOnly=True)
        assert lockedFailedRefreshOperatingSystem.unlock() == True
        assert lockedFailedRefreshOperatingSystem.instanceVersion == 2
        assert lockedFailedRefreshOperatingSystem.unlock() == False
        assert lockedFailedRefreshOperatingSystem.instanceVersion == 2

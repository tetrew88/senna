"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedCreateOperatingSystem import *

class Test_failedCreateOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedCreateOperatingSystem

            attribute:
                failedCreateOperatingSystem: class to test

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

    def build_failedCreateOperatingSystem(self, readOnly: bool = False):
        return FailedCreateOperatingSystem(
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
            eventType="failedCreateOperatingSystem",
            event="failed create operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateOperatingSystem",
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
            self.failedCreateOperatingSystem = self.build_failedCreateOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCreateOperatingSystem, FailedCreateOperatingSystem)
        assert isinstance(self.failedCreateOperatingSystem, OperatingSystemLifeCycleError)
        assert isinstance(self.failedCreateOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedCreateOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedCreateOperatingSystem, FailedCreateSystemComponent)
        assert isinstance(self.failedCreateOperatingSystem, SystemComponentLifeCycleError)
        assert isinstance(self.failedCreateOperatingSystem, SystemComponentError)
        assert isinstance(self.failedCreateOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedCreateOperatingSystem, ClassLifeCycleError)
        assert isinstance(self.failedCreateOperatingSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedCreateOperatingSystem, ClassError)
        assert isinstance(self.failedCreateOperatingSystem, ClassEvent)
        assert isinstance(self.failedCreateOperatingSystem, Error)
        assert isinstance(self.failedCreateOperatingSystem, Event)
        assert isinstance(self.failedCreateOperatingSystem, MainClass)
        assert isinstance(self.failedCreateOperatingSystem, Exception)

        assert self.failedCreateOperatingSystem.id == 1
        assert self.failedCreateOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedCreateOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedCreateOperatingSystem.targetComponentName == "test component"
        assert self.failedCreateOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedCreateOperatingSystem.targetSystemId == 7
        assert self.failedCreateOperatingSystem.targetId == 42
        assert self.failedCreateOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCreateOperatingSystem.targetClassName == "TestTarget"
        assert self.failedCreateOperatingSystem.targetClassId == 10
        assert self.failedCreateOperatingSystem.targetClassCode == 256
        assert self.failedCreateOperatingSystem.eventType == "failedCreateOperatingSystem"
        assert self.failedCreateOperatingSystem.event == "failed create operating system"
        assert self.failedCreateOperatingSystem.classType == "FailedCreateOperatingSystem"
        assert self.failedCreateOperatingSystem.className == "FailedCreateOperatingSystem"
        assert self.failedCreateOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedCreateOperatingSystem = FailedCreateOperatingSystem()
        assert defaultFailedCreateOperatingSystem.id == 0
        assert defaultFailedCreateOperatingSystem.readOnly == True
        assert defaultFailedCreateOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedCreateOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedCreateOperatingSystem.targetComponentName == ""
        assert defaultFailedCreateOperatingSystem.targetComponentType == ""
        assert defaultFailedCreateOperatingSystem.targetSystemId == 0
        assert defaultFailedCreateOperatingSystem.targetId == 0
        assert defaultFailedCreateOperatingSystem.targetClassUuid == ""
        assert defaultFailedCreateOperatingSystem.targetClassName == ""
        assert defaultFailedCreateOperatingSystem.targetClassId == 0
        assert defaultFailedCreateOperatingSystem.targetClassCode == 0
        assert defaultFailedCreateOperatingSystem.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedCreateOperatingSystem.event == "failed create operating system"
        assert defaultFailedCreateOperatingSystem.eventCode == 500
        assert defaultFailedCreateOperatingSystem.eventLevel == 2
        assert defaultFailedCreateOperatingSystem.classType == "FailedCreateOperatingSystem"
        assert defaultFailedCreateOperatingSystem.className == "FailedCreateOperatingSystem"
        assert defaultFailedCreateOperatingSystem.isConform == True

        with self.assertRaises(FailedCreateOperatingSystem):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(FailedCreateSystemComponent):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedCreateOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedCreateOperatingSystem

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
                FailedCreateOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCreateOperatingSystem.to_dict()
        createdFailedCreateOperatingSystem = FailedCreateOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedCreateOperatingSystem, FailedCreateOperatingSystem)
        assert createdFailedCreateOperatingSystem == self.failedCreateOperatingSystem
        assert createdFailedCreateOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCreateOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCreateOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCreateOperatingSystem = FailedCreateOperatingSystem.__init_from_json__(self.failedCreateOperatingSystem.to_json())
        assert isinstance(createdFailedCreateOperatingSystem, FailedCreateOperatingSystem)
        assert createdFailedCreateOperatingSystem == self.failedCreateOperatingSystem

        with self.assertRaises(TypeError):
            FailedCreateOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCreateOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCreateOperatingSystem = FailedCreateOperatingSystem.__init_from_bytes__(self.failedCreateOperatingSystem.to_bytes())
        assert isinstance(createdFailedCreateOperatingSystem, FailedCreateOperatingSystem)
        assert createdFailedCreateOperatingSystem == self.failedCreateOperatingSystem

        with self.assertRaises(TypeError):
            FailedCreateOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCreateOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCreateOperatingSystem, attributeName, newValue)
            assert getattr(self.failedCreateOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCreateOperatingSystem, attributeName, badValue)
            assert getattr(self.failedCreateOperatingSystem, attributeName) == newValue

            self.failedCreateOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCreateOperatingSystem, attributeName, newValue)
            self.failedCreateOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCreateOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedCreateOperatingSystem, attributeName)
            setattr(self.failedCreateOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedCreateOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedCreateOperatingSystem.check_attributes_conformity() == False
            assert self.failedCreateOperatingSystem.isConform == False
            assert str(self.failedCreateOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedCreateOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedCreateOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedCreateOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCreateOperatingSystem.set_target_from_instance(source) == True
        assert self.failedCreateOperatingSystem.targetId == 55
        assert self.failedCreateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedCreateOperatingSystem.targetClassName == source.className
        assert self.failedCreateOperatingSystem.targetClassId == 12
        assert self.failedCreateOperatingSystem.targetClassCode == 0x120
        assert self.failedCreateOperatingSystem.targetComponentName == source.componentName
        assert self.failedCreateOperatingSystem.targetComponentType == source.componentType
        assert self.failedCreateOperatingSystem.targetSystemId == source.systemId
        assert self.failedCreateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCreateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCreateOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedCreateOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedCreateOperatingSystem.set_target_from_instance(source) == False

        self.failedCreateOperatingSystem.lock()
        assert self.failedCreateOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCreateOperatingSystem.set_target_from_component(source) == True
        assert self.failedCreateOperatingSystem.targetId == 55
        assert self.failedCreateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedCreateOperatingSystem.targetClassName == source.className
        assert self.failedCreateOperatingSystem.targetClassId == 12
        assert self.failedCreateOperatingSystem.targetClassCode == 0x120
        assert self.failedCreateOperatingSystem.targetComponentName == source.componentName
        assert self.failedCreateOperatingSystem.targetComponentType == source.componentType
        assert self.failedCreateOperatingSystem.targetSystemId == source.systemId
        assert self.failedCreateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCreateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCreateOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedCreateOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedCreateOperatingSystem.set_target_from_component(source) == False

        self.failedCreateOperatingSystem.lock()
        assert self.failedCreateOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCreateOperatingSystem.update({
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
        assert self.failedCreateOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedCreateOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedCreateOperatingSystem.targetComponentName == "new component"
        assert self.failedCreateOperatingSystem.targetComponentType == "soundCard"
        assert self.failedCreateOperatingSystem.targetSystemId == 8
        assert self.failedCreateOperatingSystem.targetId == 43
        assert self.failedCreateOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedCreateOperatingSystem.targetClassName == "NewTarget"
        assert self.failedCreateOperatingSystem.targetClassId == 11
        assert self.failedCreateOperatingSystem.targetClassCode == 257
        assert self.failedCreateOperatingSystem.description == "updated"

        assert self.failedCreateOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedCreateOperatingSystem.update("not_a_dict") == False
        assert self.failedCreateOperatingSystem.update({"readOnly": True}) == True
        assert self.failedCreateOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCreateOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedCreateOperatingSystem.checksum
        assert "checksum" not in self.failedCreateOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCreateOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedCreateOperatingSystem.to_dict()) == True
        assert target == self.failedCreateOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCreateOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCreateOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCreateOperatingSystem)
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
        assert self.failedCreateOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCreateOperatingSystem.uuid == "restored-uuid"
        assert self.failedCreateOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCreateOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCreateOperatingSystem.checksum
        assert self.failedCreateOperatingSystem.restore_identity({}) == False
        assert self.failedCreateOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCreateOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCreateOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCreateOperatingSystem.clone()
            assert clone.uuid != self.failedCreateOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCreateOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCreateOperatingSystem = self.build_failedCreateOperatingSystem(readOnly=True)
        assert lockedFailedCreateOperatingSystem.unlock() == True
        assert lockedFailedCreateOperatingSystem.instanceVersion == 2
        assert lockedFailedCreateOperatingSystem.unlock() == False
        assert lockedFailedCreateOperatingSystem.instanceVersion == 2

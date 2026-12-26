"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystem import *

class Test_failedUpdateOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystem

            attribute:
                failedUpdateOperatingSystem: class to test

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

    def build_failedUpdateOperatingSystem(self, readOnly: bool = False):
        return FailedUpdateOperatingSystem(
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
            eventType="failedUpdateOperatingSystem",
            event="failed update operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystem",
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
            self.failedUpdateOperatingSystem = self.build_failedUpdateOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateOperatingSystem, FailedUpdateOperatingSystem)
        assert isinstance(self.failedUpdateOperatingSystem, OperatingSystemLifeCycleError)
        assert isinstance(self.failedUpdateOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedUpdateOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedUpdateOperatingSystem, FailedUpdateSystemComponent)
        assert isinstance(self.failedUpdateOperatingSystem, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateOperatingSystem, SystemComponentError)
        assert isinstance(self.failedUpdateOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedUpdateOperatingSystem, ClassLifeCycleError)
        assert isinstance(self.failedUpdateOperatingSystem, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateOperatingSystem, ClassError)
        assert isinstance(self.failedUpdateOperatingSystem, ClassEvent)
        assert isinstance(self.failedUpdateOperatingSystem, Error)
        assert isinstance(self.failedUpdateOperatingSystem, Event)
        assert isinstance(self.failedUpdateOperatingSystem, MainClass)
        assert isinstance(self.failedUpdateOperatingSystem, Exception)

        assert self.failedUpdateOperatingSystem.id == 1
        assert self.failedUpdateOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedUpdateOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUpdateOperatingSystem.targetComponentName == "test component"
        assert self.failedUpdateOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedUpdateOperatingSystem.targetSystemId == 7
        assert self.failedUpdateOperatingSystem.targetId == 42
        assert self.failedUpdateOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateOperatingSystem.targetClassName == "TestTarget"
        assert self.failedUpdateOperatingSystem.targetClassId == 10
        assert self.failedUpdateOperatingSystem.targetClassCode == 256
        assert self.failedUpdateOperatingSystem.eventType == "failedUpdateOperatingSystem"
        assert self.failedUpdateOperatingSystem.event == "failed update operating system"
        assert self.failedUpdateOperatingSystem.classType == "FailedUpdateOperatingSystem"
        assert self.failedUpdateOperatingSystem.className == "FailedUpdateOperatingSystem"
        assert self.failedUpdateOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedUpdateOperatingSystem = FailedUpdateOperatingSystem()
        assert defaultFailedUpdateOperatingSystem.id == 0
        assert defaultFailedUpdateOperatingSystem.readOnly == True
        assert defaultFailedUpdateOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedUpdateOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedUpdateOperatingSystem.targetComponentName == ""
        assert defaultFailedUpdateOperatingSystem.targetComponentType == ""
        assert defaultFailedUpdateOperatingSystem.targetSystemId == 0
        assert defaultFailedUpdateOperatingSystem.targetId == 0
        assert defaultFailedUpdateOperatingSystem.targetClassUuid == ""
        assert defaultFailedUpdateOperatingSystem.targetClassName == ""
        assert defaultFailedUpdateOperatingSystem.targetClassId == 0
        assert defaultFailedUpdateOperatingSystem.targetClassCode == 0
        assert defaultFailedUpdateOperatingSystem.eventType == "operatingSystemLifeCycleError"
        assert defaultFailedUpdateOperatingSystem.event == "failed update operating system"
        assert defaultFailedUpdateOperatingSystem.eventCode == 500
        assert defaultFailedUpdateOperatingSystem.eventLevel == 2
        assert defaultFailedUpdateOperatingSystem.classType == "FailedUpdateOperatingSystem"
        assert defaultFailedUpdateOperatingSystem.className == "FailedUpdateOperatingSystem"
        assert defaultFailedUpdateOperatingSystem.isConform == True

        with self.assertRaises(FailedUpdateOperatingSystem):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(FailedUpdateSystemComponent):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedUpdateOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedUpdateOperatingSystem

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
                FailedUpdateOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateOperatingSystem.to_dict()
        createdFailedUpdateOperatingSystem = FailedUpdateOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateOperatingSystem, FailedUpdateOperatingSystem)
        assert createdFailedUpdateOperatingSystem == self.failedUpdateOperatingSystem
        assert createdFailedUpdateOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateOperatingSystem = FailedUpdateOperatingSystem.__init_from_json__(self.failedUpdateOperatingSystem.to_json())
        assert isinstance(createdFailedUpdateOperatingSystem, FailedUpdateOperatingSystem)
        assert createdFailedUpdateOperatingSystem == self.failedUpdateOperatingSystem

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateOperatingSystem = FailedUpdateOperatingSystem.__init_from_bytes__(self.failedUpdateOperatingSystem.to_bytes())
        assert isinstance(createdFailedUpdateOperatingSystem, FailedUpdateOperatingSystem)
        assert createdFailedUpdateOperatingSystem == self.failedUpdateOperatingSystem

        with self.assertRaises(TypeError):
            FailedUpdateOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateOperatingSystem, attributeName, newValue)
            assert getattr(self.failedUpdateOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateOperatingSystem, attributeName, badValue)
            assert getattr(self.failedUpdateOperatingSystem, attributeName) == newValue

            self.failedUpdateOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystem, attributeName, newValue)
            self.failedUpdateOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateOperatingSystem, attributeName)
            setattr(self.failedUpdateOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateOperatingSystem.check_attributes_conformity() == False
            assert self.failedUpdateOperatingSystem.isConform == False
            assert str(self.failedUpdateOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedUpdateOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystem.set_target_from_instance(source) == True
        assert self.failedUpdateOperatingSystem.targetId == 55
        assert self.failedUpdateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystem.targetClassName == source.className
        assert self.failedUpdateOperatingSystem.targetClassId == 12
        assert self.failedUpdateOperatingSystem.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystem.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystem.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystem.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedUpdateOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystem.set_target_from_instance(source) == False

        self.failedUpdateOperatingSystem.lock()
        assert self.failedUpdateOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateOperatingSystem.set_target_from_component(source) == True
        assert self.failedUpdateOperatingSystem.targetId == 55
        assert self.failedUpdateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUpdateOperatingSystem.targetClassName == source.className
        assert self.failedUpdateOperatingSystem.targetClassId == 12
        assert self.failedUpdateOperatingSystem.targetClassCode == 0x120
        assert self.failedUpdateOperatingSystem.targetComponentName == source.componentName
        assert self.failedUpdateOperatingSystem.targetComponentType == source.componentType
        assert self.failedUpdateOperatingSystem.targetSystemId == source.systemId
        assert self.failedUpdateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUpdateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUpdateOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedUpdateOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedUpdateOperatingSystem.set_target_from_component(source) == False

        self.failedUpdateOperatingSystem.lock()
        assert self.failedUpdateOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateOperatingSystem.update({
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
        assert self.failedUpdateOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedUpdateOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUpdateOperatingSystem.targetComponentName == "new component"
        assert self.failedUpdateOperatingSystem.targetComponentType == "soundCard"
        assert self.failedUpdateOperatingSystem.targetSystemId == 8
        assert self.failedUpdateOperatingSystem.targetId == 43
        assert self.failedUpdateOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateOperatingSystem.targetClassName == "NewTarget"
        assert self.failedUpdateOperatingSystem.targetClassId == 11
        assert self.failedUpdateOperatingSystem.targetClassCode == 257
        assert self.failedUpdateOperatingSystem.description == "updated"

        assert self.failedUpdateOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedUpdateOperatingSystem.update("not_a_dict") == False
        assert self.failedUpdateOperatingSystem.update({"readOnly": True}) == True
        assert self.failedUpdateOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedUpdateOperatingSystem.checksum
        assert "checksum" not in self.failedUpdateOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedUpdateOperatingSystem.to_dict()) == True
        assert target == self.failedUpdateOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateOperatingSystem)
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
        assert self.failedUpdateOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateOperatingSystem.uuid == "restored-uuid"
        assert self.failedUpdateOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateOperatingSystem.checksum
        assert self.failedUpdateOperatingSystem.restore_identity({}) == False
        assert self.failedUpdateOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateOperatingSystem.clone()
            assert clone.uuid != self.failedUpdateOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateOperatingSystem = self.build_failedUpdateOperatingSystem(readOnly=True)
        assert lockedFailedUpdateOperatingSystem.unlock() == True
        assert lockedFailedUpdateOperatingSystem.instanceVersion == 2
        assert lockedFailedUpdateOperatingSystem.unlock() == False
        assert lockedFailedUpdateOperatingSystem.instanceVersion == 2

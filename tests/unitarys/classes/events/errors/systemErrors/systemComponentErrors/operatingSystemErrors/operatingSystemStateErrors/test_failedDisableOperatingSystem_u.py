"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedDisableOperatingSystem import *

class Test_failedDisableOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedDisableOperatingSystem

            attribute:
                failedDisableOperatingSystem: class to test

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

    def build_failedDisableOperatingSystem(self, readOnly: bool = False):
        return FailedDisableOperatingSystem(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedDisableOperatingSystem",
            event="failed disable operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableOperatingSystem",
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
            self.failedDisableOperatingSystem = self.build_failedDisableOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDisableOperatingSystem, FailedDisableOperatingSystem)
        assert isinstance(self.failedDisableOperatingSystem, OperatingSystemStateError)
        assert isinstance(self.failedDisableOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedDisableOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedDisableOperatingSystem, FailedDisableSystemComponent)
        assert isinstance(self.failedDisableOperatingSystem, SystemComponentStateError)
        assert isinstance(self.failedDisableOperatingSystem, SystemComponentError)
        assert isinstance(self.failedDisableOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedDisableOperatingSystem, ClassStateError)
        assert isinstance(self.failedDisableOperatingSystem, ClassStateEvent)
        assert isinstance(self.failedDisableOperatingSystem, ClassError)
        assert isinstance(self.failedDisableOperatingSystem, ClassEvent)
        assert isinstance(self.failedDisableOperatingSystem, Error)
        assert isinstance(self.failedDisableOperatingSystem, Event)
        assert isinstance(self.failedDisableOperatingSystem, MainClass)
        assert isinstance(self.failedDisableOperatingSystem, Exception)

        assert self.failedDisableOperatingSystem.id == 1
        assert self.failedDisableOperatingSystem.stateName == "readOnly"
        assert self.failedDisableOperatingSystem.oldState == "False"
        assert self.failedDisableOperatingSystem.newState == "True"
        assert self.failedDisableOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedDisableOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedDisableOperatingSystem.targetComponentName == "test component"
        assert self.failedDisableOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedDisableOperatingSystem.targetSystemId == 7
        assert self.failedDisableOperatingSystem.targetId == 42
        assert self.failedDisableOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDisableOperatingSystem.targetClassName == "TestTarget"
        assert self.failedDisableOperatingSystem.targetClassId == 10
        assert self.failedDisableOperatingSystem.targetClassCode == 256
        assert self.failedDisableOperatingSystem.eventType == "failedDisableOperatingSystem"
        assert self.failedDisableOperatingSystem.event == "failed disable operating system"
        assert self.failedDisableOperatingSystem.classType == "FailedDisableOperatingSystem"
        assert self.failedDisableOperatingSystem.className == "FailedDisableOperatingSystem"
        assert self.failedDisableOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedDisableOperatingSystem = FailedDisableOperatingSystem()
        assert defaultFailedDisableOperatingSystem.id == 0
        assert defaultFailedDisableOperatingSystem.readOnly == True
        assert defaultFailedDisableOperatingSystem.stateName == "isActive"
        assert defaultFailedDisableOperatingSystem.oldState == "True"
        assert defaultFailedDisableOperatingSystem.newState == "False"
        assert defaultFailedDisableOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedDisableOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedDisableOperatingSystem.targetComponentName == ""
        assert defaultFailedDisableOperatingSystem.targetComponentType == ""
        assert defaultFailedDisableOperatingSystem.targetSystemId == 0
        assert defaultFailedDisableOperatingSystem.targetId == 0
        assert defaultFailedDisableOperatingSystem.targetClassUuid == ""
        assert defaultFailedDisableOperatingSystem.targetClassName == ""
        assert defaultFailedDisableOperatingSystem.targetClassId == 0
        assert defaultFailedDisableOperatingSystem.targetClassCode == 0
        assert defaultFailedDisableOperatingSystem.eventType == "operatingSystemStateError"
        assert defaultFailedDisableOperatingSystem.event == "failed disable operating system"
        assert defaultFailedDisableOperatingSystem.eventCode == 500
        assert defaultFailedDisableOperatingSystem.eventLevel == 2
        assert defaultFailedDisableOperatingSystem.classType == "FailedDisableOperatingSystem"
        assert defaultFailedDisableOperatingSystem.className == "FailedDisableOperatingSystem"
        assert defaultFailedDisableOperatingSystem.isConform == True

        with self.assertRaises(FailedDisableOperatingSystem):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(FailedDisableSystemComponent):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedDisableOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedDisableOperatingSystem

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                FailedDisableOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDisableOperatingSystem.to_dict()
        createdFailedDisableOperatingSystem = FailedDisableOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedDisableOperatingSystem, FailedDisableOperatingSystem)
        assert createdFailedDisableOperatingSystem == self.failedDisableOperatingSystem
        assert createdFailedDisableOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDisableOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDisableOperatingSystem = FailedDisableOperatingSystem.__init_from_json__(self.failedDisableOperatingSystem.to_json())
        assert isinstance(createdFailedDisableOperatingSystem, FailedDisableOperatingSystem)
        assert createdFailedDisableOperatingSystem == self.failedDisableOperatingSystem

        with self.assertRaises(TypeError):
            FailedDisableOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDisableOperatingSystem = FailedDisableOperatingSystem.__init_from_bytes__(self.failedDisableOperatingSystem.to_bytes())
        assert isinstance(createdFailedDisableOperatingSystem, FailedDisableOperatingSystem)
        assert createdFailedDisableOperatingSystem == self.failedDisableOperatingSystem

        with self.assertRaises(TypeError):
            FailedDisableOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.failedDisableOperatingSystem, attributeName, newValue)
            assert getattr(self.failedDisableOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableOperatingSystem, attributeName, badValue)
            assert getattr(self.failedDisableOperatingSystem, attributeName) == newValue

            self.failedDisableOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDisableOperatingSystem, attributeName, newValue)
            self.failedDisableOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDisableOperatingSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.failedDisableOperatingSystem, attributeName)
            setattr(self.failedDisableOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedDisableOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedDisableOperatingSystem.check_attributes_conformity() == False
            assert self.failedDisableOperatingSystem.isConform == False
            assert str(self.failedDisableOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedDisableOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedDisableOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedDisableOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDisableOperatingSystem.set_target_from_instance(source) == True
        assert self.failedDisableOperatingSystem.targetId == 55
        assert self.failedDisableOperatingSystem.targetClassUuid == source.uuid
        assert self.failedDisableOperatingSystem.targetClassName == source.className
        assert self.failedDisableOperatingSystem.targetClassId == 12
        assert self.failedDisableOperatingSystem.targetClassCode == 0x120
        assert self.failedDisableOperatingSystem.targetComponentName == source.componentName
        assert self.failedDisableOperatingSystem.targetComponentType == source.componentType
        assert self.failedDisableOperatingSystem.targetSystemId == source.systemId
        assert self.failedDisableOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedDisableOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedDisableOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedDisableOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedDisableOperatingSystem.set_target_from_instance(source) == False

        self.failedDisableOperatingSystem.lock()
        assert self.failedDisableOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDisableOperatingSystem.set_target_from_component(source) == True
        assert self.failedDisableOperatingSystem.targetId == 55
        assert self.failedDisableOperatingSystem.targetClassUuid == source.uuid
        assert self.failedDisableOperatingSystem.targetClassName == source.className
        assert self.failedDisableOperatingSystem.targetClassId == 12
        assert self.failedDisableOperatingSystem.targetClassCode == 0x120
        assert self.failedDisableOperatingSystem.targetComponentName == source.componentName
        assert self.failedDisableOperatingSystem.targetComponentType == source.componentType
        assert self.failedDisableOperatingSystem.targetSystemId == source.systemId
        assert self.failedDisableOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedDisableOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedDisableOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedDisableOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedDisableOperatingSystem.set_target_from_component(source) == False

        self.failedDisableOperatingSystem.lock()
        assert self.failedDisableOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDisableOperatingSystem.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.failedDisableOperatingSystem.stateName == "isActive"
        assert self.failedDisableOperatingSystem.oldState == "old"
        assert self.failedDisableOperatingSystem.newState == "new"
        assert self.failedDisableOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedDisableOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedDisableOperatingSystem.targetComponentName == "new component"
        assert self.failedDisableOperatingSystem.targetComponentType == "soundCard"
        assert self.failedDisableOperatingSystem.targetSystemId == 8
        assert self.failedDisableOperatingSystem.targetId == 43
        assert self.failedDisableOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedDisableOperatingSystem.targetClassName == "NewTarget"
        assert self.failedDisableOperatingSystem.targetClassId == 11
        assert self.failedDisableOperatingSystem.targetClassCode == 257
        assert self.failedDisableOperatingSystem.description == "updated"

        assert self.failedDisableOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedDisableOperatingSystem.update("not_a_dict") == False
        assert self.failedDisableOperatingSystem.update({"readOnly": True}) == True
        assert self.failedDisableOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDisableOperatingSystem.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.failedDisableOperatingSystem.checksum
        assert "checksum" not in self.failedDisableOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDisableOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedDisableOperatingSystem.to_dict()) == True
        assert target == self.failedDisableOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDisableOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDisableOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDisableOperatingSystem)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.failedDisableOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDisableOperatingSystem.uuid == "restored-uuid"
        assert self.failedDisableOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDisableOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDisableOperatingSystem.checksum
        assert self.failedDisableOperatingSystem.restore_identity({}) == False
        assert self.failedDisableOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDisableOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDisableOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDisableOperatingSystem.clone()
            assert clone.uuid != self.failedDisableOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDisableOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDisableOperatingSystem = self.build_failedDisableOperatingSystem(readOnly=True)
        assert lockedFailedDisableOperatingSystem.unlock() == True
        assert lockedFailedDisableOperatingSystem.instanceVersion == 2
        assert lockedFailedDisableOperatingSystem.unlock() == False
        assert lockedFailedDisableOperatingSystem.instanceVersion == 2

"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedUnlockOperatingSystem import *

class Test_failedUnlockOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedUnlockOperatingSystem

            attribute:
                failedUnlockOperatingSystem: class to test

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

    def build_failedUnlockOperatingSystem(self, readOnly: bool = False):
        return FailedUnlockOperatingSystem(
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
            eventType="failedUnlockOperatingSystem",
            event="failed unlock operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockOperatingSystem",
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
            self.failedUnlockOperatingSystem = self.build_failedUnlockOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnlockOperatingSystem, FailedUnlockOperatingSystem)
        assert isinstance(self.failedUnlockOperatingSystem, OperatingSystemStateError)
        assert isinstance(self.failedUnlockOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedUnlockOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedUnlockOperatingSystem, FailedUnlockSystemComponent)
        assert isinstance(self.failedUnlockOperatingSystem, SystemComponentStateError)
        assert isinstance(self.failedUnlockOperatingSystem, SystemComponentError)
        assert isinstance(self.failedUnlockOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedUnlockOperatingSystem, ClassStateError)
        assert isinstance(self.failedUnlockOperatingSystem, ClassStateEvent)
        assert isinstance(self.failedUnlockOperatingSystem, ClassError)
        assert isinstance(self.failedUnlockOperatingSystem, ClassEvent)
        assert isinstance(self.failedUnlockOperatingSystem, Error)
        assert isinstance(self.failedUnlockOperatingSystem, Event)
        assert isinstance(self.failedUnlockOperatingSystem, MainClass)
        assert isinstance(self.failedUnlockOperatingSystem, Exception)

        assert self.failedUnlockOperatingSystem.id == 1
        assert self.failedUnlockOperatingSystem.stateName == "readOnly"
        assert self.failedUnlockOperatingSystem.oldState == "False"
        assert self.failedUnlockOperatingSystem.newState == "True"
        assert self.failedUnlockOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedUnlockOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedUnlockOperatingSystem.targetComponentName == "test component"
        assert self.failedUnlockOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedUnlockOperatingSystem.targetSystemId == 7
        assert self.failedUnlockOperatingSystem.targetId == 42
        assert self.failedUnlockOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnlockOperatingSystem.targetClassName == "TestTarget"
        assert self.failedUnlockOperatingSystem.targetClassId == 10
        assert self.failedUnlockOperatingSystem.targetClassCode == 256
        assert self.failedUnlockOperatingSystem.eventType == "failedUnlockOperatingSystem"
        assert self.failedUnlockOperatingSystem.event == "failed unlock operating system"
        assert self.failedUnlockOperatingSystem.classType == "FailedUnlockOperatingSystem"
        assert self.failedUnlockOperatingSystem.className == "FailedUnlockOperatingSystem"
        assert self.failedUnlockOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedUnlockOperatingSystem = FailedUnlockOperatingSystem()
        assert defaultFailedUnlockOperatingSystem.id == 0
        assert defaultFailedUnlockOperatingSystem.readOnly == True
        assert defaultFailedUnlockOperatingSystem.stateName == "readOnly"
        assert defaultFailedUnlockOperatingSystem.oldState == "True"
        assert defaultFailedUnlockOperatingSystem.newState == "False"
        assert defaultFailedUnlockOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedUnlockOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedUnlockOperatingSystem.targetComponentName == ""
        assert defaultFailedUnlockOperatingSystem.targetComponentType == ""
        assert defaultFailedUnlockOperatingSystem.targetSystemId == 0
        assert defaultFailedUnlockOperatingSystem.targetId == 0
        assert defaultFailedUnlockOperatingSystem.targetClassUuid == ""
        assert defaultFailedUnlockOperatingSystem.targetClassName == ""
        assert defaultFailedUnlockOperatingSystem.targetClassId == 0
        assert defaultFailedUnlockOperatingSystem.targetClassCode == 0
        assert defaultFailedUnlockOperatingSystem.eventType == "operatingSystemStateError"
        assert defaultFailedUnlockOperatingSystem.event == "failed unlock operating system"
        assert defaultFailedUnlockOperatingSystem.eventCode == 500
        assert defaultFailedUnlockOperatingSystem.eventLevel == 2
        assert defaultFailedUnlockOperatingSystem.classType == "FailedUnlockOperatingSystem"
        assert defaultFailedUnlockOperatingSystem.className == "FailedUnlockOperatingSystem"
        assert defaultFailedUnlockOperatingSystem.isConform == True

        with self.assertRaises(FailedUnlockOperatingSystem):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(FailedUnlockSystemComponent):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedUnlockOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedUnlockOperatingSystem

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
                FailedUnlockOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnlockOperatingSystem.to_dict()
        createdFailedUnlockOperatingSystem = FailedUnlockOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnlockOperatingSystem, FailedUnlockOperatingSystem)
        assert createdFailedUnlockOperatingSystem == self.failedUnlockOperatingSystem
        assert createdFailedUnlockOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnlockOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnlockOperatingSystem = FailedUnlockOperatingSystem.__init_from_json__(self.failedUnlockOperatingSystem.to_json())
        assert isinstance(createdFailedUnlockOperatingSystem, FailedUnlockOperatingSystem)
        assert createdFailedUnlockOperatingSystem == self.failedUnlockOperatingSystem

        with self.assertRaises(TypeError):
            FailedUnlockOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnlockOperatingSystem = FailedUnlockOperatingSystem.__init_from_bytes__(self.failedUnlockOperatingSystem.to_bytes())
        assert isinstance(createdFailedUnlockOperatingSystem, FailedUnlockOperatingSystem)
        assert createdFailedUnlockOperatingSystem == self.failedUnlockOperatingSystem

        with self.assertRaises(TypeError):
            FailedUnlockOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnlockOperatingSystem, attributeName, newValue)
            assert getattr(self.failedUnlockOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockOperatingSystem, attributeName, badValue)
            assert getattr(self.failedUnlockOperatingSystem, attributeName) == newValue

            self.failedUnlockOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnlockOperatingSystem, attributeName, newValue)
            self.failedUnlockOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnlockOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedUnlockOperatingSystem, attributeName)
            setattr(self.failedUnlockOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedUnlockOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedUnlockOperatingSystem.check_attributes_conformity() == False
            assert self.failedUnlockOperatingSystem.isConform == False
            assert str(self.failedUnlockOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedUnlockOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedUnlockOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedUnlockOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnlockOperatingSystem.set_target_from_instance(source) == True
        assert self.failedUnlockOperatingSystem.targetId == 55
        assert self.failedUnlockOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUnlockOperatingSystem.targetClassName == source.className
        assert self.failedUnlockOperatingSystem.targetClassId == 12
        assert self.failedUnlockOperatingSystem.targetClassCode == 0x120
        assert self.failedUnlockOperatingSystem.targetComponentName == source.componentName
        assert self.failedUnlockOperatingSystem.targetComponentType == source.componentType
        assert self.failedUnlockOperatingSystem.targetSystemId == source.systemId
        assert self.failedUnlockOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUnlockOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUnlockOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedUnlockOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedUnlockOperatingSystem.set_target_from_instance(source) == False

        self.failedUnlockOperatingSystem.lock()
        assert self.failedUnlockOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnlockOperatingSystem.set_target_from_component(source) == True
        assert self.failedUnlockOperatingSystem.targetId == 55
        assert self.failedUnlockOperatingSystem.targetClassUuid == source.uuid
        assert self.failedUnlockOperatingSystem.targetClassName == source.className
        assert self.failedUnlockOperatingSystem.targetClassId == 12
        assert self.failedUnlockOperatingSystem.targetClassCode == 0x120
        assert self.failedUnlockOperatingSystem.targetComponentName == source.componentName
        assert self.failedUnlockOperatingSystem.targetComponentType == source.componentType
        assert self.failedUnlockOperatingSystem.targetSystemId == source.systemId
        assert self.failedUnlockOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedUnlockOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedUnlockOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedUnlockOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedUnlockOperatingSystem.set_target_from_component(source) == False

        self.failedUnlockOperatingSystem.lock()
        assert self.failedUnlockOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnlockOperatingSystem.update({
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
        assert self.failedUnlockOperatingSystem.stateName == "isActive"
        assert self.failedUnlockOperatingSystem.oldState == "old"
        assert self.failedUnlockOperatingSystem.newState == "new"
        assert self.failedUnlockOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedUnlockOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedUnlockOperatingSystem.targetComponentName == "new component"
        assert self.failedUnlockOperatingSystem.targetComponentType == "soundCard"
        assert self.failedUnlockOperatingSystem.targetSystemId == 8
        assert self.failedUnlockOperatingSystem.targetId == 43
        assert self.failedUnlockOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedUnlockOperatingSystem.targetClassName == "NewTarget"
        assert self.failedUnlockOperatingSystem.targetClassId == 11
        assert self.failedUnlockOperatingSystem.targetClassCode == 257
        assert self.failedUnlockOperatingSystem.description == "updated"

        assert self.failedUnlockOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedUnlockOperatingSystem.update("not_a_dict") == False
        assert self.failedUnlockOperatingSystem.update({"readOnly": True}) == True
        assert self.failedUnlockOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnlockOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedUnlockOperatingSystem.checksum
        assert "checksum" not in self.failedUnlockOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnlockOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedUnlockOperatingSystem.to_dict()) == True
        assert target == self.failedUnlockOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnlockOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnlockOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnlockOperatingSystem)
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
        assert self.failedUnlockOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnlockOperatingSystem.uuid == "restored-uuid"
        assert self.failedUnlockOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnlockOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnlockOperatingSystem.checksum
        assert self.failedUnlockOperatingSystem.restore_identity({}) == False
        assert self.failedUnlockOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnlockOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnlockOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnlockOperatingSystem.clone()
            assert clone.uuid != self.failedUnlockOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnlockOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnlockOperatingSystem = self.build_failedUnlockOperatingSystem(readOnly=True)
        assert lockedFailedUnlockOperatingSystem.unlock() == True
        assert lockedFailedUnlockOperatingSystem.instanceVersion == 2
        assert lockedFailedUnlockOperatingSystem.unlock() == False
        assert lockedFailedUnlockOperatingSystem.instanceVersion == 2

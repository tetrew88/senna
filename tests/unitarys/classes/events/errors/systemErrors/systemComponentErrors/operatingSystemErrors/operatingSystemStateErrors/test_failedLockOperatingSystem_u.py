"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedLockOperatingSystem import *

class Test_failedLockOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedLockOperatingSystem

            attribute:
                failedLockOperatingSystem: class to test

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

    def build_failedLockOperatingSystem(self, readOnly: bool = False):
        return FailedLockOperatingSystem(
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
            eventType="failedLockOperatingSystem",
            event="failed lock operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockOperatingSystem",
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
            self.failedLockOperatingSystem = self.build_failedLockOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLockOperatingSystem, FailedLockOperatingSystem)
        assert isinstance(self.failedLockOperatingSystem, OperatingSystemStateError)
        assert isinstance(self.failedLockOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedLockOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedLockOperatingSystem, FailedLockSystemComponent)
        assert isinstance(self.failedLockOperatingSystem, SystemComponentStateError)
        assert isinstance(self.failedLockOperatingSystem, SystemComponentError)
        assert isinstance(self.failedLockOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedLockOperatingSystem, ClassStateError)
        assert isinstance(self.failedLockOperatingSystem, ClassStateEvent)
        assert isinstance(self.failedLockOperatingSystem, ClassError)
        assert isinstance(self.failedLockOperatingSystem, ClassEvent)
        assert isinstance(self.failedLockOperatingSystem, Error)
        assert isinstance(self.failedLockOperatingSystem, Event)
        assert isinstance(self.failedLockOperatingSystem, MainClass)
        assert isinstance(self.failedLockOperatingSystem, Exception)

        assert self.failedLockOperatingSystem.id == 1
        assert self.failedLockOperatingSystem.stateName == "readOnly"
        assert self.failedLockOperatingSystem.oldState == "False"
        assert self.failedLockOperatingSystem.newState == "True"
        assert self.failedLockOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedLockOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedLockOperatingSystem.targetComponentName == "test component"
        assert self.failedLockOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedLockOperatingSystem.targetSystemId == 7
        assert self.failedLockOperatingSystem.targetId == 42
        assert self.failedLockOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLockOperatingSystem.targetClassName == "TestTarget"
        assert self.failedLockOperatingSystem.targetClassId == 10
        assert self.failedLockOperatingSystem.targetClassCode == 256
        assert self.failedLockOperatingSystem.eventType == "failedLockOperatingSystem"
        assert self.failedLockOperatingSystem.event == "failed lock operating system"
        assert self.failedLockOperatingSystem.classType == "FailedLockOperatingSystem"
        assert self.failedLockOperatingSystem.className == "FailedLockOperatingSystem"
        assert self.failedLockOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedLockOperatingSystem = FailedLockOperatingSystem()
        assert defaultFailedLockOperatingSystem.id == 0
        assert defaultFailedLockOperatingSystem.readOnly == True
        assert defaultFailedLockOperatingSystem.stateName == "readOnly"
        assert defaultFailedLockOperatingSystem.oldState == "False"
        assert defaultFailedLockOperatingSystem.newState == "True"
        assert defaultFailedLockOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedLockOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedLockOperatingSystem.targetComponentName == ""
        assert defaultFailedLockOperatingSystem.targetComponentType == ""
        assert defaultFailedLockOperatingSystem.targetSystemId == 0
        assert defaultFailedLockOperatingSystem.targetId == 0
        assert defaultFailedLockOperatingSystem.targetClassUuid == ""
        assert defaultFailedLockOperatingSystem.targetClassName == ""
        assert defaultFailedLockOperatingSystem.targetClassId == 0
        assert defaultFailedLockOperatingSystem.targetClassCode == 0
        assert defaultFailedLockOperatingSystem.eventType == "operatingSystemStateError"
        assert defaultFailedLockOperatingSystem.event == "failed lock operating system"
        assert defaultFailedLockOperatingSystem.eventCode == 500
        assert defaultFailedLockOperatingSystem.eventLevel == 2
        assert defaultFailedLockOperatingSystem.classType == "FailedLockOperatingSystem"
        assert defaultFailedLockOperatingSystem.className == "FailedLockOperatingSystem"
        assert defaultFailedLockOperatingSystem.isConform == True

        with self.assertRaises(FailedLockOperatingSystem):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(FailedLockSystemComponent):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedLockOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedLockOperatingSystem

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
                FailedLockOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLockOperatingSystem.to_dict()
        createdFailedLockOperatingSystem = FailedLockOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedLockOperatingSystem, FailedLockOperatingSystem)
        assert createdFailedLockOperatingSystem == self.failedLockOperatingSystem
        assert createdFailedLockOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLockOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLockOperatingSystem = FailedLockOperatingSystem.__init_from_json__(self.failedLockOperatingSystem.to_json())
        assert isinstance(createdFailedLockOperatingSystem, FailedLockOperatingSystem)
        assert createdFailedLockOperatingSystem == self.failedLockOperatingSystem

        with self.assertRaises(TypeError):
            FailedLockOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLockOperatingSystem = FailedLockOperatingSystem.__init_from_bytes__(self.failedLockOperatingSystem.to_bytes())
        assert isinstance(createdFailedLockOperatingSystem, FailedLockOperatingSystem)
        assert createdFailedLockOperatingSystem == self.failedLockOperatingSystem

        with self.assertRaises(TypeError):
            FailedLockOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLockOperatingSystem, attributeName, newValue)
            assert getattr(self.failedLockOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockOperatingSystem, attributeName, badValue)
            assert getattr(self.failedLockOperatingSystem, attributeName) == newValue

            self.failedLockOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLockOperatingSystem, attributeName, newValue)
            self.failedLockOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLockOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedLockOperatingSystem, attributeName)
            setattr(self.failedLockOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedLockOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedLockOperatingSystem.check_attributes_conformity() == False
            assert self.failedLockOperatingSystem.isConform == False
            assert str(self.failedLockOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedLockOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedLockOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedLockOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLockOperatingSystem.set_target_from_instance(source) == True
        assert self.failedLockOperatingSystem.targetId == 55
        assert self.failedLockOperatingSystem.targetClassUuid == source.uuid
        assert self.failedLockOperatingSystem.targetClassName == source.className
        assert self.failedLockOperatingSystem.targetClassId == 12
        assert self.failedLockOperatingSystem.targetClassCode == 0x120
        assert self.failedLockOperatingSystem.targetComponentName == source.componentName
        assert self.failedLockOperatingSystem.targetComponentType == source.componentType
        assert self.failedLockOperatingSystem.targetSystemId == source.systemId
        assert self.failedLockOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedLockOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedLockOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedLockOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedLockOperatingSystem.set_target_from_instance(source) == False

        self.failedLockOperatingSystem.lock()
        assert self.failedLockOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLockOperatingSystem.set_target_from_component(source) == True
        assert self.failedLockOperatingSystem.targetId == 55
        assert self.failedLockOperatingSystem.targetClassUuid == source.uuid
        assert self.failedLockOperatingSystem.targetClassName == source.className
        assert self.failedLockOperatingSystem.targetClassId == 12
        assert self.failedLockOperatingSystem.targetClassCode == 0x120
        assert self.failedLockOperatingSystem.targetComponentName == source.componentName
        assert self.failedLockOperatingSystem.targetComponentType == source.componentType
        assert self.failedLockOperatingSystem.targetSystemId == source.systemId
        assert self.failedLockOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedLockOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedLockOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedLockOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedLockOperatingSystem.set_target_from_component(source) == False

        self.failedLockOperatingSystem.lock()
        assert self.failedLockOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLockOperatingSystem.update({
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
        assert self.failedLockOperatingSystem.stateName == "isActive"
        assert self.failedLockOperatingSystem.oldState == "old"
        assert self.failedLockOperatingSystem.newState == "new"
        assert self.failedLockOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedLockOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedLockOperatingSystem.targetComponentName == "new component"
        assert self.failedLockOperatingSystem.targetComponentType == "soundCard"
        assert self.failedLockOperatingSystem.targetSystemId == 8
        assert self.failedLockOperatingSystem.targetId == 43
        assert self.failedLockOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedLockOperatingSystem.targetClassName == "NewTarget"
        assert self.failedLockOperatingSystem.targetClassId == 11
        assert self.failedLockOperatingSystem.targetClassCode == 257
        assert self.failedLockOperatingSystem.description == "updated"

        assert self.failedLockOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedLockOperatingSystem.update("not_a_dict") == False
        assert self.failedLockOperatingSystem.update({"readOnly": True}) == True
        assert self.failedLockOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLockOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedLockOperatingSystem.checksum
        assert "checksum" not in self.failedLockOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLockOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedLockOperatingSystem.to_dict()) == True
        assert target == self.failedLockOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLockOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLockOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLockOperatingSystem)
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
        assert self.failedLockOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLockOperatingSystem.uuid == "restored-uuid"
        assert self.failedLockOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLockOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLockOperatingSystem.checksum
        assert self.failedLockOperatingSystem.restore_identity({}) == False
        assert self.failedLockOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLockOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLockOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLockOperatingSystem.clone()
            assert clone.uuid != self.failedLockOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLockOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLockOperatingSystem = self.build_failedLockOperatingSystem(readOnly=True)
        assert lockedFailedLockOperatingSystem.unlock() == True
        assert lockedFailedLockOperatingSystem.instanceVersion == 2
        assert lockedFailedLockOperatingSystem.unlock() == False
        assert lockedFailedLockOperatingSystem.instanceVersion == 2

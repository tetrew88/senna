"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.failedActivateOperatingSystem import *

class Test_failedActivateOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedActivateOperatingSystem

            attribute:
                failedActivateOperatingSystem: class to test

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

    def build_failedActivateOperatingSystem(self, readOnly: bool = False):
        return FailedActivateOperatingSystem(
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
            eventType="failedActivateOperatingSystem",
            event="failed activate operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateOperatingSystem",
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
            self.failedActivateOperatingSystem = self.build_failedActivateOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedActivateOperatingSystem, FailedActivateOperatingSystem)
        assert isinstance(self.failedActivateOperatingSystem, OperatingSystemStateError)
        assert isinstance(self.failedActivateOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedActivateOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedActivateOperatingSystem, FailedActivateSystemComponent)
        assert isinstance(self.failedActivateOperatingSystem, SystemComponentStateError)
        assert isinstance(self.failedActivateOperatingSystem, SystemComponentError)
        assert isinstance(self.failedActivateOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedActivateOperatingSystem, ClassStateError)
        assert isinstance(self.failedActivateOperatingSystem, ClassStateEvent)
        assert isinstance(self.failedActivateOperatingSystem, ClassError)
        assert isinstance(self.failedActivateOperatingSystem, ClassEvent)
        assert isinstance(self.failedActivateOperatingSystem, Error)
        assert isinstance(self.failedActivateOperatingSystem, Event)
        assert isinstance(self.failedActivateOperatingSystem, MainClass)
        assert isinstance(self.failedActivateOperatingSystem, Exception)

        assert self.failedActivateOperatingSystem.id == 1
        assert self.failedActivateOperatingSystem.stateName == "readOnly"
        assert self.failedActivateOperatingSystem.oldState == "False"
        assert self.failedActivateOperatingSystem.newState == "True"
        assert self.failedActivateOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedActivateOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedActivateOperatingSystem.targetComponentName == "test component"
        assert self.failedActivateOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedActivateOperatingSystem.targetSystemId == 7
        assert self.failedActivateOperatingSystem.targetId == 42
        assert self.failedActivateOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedActivateOperatingSystem.targetClassName == "TestTarget"
        assert self.failedActivateOperatingSystem.targetClassId == 10
        assert self.failedActivateOperatingSystem.targetClassCode == 256
        assert self.failedActivateOperatingSystem.eventType == "failedActivateOperatingSystem"
        assert self.failedActivateOperatingSystem.event == "failed activate operating system"
        assert self.failedActivateOperatingSystem.classType == "FailedActivateOperatingSystem"
        assert self.failedActivateOperatingSystem.className == "FailedActivateOperatingSystem"
        assert self.failedActivateOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedActivateOperatingSystem = FailedActivateOperatingSystem()
        assert defaultFailedActivateOperatingSystem.id == 0
        assert defaultFailedActivateOperatingSystem.readOnly == True
        assert defaultFailedActivateOperatingSystem.stateName == "isActive"
        assert defaultFailedActivateOperatingSystem.oldState == "False"
        assert defaultFailedActivateOperatingSystem.newState == "True"
        assert defaultFailedActivateOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedActivateOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedActivateOperatingSystem.targetComponentName == ""
        assert defaultFailedActivateOperatingSystem.targetComponentType == ""
        assert defaultFailedActivateOperatingSystem.targetSystemId == 0
        assert defaultFailedActivateOperatingSystem.targetId == 0
        assert defaultFailedActivateOperatingSystem.targetClassUuid == ""
        assert defaultFailedActivateOperatingSystem.targetClassName == ""
        assert defaultFailedActivateOperatingSystem.targetClassId == 0
        assert defaultFailedActivateOperatingSystem.targetClassCode == 0
        assert defaultFailedActivateOperatingSystem.eventType == "operatingSystemStateError"
        assert defaultFailedActivateOperatingSystem.event == "failed activate operating system"
        assert defaultFailedActivateOperatingSystem.eventCode == 500
        assert defaultFailedActivateOperatingSystem.eventLevel == 2
        assert defaultFailedActivateOperatingSystem.classType == "FailedActivateOperatingSystem"
        assert defaultFailedActivateOperatingSystem.className == "FailedActivateOperatingSystem"
        assert defaultFailedActivateOperatingSystem.isConform == True

        with self.assertRaises(FailedActivateOperatingSystem):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(OperatingSystemStateError):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(FailedActivateSystemComponent):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(ClassStateError):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedActivateOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedActivateOperatingSystem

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
                FailedActivateOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedActivateOperatingSystem.to_dict()
        createdFailedActivateOperatingSystem = FailedActivateOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedActivateOperatingSystem, FailedActivateOperatingSystem)
        assert createdFailedActivateOperatingSystem == self.failedActivateOperatingSystem
        assert createdFailedActivateOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedActivateOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedActivateOperatingSystem = FailedActivateOperatingSystem.__init_from_json__(self.failedActivateOperatingSystem.to_json())
        assert isinstance(createdFailedActivateOperatingSystem, FailedActivateOperatingSystem)
        assert createdFailedActivateOperatingSystem == self.failedActivateOperatingSystem

        with self.assertRaises(TypeError):
            FailedActivateOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedActivateOperatingSystem = FailedActivateOperatingSystem.__init_from_bytes__(self.failedActivateOperatingSystem.to_bytes())
        assert isinstance(createdFailedActivateOperatingSystem, FailedActivateOperatingSystem)
        assert createdFailedActivateOperatingSystem == self.failedActivateOperatingSystem

        with self.assertRaises(TypeError):
            FailedActivateOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedActivateOperatingSystem, attributeName, newValue)
            assert getattr(self.failedActivateOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateOperatingSystem, attributeName, badValue)
            assert getattr(self.failedActivateOperatingSystem, attributeName) == newValue

            self.failedActivateOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedActivateOperatingSystem, attributeName, newValue)
            self.failedActivateOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedActivateOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedActivateOperatingSystem, attributeName)
            setattr(self.failedActivateOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedActivateOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedActivateOperatingSystem.check_attributes_conformity() == False
            assert self.failedActivateOperatingSystem.isConform == False
            assert str(self.failedActivateOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedActivateOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedActivateOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedActivateOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedActivateOperatingSystem.set_target_from_instance(source) == True
        assert self.failedActivateOperatingSystem.targetId == 55
        assert self.failedActivateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedActivateOperatingSystem.targetClassName == source.className
        assert self.failedActivateOperatingSystem.targetClassId == 12
        assert self.failedActivateOperatingSystem.targetClassCode == 0x120
        assert self.failedActivateOperatingSystem.targetComponentName == source.componentName
        assert self.failedActivateOperatingSystem.targetComponentType == source.componentType
        assert self.failedActivateOperatingSystem.targetSystemId == source.systemId
        assert self.failedActivateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedActivateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedActivateOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedActivateOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedActivateOperatingSystem.set_target_from_instance(source) == False

        self.failedActivateOperatingSystem.lock()
        assert self.failedActivateOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedActivateOperatingSystem.set_target_from_component(source) == True
        assert self.failedActivateOperatingSystem.targetId == 55
        assert self.failedActivateOperatingSystem.targetClassUuid == source.uuid
        assert self.failedActivateOperatingSystem.targetClassName == source.className
        assert self.failedActivateOperatingSystem.targetClassId == 12
        assert self.failedActivateOperatingSystem.targetClassCode == 0x120
        assert self.failedActivateOperatingSystem.targetComponentName == source.componentName
        assert self.failedActivateOperatingSystem.targetComponentType == source.componentType
        assert self.failedActivateOperatingSystem.targetSystemId == source.systemId
        assert self.failedActivateOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedActivateOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedActivateOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedActivateOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedActivateOperatingSystem.set_target_from_component(source) == False

        self.failedActivateOperatingSystem.lock()
        assert self.failedActivateOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedActivateOperatingSystem.update({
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
        assert self.failedActivateOperatingSystem.stateName == "isActive"
        assert self.failedActivateOperatingSystem.oldState == "old"
        assert self.failedActivateOperatingSystem.newState == "new"
        assert self.failedActivateOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedActivateOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedActivateOperatingSystem.targetComponentName == "new component"
        assert self.failedActivateOperatingSystem.targetComponentType == "soundCard"
        assert self.failedActivateOperatingSystem.targetSystemId == 8
        assert self.failedActivateOperatingSystem.targetId == 43
        assert self.failedActivateOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedActivateOperatingSystem.targetClassName == "NewTarget"
        assert self.failedActivateOperatingSystem.targetClassId == 11
        assert self.failedActivateOperatingSystem.targetClassCode == 257
        assert self.failedActivateOperatingSystem.description == "updated"

        assert self.failedActivateOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedActivateOperatingSystem.update("not_a_dict") == False
        assert self.failedActivateOperatingSystem.update({"readOnly": True}) == True
        assert self.failedActivateOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedActivateOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedActivateOperatingSystem.checksum
        assert "checksum" not in self.failedActivateOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedActivateOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedActivateOperatingSystem.to_dict()) == True
        assert target == self.failedActivateOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedActivateOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedActivateOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedActivateOperatingSystem)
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
        assert self.failedActivateOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedActivateOperatingSystem.uuid == "restored-uuid"
        assert self.failedActivateOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedActivateOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedActivateOperatingSystem.checksum
        assert self.failedActivateOperatingSystem.restore_identity({}) == False
        assert self.failedActivateOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedActivateOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedActivateOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedActivateOperatingSystem.clone()
            assert clone.uuid != self.failedActivateOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedActivateOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedActivateOperatingSystem = self.build_failedActivateOperatingSystem(readOnly=True)
        assert lockedFailedActivateOperatingSystem.unlock() == True
        assert lockedFailedActivateOperatingSystem.instanceVersion == 2
        assert lockedFailedActivateOperatingSystem.unlock() == False
        assert lockedFailedActivateOperatingSystem.instanceVersion == 2

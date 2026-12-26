"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedSerializeOperatingSystem import *

class Test_failedSerializeOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedSerializeOperatingSystem

            attribute:
                failedSerializeOperatingSystem: class to test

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

    def build_failedSerializeOperatingSystem(self, readOnly: bool = False):
        return FailedSerializeOperatingSystem(
            id=1,
            serializationFormat="json",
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
            eventType="failedSerializeOperatingSystem",
            event="failed serialize operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedSerializeOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedSerializeOperatingSystem",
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
            self.failedSerializeOperatingSystem = self.build_failedSerializeOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedSerializeOperatingSystem, FailedSerializeOperatingSystem)
        assert isinstance(self.failedSerializeOperatingSystem, OperatingSystemSerializationError)
        assert isinstance(self.failedSerializeOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedSerializeOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedSerializeOperatingSystem, FailedSerializeSystemComponent)
        assert isinstance(self.failedSerializeOperatingSystem, SystemComponentSerializationError)
        assert isinstance(self.failedSerializeOperatingSystem, SystemComponentError)
        assert isinstance(self.failedSerializeOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedSerializeOperatingSystem, ClassSerializationError)
        assert isinstance(self.failedSerializeOperatingSystem, ClassSerializationEvent)
        assert isinstance(self.failedSerializeOperatingSystem, ClassError)
        assert isinstance(self.failedSerializeOperatingSystem, ClassEvent)
        assert isinstance(self.failedSerializeOperatingSystem, Error)
        assert isinstance(self.failedSerializeOperatingSystem, Event)
        assert isinstance(self.failedSerializeOperatingSystem, MainClass)
        assert isinstance(self.failedSerializeOperatingSystem, Exception)

        assert self.failedSerializeOperatingSystem.id == 1
        assert self.failedSerializeOperatingSystem.serializationFormat == "json"
        assert self.failedSerializeOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedSerializeOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedSerializeOperatingSystem.targetComponentName == "test component"
        assert self.failedSerializeOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedSerializeOperatingSystem.targetSystemId == 7
        assert self.failedSerializeOperatingSystem.targetId == 42
        assert self.failedSerializeOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedSerializeOperatingSystem.targetClassName == "TestTarget"
        assert self.failedSerializeOperatingSystem.targetClassId == 10
        assert self.failedSerializeOperatingSystem.targetClassCode == 256
        assert self.failedSerializeOperatingSystem.eventType == "failedSerializeOperatingSystem"
        assert self.failedSerializeOperatingSystem.event == "failed serialize operating system"
        assert self.failedSerializeOperatingSystem.classType == "FailedSerializeOperatingSystem"
        assert self.failedSerializeOperatingSystem.className == "FailedSerializeOperatingSystem"
        assert self.failedSerializeOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedSerializeOperatingSystem = FailedSerializeOperatingSystem()
        assert defaultFailedSerializeOperatingSystem.id == 0
        assert defaultFailedSerializeOperatingSystem.readOnly == True
        assert defaultFailedSerializeOperatingSystem.serializationFormat == "json"
        assert defaultFailedSerializeOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedSerializeOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedSerializeOperatingSystem.targetComponentName == ""
        assert defaultFailedSerializeOperatingSystem.targetComponentType == ""
        assert defaultFailedSerializeOperatingSystem.targetSystemId == 0
        assert defaultFailedSerializeOperatingSystem.targetId == 0
        assert defaultFailedSerializeOperatingSystem.targetClassUuid == ""
        assert defaultFailedSerializeOperatingSystem.targetClassName == ""
        assert defaultFailedSerializeOperatingSystem.targetClassId == 0
        assert defaultFailedSerializeOperatingSystem.targetClassCode == 0
        assert defaultFailedSerializeOperatingSystem.eventType == "operatingSystemSerializationError"
        assert defaultFailedSerializeOperatingSystem.event == "failed serialize operating system"
        assert defaultFailedSerializeOperatingSystem.eventCode == 500
        assert defaultFailedSerializeOperatingSystem.eventLevel == 2
        assert defaultFailedSerializeOperatingSystem.classType == "FailedSerializeOperatingSystem"
        assert defaultFailedSerializeOperatingSystem.className == "FailedSerializeOperatingSystem"
        assert defaultFailedSerializeOperatingSystem.isConform == True

        with self.assertRaises(FailedSerializeOperatingSystem):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(OperatingSystemSerializationError):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(FailedSerializeSystemComponent):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedSerializeOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedSerializeOperatingSystem

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                FailedSerializeOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedSerializeOperatingSystem.to_dict()
        createdFailedSerializeOperatingSystem = FailedSerializeOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedSerializeOperatingSystem, FailedSerializeOperatingSystem)
        assert createdFailedSerializeOperatingSystem == self.failedSerializeOperatingSystem
        assert createdFailedSerializeOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedSerializeOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedSerializeOperatingSystem = FailedSerializeOperatingSystem.__init_from_json__(self.failedSerializeOperatingSystem.to_json())
        assert isinstance(createdFailedSerializeOperatingSystem, FailedSerializeOperatingSystem)
        assert createdFailedSerializeOperatingSystem == self.failedSerializeOperatingSystem

        with self.assertRaises(TypeError):
            FailedSerializeOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedSerializeOperatingSystem = FailedSerializeOperatingSystem.__init_from_bytes__(self.failedSerializeOperatingSystem.to_bytes())
        assert isinstance(createdFailedSerializeOperatingSystem, FailedSerializeOperatingSystem)
        assert createdFailedSerializeOperatingSystem == self.failedSerializeOperatingSystem

        with self.assertRaises(TypeError):
            FailedSerializeOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.failedSerializeOperatingSystem, attributeName, newValue)
            assert getattr(self.failedSerializeOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeOperatingSystem, attributeName, badValue)
            assert getattr(self.failedSerializeOperatingSystem, attributeName) == newValue

            self.failedSerializeOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedSerializeOperatingSystem, attributeName, newValue)
            self.failedSerializeOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedSerializeOperatingSystem.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.failedSerializeOperatingSystem, attributeName)
            setattr(self.failedSerializeOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedSerializeOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedSerializeOperatingSystem.check_attributes_conformity() == False
            assert self.failedSerializeOperatingSystem.isConform == False
            assert str(self.failedSerializeOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedSerializeOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedSerializeOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedSerializeOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedSerializeOperatingSystem.set_target_from_instance(source) == True
        assert self.failedSerializeOperatingSystem.targetId == 55
        assert self.failedSerializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedSerializeOperatingSystem.targetClassName == source.className
        assert self.failedSerializeOperatingSystem.targetClassId == 12
        assert self.failedSerializeOperatingSystem.targetClassCode == 0x120
        assert self.failedSerializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedSerializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedSerializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedSerializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedSerializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedSerializeOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedSerializeOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedSerializeOperatingSystem.set_target_from_instance(source) == False

        self.failedSerializeOperatingSystem.lock()
        assert self.failedSerializeOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedSerializeOperatingSystem.set_target_from_component(source) == True
        assert self.failedSerializeOperatingSystem.targetId == 55
        assert self.failedSerializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedSerializeOperatingSystem.targetClassName == source.className
        assert self.failedSerializeOperatingSystem.targetClassId == 12
        assert self.failedSerializeOperatingSystem.targetClassCode == 0x120
        assert self.failedSerializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedSerializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedSerializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedSerializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedSerializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedSerializeOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedSerializeOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedSerializeOperatingSystem.set_target_from_component(source) == False

        self.failedSerializeOperatingSystem.lock()
        assert self.failedSerializeOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedSerializeOperatingSystem.update({
            "serializationFormat": "bytes",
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
        assert self.failedSerializeOperatingSystem.serializationFormat == "bytes"
        assert self.failedSerializeOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedSerializeOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedSerializeOperatingSystem.targetComponentName == "new component"
        assert self.failedSerializeOperatingSystem.targetComponentType == "soundCard"
        assert self.failedSerializeOperatingSystem.targetSystemId == 8
        assert self.failedSerializeOperatingSystem.targetId == 43
        assert self.failedSerializeOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedSerializeOperatingSystem.targetClassName == "NewTarget"
        assert self.failedSerializeOperatingSystem.targetClassId == 11
        assert self.failedSerializeOperatingSystem.targetClassCode == 257
        assert self.failedSerializeOperatingSystem.description == "updated"

        assert self.failedSerializeOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedSerializeOperatingSystem.update("not_a_dict") == False
        assert self.failedSerializeOperatingSystem.update({"readOnly": True}) == True
        assert self.failedSerializeOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedSerializeOperatingSystem.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.failedSerializeOperatingSystem.checksum
        assert "checksum" not in self.failedSerializeOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedSerializeOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedSerializeOperatingSystem.to_dict()) == True
        assert target == self.failedSerializeOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedSerializeOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedSerializeOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedSerializeOperatingSystem)
        assert "serializationFormat: json" in text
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
        assert self.failedSerializeOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedSerializeOperatingSystem.uuid == "restored-uuid"
        assert self.failedSerializeOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedSerializeOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedSerializeOperatingSystem.checksum
        assert self.failedSerializeOperatingSystem.restore_identity({}) == False
        assert self.failedSerializeOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedSerializeOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedSerializeOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedSerializeOperatingSystem.clone()
            assert clone.uuid != self.failedSerializeOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedSerializeOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedSerializeOperatingSystem = self.build_failedSerializeOperatingSystem(readOnly=True)
        assert lockedFailedSerializeOperatingSystem.unlock() == True
        assert lockedFailedSerializeOperatingSystem.instanceVersion == 2
        assert lockedFailedSerializeOperatingSystem.unlock() == False
        assert lockedFailedSerializeOperatingSystem.instanceVersion == 2

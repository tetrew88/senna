"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.failedDeserializeOperatingSystem import *

class Test_failedDeserializeOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeOperatingSystem

            attribute:
                failedDeserializeOperatingSystem: class to test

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

    def build_failedDeserializeOperatingSystem(self, readOnly: bool = False):
        return FailedDeserializeOperatingSystem(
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
            eventType="failedDeserializeOperatingSystem",
            event="failed deserialize operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDeserializeOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDeserializeOperatingSystem",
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
            self.failedDeserializeOperatingSystem = self.build_failedDeserializeOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeOperatingSystem, FailedDeserializeOperatingSystem)
        assert isinstance(self.failedDeserializeOperatingSystem, OperatingSystemSerializationError)
        assert isinstance(self.failedDeserializeOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedDeserializeOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedDeserializeOperatingSystem, FailedDeserializeSystemComponent)
        assert isinstance(self.failedDeserializeOperatingSystem, SystemComponentSerializationError)
        assert isinstance(self.failedDeserializeOperatingSystem, SystemComponentError)
        assert isinstance(self.failedDeserializeOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedDeserializeOperatingSystem, ClassSerializationError)
        assert isinstance(self.failedDeserializeOperatingSystem, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeOperatingSystem, ClassError)
        assert isinstance(self.failedDeserializeOperatingSystem, ClassEvent)
        assert isinstance(self.failedDeserializeOperatingSystem, Error)
        assert isinstance(self.failedDeserializeOperatingSystem, Event)
        assert isinstance(self.failedDeserializeOperatingSystem, MainClass)
        assert isinstance(self.failedDeserializeOperatingSystem, Exception)

        assert self.failedDeserializeOperatingSystem.id == 1
        assert self.failedDeserializeOperatingSystem.serializationFormat == "json"
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedDeserializeOperatingSystem.targetComponentName == "test component"
        assert self.failedDeserializeOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedDeserializeOperatingSystem.targetSystemId == 7
        assert self.failedDeserializeOperatingSystem.targetId == 42
        assert self.failedDeserializeOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDeserializeOperatingSystem.targetClassName == "TestTarget"
        assert self.failedDeserializeOperatingSystem.targetClassId == 10
        assert self.failedDeserializeOperatingSystem.targetClassCode == 256
        assert self.failedDeserializeOperatingSystem.eventType == "failedDeserializeOperatingSystem"
        assert self.failedDeserializeOperatingSystem.event == "failed deserialize operating system"
        assert self.failedDeserializeOperatingSystem.classType == "FailedDeserializeOperatingSystem"
        assert self.failedDeserializeOperatingSystem.className == "FailedDeserializeOperatingSystem"
        assert self.failedDeserializeOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedDeserializeOperatingSystem = FailedDeserializeOperatingSystem()
        assert defaultFailedDeserializeOperatingSystem.id == 0
        assert defaultFailedDeserializeOperatingSystem.readOnly == True
        assert defaultFailedDeserializeOperatingSystem.serializationFormat == "json"
        assert defaultFailedDeserializeOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedDeserializeOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedDeserializeOperatingSystem.targetComponentName == ""
        assert defaultFailedDeserializeOperatingSystem.targetComponentType == ""
        assert defaultFailedDeserializeOperatingSystem.targetSystemId == 0
        assert defaultFailedDeserializeOperatingSystem.targetId == 0
        assert defaultFailedDeserializeOperatingSystem.targetClassUuid == ""
        assert defaultFailedDeserializeOperatingSystem.targetClassName == ""
        assert defaultFailedDeserializeOperatingSystem.targetClassId == 0
        assert defaultFailedDeserializeOperatingSystem.targetClassCode == 0
        assert defaultFailedDeserializeOperatingSystem.eventType == "operatingSystemSerializationError"
        assert defaultFailedDeserializeOperatingSystem.event == "failed deserialize operating system"
        assert defaultFailedDeserializeOperatingSystem.eventCode == 422
        assert defaultFailedDeserializeOperatingSystem.eventLevel == 2
        assert defaultFailedDeserializeOperatingSystem.classType == "FailedDeserializeOperatingSystem"
        assert defaultFailedDeserializeOperatingSystem.className == "FailedDeserializeOperatingSystem"
        assert defaultFailedDeserializeOperatingSystem.isConform == True

        with self.assertRaises(FailedDeserializeOperatingSystem):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(OperatingSystemSerializationError):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(FailedDeserializeSystemComponent):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(ClassSerializationError):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedDeserializeOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedDeserializeOperatingSystem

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
                FailedDeserializeOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeOperatingSystem.to_dict()
        createdFailedDeserializeOperatingSystem = FailedDeserializeOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedDeserializeOperatingSystem, FailedDeserializeOperatingSystem)
        assert createdFailedDeserializeOperatingSystem == self.failedDeserializeOperatingSystem
        assert createdFailedDeserializeOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDeserializeOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDeserializeOperatingSystem = FailedDeserializeOperatingSystem.__init_from_json__(self.failedDeserializeOperatingSystem.to_json())
        assert isinstance(createdFailedDeserializeOperatingSystem, FailedDeserializeOperatingSystem)
        assert createdFailedDeserializeOperatingSystem == self.failedDeserializeOperatingSystem

        with self.assertRaises(TypeError):
            FailedDeserializeOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDeserializeOperatingSystem = FailedDeserializeOperatingSystem.__init_from_bytes__(self.failedDeserializeOperatingSystem.to_bytes())
        assert isinstance(createdFailedDeserializeOperatingSystem, FailedDeserializeOperatingSystem)
        assert createdFailedDeserializeOperatingSystem == self.failedDeserializeOperatingSystem

        with self.assertRaises(TypeError):
            FailedDeserializeOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDeserializeOperatingSystem, attributeName, newValue)
            assert getattr(self.failedDeserializeOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeOperatingSystem, attributeName, badValue)
            assert getattr(self.failedDeserializeOperatingSystem, attributeName) == newValue

            self.failedDeserializeOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDeserializeOperatingSystem, attributeName, newValue)
            self.failedDeserializeOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDeserializeOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedDeserializeOperatingSystem, attributeName)
            setattr(self.failedDeserializeOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedDeserializeOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedDeserializeOperatingSystem.check_attributes_conformity() == False
            assert self.failedDeserializeOperatingSystem.isConform == False
            assert str(self.failedDeserializeOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedDeserializeOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedDeserializeOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedDeserializeOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDeserializeOperatingSystem.set_target_from_instance(source) == True
        assert self.failedDeserializeOperatingSystem.targetId == 55
        assert self.failedDeserializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedDeserializeOperatingSystem.targetClassName == source.className
        assert self.failedDeserializeOperatingSystem.targetClassId == 12
        assert self.failedDeserializeOperatingSystem.targetClassCode == 0x120
        assert self.failedDeserializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedDeserializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedDeserializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedDeserializeOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedDeserializeOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeOperatingSystem.set_target_from_instance(source) == False

        self.failedDeserializeOperatingSystem.lock()
        assert self.failedDeserializeOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDeserializeOperatingSystem.set_target_from_component(source) == True
        assert self.failedDeserializeOperatingSystem.targetId == 55
        assert self.failedDeserializeOperatingSystem.targetClassUuid == source.uuid
        assert self.failedDeserializeOperatingSystem.targetClassName == source.className
        assert self.failedDeserializeOperatingSystem.targetClassId == 12
        assert self.failedDeserializeOperatingSystem.targetClassCode == 0x120
        assert self.failedDeserializeOperatingSystem.targetComponentName == source.componentName
        assert self.failedDeserializeOperatingSystem.targetComponentType == source.componentType
        assert self.failedDeserializeOperatingSystem.targetSystemId == source.systemId
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedDeserializeOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedDeserializeOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedDeserializeOperatingSystem.set_target_from_component(source) == False

        self.failedDeserializeOperatingSystem.lock()
        assert self.failedDeserializeOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDeserializeOperatingSystem.update({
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
        assert self.failedDeserializeOperatingSystem.serializationFormat == "bytes"
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedDeserializeOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedDeserializeOperatingSystem.targetComponentName == "new component"
        assert self.failedDeserializeOperatingSystem.targetComponentType == "soundCard"
        assert self.failedDeserializeOperatingSystem.targetSystemId == 8
        assert self.failedDeserializeOperatingSystem.targetId == 43
        assert self.failedDeserializeOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedDeserializeOperatingSystem.targetClassName == "NewTarget"
        assert self.failedDeserializeOperatingSystem.targetClassId == 11
        assert self.failedDeserializeOperatingSystem.targetClassCode == 257
        assert self.failedDeserializeOperatingSystem.description == "updated"

        assert self.failedDeserializeOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedDeserializeOperatingSystem.update("not_a_dict") == False
        assert self.failedDeserializeOperatingSystem.update({"readOnly": True}) == True
        assert self.failedDeserializeOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDeserializeOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedDeserializeOperatingSystem.checksum
        assert "checksum" not in self.failedDeserializeOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDeserializeOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedDeserializeOperatingSystem.to_dict()) == True
        assert target == self.failedDeserializeOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDeserializeOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDeserializeOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDeserializeOperatingSystem)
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
        assert self.failedDeserializeOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDeserializeOperatingSystem.uuid == "restored-uuid"
        assert self.failedDeserializeOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDeserializeOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDeserializeOperatingSystem.checksum
        assert self.failedDeserializeOperatingSystem.restore_identity({}) == False
        assert self.failedDeserializeOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDeserializeOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDeserializeOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDeserializeOperatingSystem.clone()
            assert clone.uuid != self.failedDeserializeOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDeserializeOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDeserializeOperatingSystem = self.build_failedDeserializeOperatingSystem(readOnly=True)
        assert lockedFailedDeserializeOperatingSystem.unlock() == True
        assert lockedFailedDeserializeOperatingSystem.instanceVersion == 2
        assert lockedFailedDeserializeOperatingSystem.unlock() == False
        assert lockedFailedDeserializeOperatingSystem.instanceVersion == 2

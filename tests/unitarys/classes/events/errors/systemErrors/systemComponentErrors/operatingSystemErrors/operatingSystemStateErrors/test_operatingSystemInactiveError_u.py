"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemInactiveError import *

class Test_operatingSystemInactiveError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemInactiveError

            attribute:
                operatingSystemInactiveError: class to test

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

    def build_operatingSystemInactiveError(self, readOnly: bool = False):
        return OperatingSystemInactiveError(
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
            eventType="operatingSystemInactiveError",
            event="operating system inactive error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInactiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInactiveError",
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
            self.operatingSystemInactiveError = self.build_operatingSystemInactiveError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemInactiveError, OperatingSystemInactiveError)
        assert isinstance(self.operatingSystemInactiveError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemInactiveError, OperatingSystemError)
        assert isinstance(self.operatingSystemInactiveError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemInactiveError, SystemComponentInactiveError)
        assert isinstance(self.operatingSystemInactiveError, SystemComponentStateError)
        assert isinstance(self.operatingSystemInactiveError, SystemComponentError)
        assert isinstance(self.operatingSystemInactiveError, SystemComponentEvent)
        assert isinstance(self.operatingSystemInactiveError, ClassStateError)
        assert isinstance(self.operatingSystemInactiveError, ClassStateEvent)
        assert isinstance(self.operatingSystemInactiveError, ClassError)
        assert isinstance(self.operatingSystemInactiveError, ClassEvent)
        assert isinstance(self.operatingSystemInactiveError, Error)
        assert isinstance(self.operatingSystemInactiveError, Event)
        assert isinstance(self.operatingSystemInactiveError, MainClass)
        assert isinstance(self.operatingSystemInactiveError, Exception)

        assert self.operatingSystemInactiveError.id == 1
        assert self.operatingSystemInactiveError.stateName == "readOnly"
        assert self.operatingSystemInactiveError.oldState == "False"
        assert self.operatingSystemInactiveError.newState == "True"
        assert self.operatingSystemInactiveError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemInactiveError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemInactiveError.targetComponentName == "test component"
        assert self.operatingSystemInactiveError.targetComponentType == "graphicCard"
        assert self.operatingSystemInactiveError.targetSystemId == 7
        assert self.operatingSystemInactiveError.targetId == 42
        assert self.operatingSystemInactiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemInactiveError.targetClassName == "TestTarget"
        assert self.operatingSystemInactiveError.targetClassId == 10
        assert self.operatingSystemInactiveError.targetClassCode == 256
        assert self.operatingSystemInactiveError.eventType == "operatingSystemInactiveError"
        assert self.operatingSystemInactiveError.event == "operating system inactive error"
        assert self.operatingSystemInactiveError.classType == "OperatingSystemInactiveError"
        assert self.operatingSystemInactiveError.className == "OperatingSystemInactiveError"
        assert self.operatingSystemInactiveError.isConform == True

    def test_creation(self):
        defaultOperatingSystemInactiveError = OperatingSystemInactiveError()
        assert defaultOperatingSystemInactiveError.id == 0
        assert defaultOperatingSystemInactiveError.readOnly == True
        assert defaultOperatingSystemInactiveError.stateName == "isActive"
        assert defaultOperatingSystemInactiveError.oldState == "False"
        assert defaultOperatingSystemInactiveError.newState == "True"
        assert defaultOperatingSystemInactiveError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemInactiveError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemInactiveError.targetComponentName == ""
        assert defaultOperatingSystemInactiveError.targetComponentType == ""
        assert defaultOperatingSystemInactiveError.targetSystemId == 0
        assert defaultOperatingSystemInactiveError.targetId == 0
        assert defaultOperatingSystemInactiveError.targetClassUuid == ""
        assert defaultOperatingSystemInactiveError.targetClassName == ""
        assert defaultOperatingSystemInactiveError.targetClassId == 0
        assert defaultOperatingSystemInactiveError.targetClassCode == 0
        assert defaultOperatingSystemInactiveError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemInactiveError.event == "operating system inactive error"
        assert defaultOperatingSystemInactiveError.eventCode == 409
        assert defaultOperatingSystemInactiveError.eventLevel == 2
        assert defaultOperatingSystemInactiveError.classType == "OperatingSystemInactiveError"
        assert defaultOperatingSystemInactiveError.className == "OperatingSystemInactiveError"
        assert defaultOperatingSystemInactiveError.isConform == True

        with self.assertRaises(OperatingSystemInactiveError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(SystemComponentInactiveError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(Error):
            raise defaultOperatingSystemInactiveError
        with self.assertRaises(Event):
            raise defaultOperatingSystemInactiveError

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
                OperatingSystemInactiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemInactiveError.to_dict()
        createdOperatingSystemInactiveError = OperatingSystemInactiveError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemInactiveError, OperatingSystemInactiveError)
        assert createdOperatingSystemInactiveError == self.operatingSystemInactiveError
        assert createdOperatingSystemInactiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemInactiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInactiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemInactiveError = OperatingSystemInactiveError.__init_from_json__(self.operatingSystemInactiveError.to_json())
        assert isinstance(createdOperatingSystemInactiveError, OperatingSystemInactiveError)
        assert createdOperatingSystemInactiveError == self.operatingSystemInactiveError

        with self.assertRaises(TypeError):
            OperatingSystemInactiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInactiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemInactiveError = OperatingSystemInactiveError.__init_from_bytes__(self.operatingSystemInactiveError.to_bytes())
        assert isinstance(createdOperatingSystemInactiveError, OperatingSystemInactiveError)
        assert createdOperatingSystemInactiveError == self.operatingSystemInactiveError

        with self.assertRaises(TypeError):
            OperatingSystemInactiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInactiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemInactiveError, attributeName, newValue)
            assert getattr(self.operatingSystemInactiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemInactiveError, attributeName, badValue)
            assert getattr(self.operatingSystemInactiveError, attributeName) == newValue

            self.operatingSystemInactiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemInactiveError, attributeName, newValue)
            self.operatingSystemInactiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemInactiveError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemInactiveError, attributeName)
            setattr(self.operatingSystemInactiveError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemInactiveError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemInactiveError.check_attributes_conformity() == False
            assert self.operatingSystemInactiveError.isConform == False
            assert str(self.operatingSystemInactiveError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemInactiveError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemInactiveError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemInactiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemInactiveError.set_target_from_instance(source) == True
        assert self.operatingSystemInactiveError.targetId == 55
        assert self.operatingSystemInactiveError.targetClassUuid == source.uuid
        assert self.operatingSystemInactiveError.targetClassName == source.className
        assert self.operatingSystemInactiveError.targetClassId == 12
        assert self.operatingSystemInactiveError.targetClassCode == 0x120
        assert self.operatingSystemInactiveError.targetComponentName == source.componentName
        assert self.operatingSystemInactiveError.targetComponentType == source.componentType
        assert self.operatingSystemInactiveError.targetSystemId == source.systemId
        assert self.operatingSystemInactiveError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInactiveError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemInactiveError.set_target_from_instance(badSource) == False
        assert self.operatingSystemInactiveError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemInactiveError.set_target_from_instance(source) == False

        self.operatingSystemInactiveError.lock()
        assert self.operatingSystemInactiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemInactiveError.set_target_from_component(source) == True
        assert self.operatingSystemInactiveError.targetId == 55
        assert self.operatingSystemInactiveError.targetClassUuid == source.uuid
        assert self.operatingSystemInactiveError.targetClassName == source.className
        assert self.operatingSystemInactiveError.targetClassId == 12
        assert self.operatingSystemInactiveError.targetClassCode == 0x120
        assert self.operatingSystemInactiveError.targetComponentName == source.componentName
        assert self.operatingSystemInactiveError.targetComponentType == source.componentType
        assert self.operatingSystemInactiveError.targetSystemId == source.systemId
        assert self.operatingSystemInactiveError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInactiveError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemInactiveError.set_target_from_component(badSource) == False
        assert self.operatingSystemInactiveError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemInactiveError.set_target_from_component(source) == False

        self.operatingSystemInactiveError.lock()
        assert self.operatingSystemInactiveError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemInactiveError.update({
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
        assert self.operatingSystemInactiveError.stateName == "isActive"
        assert self.operatingSystemInactiveError.oldState == "old"
        assert self.operatingSystemInactiveError.newState == "new"
        assert self.operatingSystemInactiveError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemInactiveError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemInactiveError.targetComponentName == "new component"
        assert self.operatingSystemInactiveError.targetComponentType == "soundCard"
        assert self.operatingSystemInactiveError.targetSystemId == 8
        assert self.operatingSystemInactiveError.targetId == 43
        assert self.operatingSystemInactiveError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemInactiveError.targetClassName == "NewTarget"
        assert self.operatingSystemInactiveError.targetClassId == 11
        assert self.operatingSystemInactiveError.targetClassCode == 257
        assert self.operatingSystemInactiveError.description == "updated"

        assert self.operatingSystemInactiveError.update({"unknownKey": 1}) == False
        assert self.operatingSystemInactiveError.update("not_a_dict") == False
        assert self.operatingSystemInactiveError.update({"readOnly": True}) == True
        assert self.operatingSystemInactiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemInactiveError.to_dict()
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
        assert data["checksum"] == self.operatingSystemInactiveError.checksum
        assert "checksum" not in self.operatingSystemInactiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemInactiveError(readOnly=False)
        assert target.from_dict(self.operatingSystemInactiveError.to_dict()) == True
        assert target == self.operatingSystemInactiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemInactiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemInactiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemInactiveError)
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
        assert self.operatingSystemInactiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemInactiveError.uuid == "restored-uuid"
        assert self.operatingSystemInactiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemInactiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemInactiveError.checksum
        assert self.operatingSystemInactiveError.restore_identity({}) == False
        assert self.operatingSystemInactiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemInactiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemInactiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemInactiveError.clone()
            assert clone.uuid != self.operatingSystemInactiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemInactiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemInactiveError = self.build_operatingSystemInactiveError(readOnly=True)
        assert lockedOperatingSystemInactiveError.unlock() == True
        assert lockedOperatingSystemInactiveError.instanceVersion == 2
        assert lockedOperatingSystemInactiveError.unlock() == False
        assert lockedOperatingSystemInactiveError.instanceVersion == 2

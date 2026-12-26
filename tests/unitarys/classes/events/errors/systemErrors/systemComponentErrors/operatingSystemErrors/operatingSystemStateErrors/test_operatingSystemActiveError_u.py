"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemActiveError import *

class Test_operatingSystemActiveError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemActiveError

            attribute:
                operatingSystemActiveError: class to test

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

    def build_operatingSystemActiveError(self, readOnly: bool = False):
        return OperatingSystemActiveError(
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
            eventType="operatingSystemActiveError",
            event="operating system active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemActiveError",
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
            self.operatingSystemActiveError = self.build_operatingSystemActiveError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemActiveError, OperatingSystemActiveError)
        assert isinstance(self.operatingSystemActiveError, OperatingSystemStateError)
        assert isinstance(self.operatingSystemActiveError, OperatingSystemError)
        assert isinstance(self.operatingSystemActiveError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemActiveError, SystemComponentActiveError)
        assert isinstance(self.operatingSystemActiveError, SystemComponentStateError)
        assert isinstance(self.operatingSystemActiveError, SystemComponentError)
        assert isinstance(self.operatingSystemActiveError, SystemComponentEvent)
        assert isinstance(self.operatingSystemActiveError, ClassStateError)
        assert isinstance(self.operatingSystemActiveError, ClassStateEvent)
        assert isinstance(self.operatingSystemActiveError, ClassError)
        assert isinstance(self.operatingSystemActiveError, ClassEvent)
        assert isinstance(self.operatingSystemActiveError, Error)
        assert isinstance(self.operatingSystemActiveError, Event)
        assert isinstance(self.operatingSystemActiveError, MainClass)
        assert isinstance(self.operatingSystemActiveError, Exception)

        assert self.operatingSystemActiveError.id == 1
        assert self.operatingSystemActiveError.stateName == "readOnly"
        assert self.operatingSystemActiveError.oldState == "False"
        assert self.operatingSystemActiveError.newState == "True"
        assert self.operatingSystemActiveError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemActiveError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemActiveError.targetComponentName == "test component"
        assert self.operatingSystemActiveError.targetComponentType == "graphicCard"
        assert self.operatingSystemActiveError.targetSystemId == 7
        assert self.operatingSystemActiveError.targetId == 42
        assert self.operatingSystemActiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemActiveError.targetClassName == "TestTarget"
        assert self.operatingSystemActiveError.targetClassId == 10
        assert self.operatingSystemActiveError.targetClassCode == 256
        assert self.operatingSystemActiveError.eventType == "operatingSystemActiveError"
        assert self.operatingSystemActiveError.event == "operating system active error"
        assert self.operatingSystemActiveError.classType == "OperatingSystemActiveError"
        assert self.operatingSystemActiveError.className == "OperatingSystemActiveError"
        assert self.operatingSystemActiveError.isConform == True

    def test_creation(self):
        defaultOperatingSystemActiveError = OperatingSystemActiveError()
        assert defaultOperatingSystemActiveError.id == 0
        assert defaultOperatingSystemActiveError.readOnly == True
        assert defaultOperatingSystemActiveError.stateName == "isActive"
        assert defaultOperatingSystemActiveError.oldState == "True"
        assert defaultOperatingSystemActiveError.newState == "False"
        assert defaultOperatingSystemActiveError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemActiveError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemActiveError.targetComponentName == ""
        assert defaultOperatingSystemActiveError.targetComponentType == ""
        assert defaultOperatingSystemActiveError.targetSystemId == 0
        assert defaultOperatingSystemActiveError.targetId == 0
        assert defaultOperatingSystemActiveError.targetClassUuid == ""
        assert defaultOperatingSystemActiveError.targetClassName == ""
        assert defaultOperatingSystemActiveError.targetClassId == 0
        assert defaultOperatingSystemActiveError.targetClassCode == 0
        assert defaultOperatingSystemActiveError.eventType == "operatingSystemStateError"
        assert defaultOperatingSystemActiveError.event == "operating system active error"
        assert defaultOperatingSystemActiveError.eventCode == 409
        assert defaultOperatingSystemActiveError.eventLevel == 2
        assert defaultOperatingSystemActiveError.classType == "OperatingSystemActiveError"
        assert defaultOperatingSystemActiveError.className == "OperatingSystemActiveError"
        assert defaultOperatingSystemActiveError.isConform == True

        with self.assertRaises(OperatingSystemActiveError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(OperatingSystemStateError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(ClassStateError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(Error):
            raise defaultOperatingSystemActiveError
        with self.assertRaises(Event):
            raise defaultOperatingSystemActiveError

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
                OperatingSystemActiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemActiveError.to_dict()
        createdOperatingSystemActiveError = OperatingSystemActiveError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemActiveError, OperatingSystemActiveError)
        assert createdOperatingSystemActiveError == self.operatingSystemActiveError
        assert createdOperatingSystemActiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemActiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemActiveError = OperatingSystemActiveError.__init_from_json__(self.operatingSystemActiveError.to_json())
        assert isinstance(createdOperatingSystemActiveError, OperatingSystemActiveError)
        assert createdOperatingSystemActiveError == self.operatingSystemActiveError

        with self.assertRaises(TypeError):
            OperatingSystemActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemActiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemActiveError = OperatingSystemActiveError.__init_from_bytes__(self.operatingSystemActiveError.to_bytes())
        assert isinstance(createdOperatingSystemActiveError, OperatingSystemActiveError)
        assert createdOperatingSystemActiveError == self.operatingSystemActiveError

        with self.assertRaises(TypeError):
            OperatingSystemActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemActiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemActiveError, attributeName, newValue)
            assert getattr(self.operatingSystemActiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemActiveError, attributeName, badValue)
            assert getattr(self.operatingSystemActiveError, attributeName) == newValue

            self.operatingSystemActiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemActiveError, attributeName, newValue)
            self.operatingSystemActiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemActiveError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemActiveError, attributeName)
            setattr(self.operatingSystemActiveError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemActiveError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemActiveError.check_attributes_conformity() == False
            assert self.operatingSystemActiveError.isConform == False
            assert str(self.operatingSystemActiveError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemActiveError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemActiveError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemActiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemActiveError.set_target_from_instance(source) == True
        assert self.operatingSystemActiveError.targetId == 55
        assert self.operatingSystemActiveError.targetClassUuid == source.uuid
        assert self.operatingSystemActiveError.targetClassName == source.className
        assert self.operatingSystemActiveError.targetClassId == 12
        assert self.operatingSystemActiveError.targetClassCode == 0x120
        assert self.operatingSystemActiveError.targetComponentName == source.componentName
        assert self.operatingSystemActiveError.targetComponentType == source.componentType
        assert self.operatingSystemActiveError.targetSystemId == source.systemId
        assert self.operatingSystemActiveError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemActiveError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemActiveError.set_target_from_instance(badSource) == False
        assert self.operatingSystemActiveError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemActiveError.set_target_from_instance(source) == False

        self.operatingSystemActiveError.lock()
        assert self.operatingSystemActiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemActiveError.set_target_from_component(source) == True
        assert self.operatingSystemActiveError.targetId == 55
        assert self.operatingSystemActiveError.targetClassUuid == source.uuid
        assert self.operatingSystemActiveError.targetClassName == source.className
        assert self.operatingSystemActiveError.targetClassId == 12
        assert self.operatingSystemActiveError.targetClassCode == 0x120
        assert self.operatingSystemActiveError.targetComponentName == source.componentName
        assert self.operatingSystemActiveError.targetComponentType == source.componentType
        assert self.operatingSystemActiveError.targetSystemId == source.systemId
        assert self.operatingSystemActiveError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemActiveError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemActiveError.set_target_from_component(badSource) == False
        assert self.operatingSystemActiveError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemActiveError.set_target_from_component(source) == False

        self.operatingSystemActiveError.lock()
        assert self.operatingSystemActiveError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemActiveError.update({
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
        assert self.operatingSystemActiveError.stateName == "isActive"
        assert self.operatingSystemActiveError.oldState == "old"
        assert self.operatingSystemActiveError.newState == "new"
        assert self.operatingSystemActiveError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemActiveError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemActiveError.targetComponentName == "new component"
        assert self.operatingSystemActiveError.targetComponentType == "soundCard"
        assert self.operatingSystemActiveError.targetSystemId == 8
        assert self.operatingSystemActiveError.targetId == 43
        assert self.operatingSystemActiveError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemActiveError.targetClassName == "NewTarget"
        assert self.operatingSystemActiveError.targetClassId == 11
        assert self.operatingSystemActiveError.targetClassCode == 257
        assert self.operatingSystemActiveError.description == "updated"

        assert self.operatingSystemActiveError.update({"unknownKey": 1}) == False
        assert self.operatingSystemActiveError.update("not_a_dict") == False
        assert self.operatingSystemActiveError.update({"readOnly": True}) == True
        assert self.operatingSystemActiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemActiveError.to_dict()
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
        assert data["checksum"] == self.operatingSystemActiveError.checksum
        assert "checksum" not in self.operatingSystemActiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemActiveError(readOnly=False)
        assert target.from_dict(self.operatingSystemActiveError.to_dict()) == True
        assert target == self.operatingSystemActiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemActiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemActiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemActiveError)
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
        assert self.operatingSystemActiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemActiveError.uuid == "restored-uuid"
        assert self.operatingSystemActiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemActiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemActiveError.checksum
        assert self.operatingSystemActiveError.restore_identity({}) == False
        assert self.operatingSystemActiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemActiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemActiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemActiveError.clone()
            assert clone.uuid != self.operatingSystemActiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemActiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemActiveError = self.build_operatingSystemActiveError(readOnly=True)
        assert lockedOperatingSystemActiveError.unlock() == True
        assert lockedOperatingSystemActiveError.instanceVersion == 2
        assert lockedOperatingSystemActiveError.unlock() == False
        assert lockedOperatingSystemActiveError.instanceVersion == 2

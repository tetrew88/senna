"""extra import"""
import json
import os
import time
import unittest
from datetime import datetime, timedelta
from unittest import mock
from freezegun import freeze_time

"""core imports"""
from classes.mainClass import *


class Test_mainClass_f(unittest.TestCase):
    """
        functional testing class of the MainClass

            test scenarios:
                1. Full lifecycle (creation -> tags -> update -> lock -> unlock -> disable/activate)
                2. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                3. Data integrity & checksum verification across transfers
                4. Time-to-live (TTL) & expiration lifecycle
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
                6. Exchange between two computers of different timezones
                7. Order of the datetimes at the end of the summer time
    """

    def setUp(self):
        self.baseData = {
            "id": 101,
            "readOnly": False,
            "classType": "deviceSensor",
            "description": "Living room temperature sensor",
            "extraData": {"unit": "celsius", "pin": 4},
            "classId": 10,
            "classLevel": 1,
            "classCode": 0x101,
            "className": "TempSensor",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Sensor class",
            "tags": ["salon", "temperature"],
            "sourceName": "node_salon",
            "timeToLive": 300,
            "priority": 2
        }
        
    def test_scenario_full_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            sensor = MainClass(**self.baseData)
            assert sensor.isConform == True
            assert sensor.id == 101
            assert sensor.instanceVersion == 1

            # Ajout et suppression de tags
            assert sensor.add_tag("rez_de_chaussee") == True
            assert sensor.have_tag("rez_de_chaussee") == True
            assert sensor.instanceVersion == 2

            assert sensor.remove_tag("temperature") == True
            assert sensor.have_tag("temperature") == False
            assert sensor.instanceVersion == 3

        # Mise à jour groupée à un instant ultérieur
        with freeze_time("2026-01-01 10:05:00"):
            assert sensor.update({"id": 102, "priority": 3, "description": "Updated sensor"}) == True
            assert sensor.id == 102
            assert sensor.priority == 3
            assert sensor.description == "Updated sensor"
            assert sensor.lastModificationDatetimeIsoFormat == "2026-01-01T10:05:00+00:00"

        # Verrouillage (readOnly) : toute modification doit être bloquée
        assert sensor.lock() == True
        assert sensor.readOnly == True

        with self.assertRaises(PermissionError):
            sensor.id = 999
        assert sensor.add_tag("blocked_tag") == False
        assert sensor.disable() == False
        assert sensor.update({"priority": 1}) == False

        # Déverrouillage puis désactivation / réactivation
        assert sensor.unlock() == True
        assert sensor.readOnly == False
        assert sensor.disable() == True
        assert sensor.isActive == False
        assert sensor.activate() == True
        assert sensor.isActive == True

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceObj = MainClass(**self.baseData)

        # 1. Conversion vers dict -> json -> bytes (simulation d'envoi réseau)
        exportedDict = sourceObj.to_dict()
        exportedJson = sourceObj.to_json()
        exportedBytes = sourceObj.to_bytes()

        assert isinstance(exportedDict, dict)
        assert isinstance(exportedJson, str)
        assert isinstance(exportedBytes, bytes)

        # 2. Reconstruction via méthodes statiques (__init_from_*)
        fromDictObj = MainClass.__init_from_dict__(exportedDict)
        fromJsonObj = MainClass.__init_from_json__(exportedJson)
        fromBytesObj = MainClass.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictObj, fromJsonObj, fromBytesObj):
            assert isinstance(reconstructed, MainClass)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceObj.id
            assert reconstructed.className == sourceObj.className
            assert reconstructed.tags == sourceObj.tags
            assert reconstructed.extraData == sourceObj.extraData

        # 3. Hydratation d'une instance existante via from_bytes (conservation de l'uuid et des dates)
        targetObj = MainClass(readOnly=False)
        assert targetObj.from_bytes(exportedBytes) == True
        assert targetObj.uuid == sourceObj.uuid
        assert targetObj.instantiationDatetimeIsoFormat == sourceObj.instantiationDatetimeIsoFormat
        assert targetObj == sourceObj

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        obj = MainClass(**self.baseData)
        transmittedDict = obj.to_dict()
        originalChecksum = transmittedDict["checksum"]

        # Vérification à la réception
        receivedObj = MainClass(readOnly=False)
        assert receivedObj.from_dict(transmittedDict) == True
        assert receivedObj.checksum == originalChecksum

        # Altération des données en transit (ex: modification de id ou extraData)
        tamperedDict = transmittedDict.copy()
        tamperedDict["id"] = 999
        tamperedObj = MainClass(readOnly=False)
        assert tamperedObj.from_dict(tamperedDict) == True
        assert tamperedObj.checksum != originalChecksum

    def test_scenario_ttl_expiration_lifecycle(self):
        with freeze_time("2026-01-01 08:00:00"):
            sessionObj = MainClass(id=50, readOnly=False, timeToLive=60)
            assert sessionObj.isExpired == False

        # Après 30 secondes : toujours valide
        with freeze_time("2026-01-01 08:00:30"):
            assert sessionObj.isExpired == False

        # Après 61 secondes : expiré
        with freeze_time("2026-01-01 08:01:01"):
            assert sessionObj.isExpired == True

            # Renouvellement du TTL via reset_timeToLive()
            assert sessionObj.reset_timeToLive() == True
            assert sessionObj.isExpired == False

        # 61 secondes après le renouvellement : de nouveau expiré
        with freeze_time("2026-01-01 08:02:02"):
            assert sessionObj.isExpired == True

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = MainClass(**self.baseData)
            cloneObj = original.clone(readOnly=False)

            # Le clone a un nouvel UUID mais exactement les mêmes attributs métier
            assert cloneObj.uuid != original.uuid
            assert cloneObj.id == original.id
            assert cloneObj != original

            # Alignement des métadonnées techniques pour vérifier l'égalité métier
            cloneObj._uuid = original.uuid
            cloneObj._instantiationDatetime = original.instantiationDatetime
            cloneObj._lastModificationDatetime = original.lastModificationDatetime
            assert cloneObj == original
            assert original.diff(cloneObj) == {}

        # Évolution du clone à un instant T+1 et extraction du diff
        with freeze_time("2026-01-01 09:10:00"):
            cloneObj.id = 202
            cloneObj.add_tag("nouveau_tag")

            differences = original.diff(cloneObj)
            assert "id" in differences
            assert differences["id"] == {"old": 101, "new": 202}
            assert "tags" in differences
            assert differences["tags"]["new"] == ["salon", "temperature", "nouveau_tag"]
            assert "instanceVersion" in differences


    """identity scenarios"""
    def build_identity_instance(self, readOnly: bool = False):
        return MainClass(
            id=1,
            classType="mainClass_identity",
            description="instance of main class_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="mainClass_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class of the core_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_scenario_transmission_then_clone(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()

        received = source

        for day in range(2, 7):
            with freeze_time(f"2026-01-0{day} 10:00:00"):
                received = MainClass.__init_from_bytes__(received.to_bytes())

        assert received == source
        assert received.checksum == source.checksum

        with freeze_time("2026-01-08 10:00:00"):
            clone = received.clone(readOnly=False)
            restoredClone = MainClass.__init_from_json__(clone.to_json())

        assert clone != source
        assert restoredClone == clone
        assert restoredClone.uuid != source.uuid


    def test_scenario_failed_loading_then_successful_loading(self):
        with freeze_time("2026-01-01 10:00:00"):
            source = self.build_identity_instance()
            target = MainClass(readOnly=False)

        checksum = target.checksum
        corrupted = source.to_dict()
        corrupted["lastModificationDatetimeIsoFormat"] = "corrupted"

        assert target.from_dict(corrupted) == False
        assert target.checksum == checksum
        assert target.from_dict(source.to_dict()) == True
        assert target.checksum == source.checksum
        assert target == source


    def test_scenario_source_data_reused_after_extraData(self):
        data = {"audit": {"history": [1]}}
        first = MainClass(extraData=data, readOnly=False)
        data["audit"]["history"].append(2)
        second = MainClass(extraData=data, readOnly=False)

        assert first.extraData != second.extraData

    def use_timezone(self, timezoneName):
        """
            put the test at the hour of another timezone, the original timezone is given back at the end of the test
        """
        if not hasattr(time, "tzset"):
            self.skipTest("this system does not allow to change the timezone of a program")

        environment = mock.patch.dict(os.environ, {"TZ": timezoneName})
        self.addCleanup(time.tzset)
        self.addCleanup(environment.stop)
        environment.start()
        time.tzset()

    def test_scenario_exchange_between_two_timezones(self):
        self.use_timezone("CET-1CEST,M3.5.0,M10.5.0/3")

        with freeze_time("2026-12-26 13:30:00"):
            source = MainClass(**self.baseData)

        assert source.strInstantiationDatetime == "26 décembre 2026, 14:30:00"
        jsonData = source.to_json()
        checksum = source.checksum

        # the other computer shows its own hour, but it is the same moment and the same checksum
        self.use_timezone("JST-9")
        received = MainClass.__init_from_json__(jsonData)

        assert received.strInstantiationDatetime == "26 décembre 2026, 22:30:00"
        assert received.instantiationDatetime == source.instantiationDatetime
        assert received.instantiationDatetimeIsoFormat == "2026-12-26T13:30:00+00:00"
        assert received.checksum == checksum == json.loads(jsonData)["checksum"]


    def test_scenario_end_of_summer_time(self):
        self.use_timezone("CET-1CEST,M3.5.0,M10.5.0/3")

        # 25 october 2026: at 03:00 it is 02:00 again, 02:30 exists two times
        with freeze_time("2026-10-25 00:30:00"):
            first = MainClass(**self.baseData)
        with freeze_time("2026-10-25 01:30:00"):
            second = MainClass(**self.baseData)

        assert first.strInstantiationDatetime == second.strInstantiationDatetime == "25 octobre 2026, 02:30:00"

        first = MainClass.__init_from_json__(first.to_json())
        second = MainClass.__init_from_json__(second.to_json())
        assert first.instantiationDatetime < second.instantiationDatetime
        assert second.instantiationDatetime - first.instantiationDatetime == timedelta(hours=1)

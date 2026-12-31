"""core imports"""
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiDevice import MultiDevice
from classes.homeAutomation.homeAutomationDevices.multiDevices.multiSensor import MultiSensor
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import MeasureSensor
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.storages.elementStorage import ElementStorage
from tests.commons.testHelpers.testStorages import *

"""names of the places used by the tests which do not need a domicile"""
KITCHEN = "kitchenId"
GARDEN = "gardenId"

class PlacesTests(DomicilesTests):
    """
        mother of the tests which use the sensors of a place
    """
    def create_measure_sensor(self, measureType: str, measure=None, placeId: str = KITCHEN, name: str = "sensor", isReachable: bool = True):
        """
            method used for create a sensor which gives a number, None: it did not answer yet
        """
        sensor = MeasureSensor(measureSensorType=measureType, homeAutomationDeviceName=name, homeAutomationDevicePlaceId=placeId, readOnly=False)

        if measure is not None:
            assert sensor.confirm_value("measure", measure) == True
        if isReachable:
            assert sensor.set_reachable() == True

        return sensor

    def create_binary_sensor(self, detectionType: str, isDetected=None, placeId: str = KITCHEN, name: str = "sensor", isReachable: bool = True):
        """
            method used for create a sensor which answers yes or no, None: it did not answer yet
        """
        sensor = BinarySensor(binarySensorType=detectionType, homeAutomationDeviceName=name, homeAutomationDevicePlaceId=placeId, readOnly=False)

        if isDetected is not None:
            assert sensor.confirm_value("detected", isDetected) == True
        if isReachable:
            assert sensor.set_reachable() == True

        return sensor

    def create_device_manager(self):
        """
            method used for create a manager of devices which keeps its devices in the memory of the program
        """
        manager = HomeAutomationDeviceManager(managerName="devices", readOnly=False)
        assert manager.open(ElementStorage(readOnly=False)) == True

        return manager

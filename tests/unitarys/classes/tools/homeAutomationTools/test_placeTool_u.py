"""extra import"""
from datetime import timedelta
import unittest

"""core imports"""
from globalValues import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.plug import Plug
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.switch import Switch
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.protocolDevices.zwaveDevice import ZwaveDevice
from classes.tools.homeAutomationTools.placeTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testPlaces import *

class Test_placeTool_u(PlacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PlaceTool

            heritage:
                PlacesTests
                CommonClassTests_u

            test list:
                creation
                is device answering
                silent device which sleeps
                get place sensors
                parts of a multi device
                get sensor measures
                get sensor detections
                convert measure
                calculate measure
                place measures
                place detections
                measuring devices which are not sensors
                place thermostats
                wanted temperature
    """

    coreClass = PlaceTool

    def setUp(self):
        PlacesTests.setUp(self)
        self.instance = PlaceTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("placeTool", "PlaceTool", True)

        with self.assertRaises(TypeError):
            PlaceTool(toolName=1)

    def test_is_device_answering(self):
        sensor = self.create_measure_sensor("temperature", 20, isReachable=False)
        assert PlaceTool.is_device_answering(sensor) == False
        assert sensor.set_reachable() == PlaceTool.is_device_answering(sensor) == True

        sensor.homeAutomationDeviceLastSeenDatetime = datetime.now(timezone.utc) - timedelta(seconds=100)
        assert PlaceTool.is_device_answering(sensor) == PlaceTool.is_device_answering(sensor, 200) == True
        assert PlaceTool.is_device_answering(sensor, 50) == False

        sensor.homeAutomationDeviceLastSeenDatetime = None
        assert PlaceTool.is_device_answering(sensor) == False

        sensor.set_reachable()
        sensor.isActive = False
        assert PlaceTool.is_device_answering(sensor) == False

    def test_is_device_answering_sleeping_device(self):
        sensor = self.create_measure_sensor("temperature", 20)
        sensor.homeAutomationDeviceLastSeenDatetime = datetime.now(timezone.utc) - timedelta(days=3)
        assert PlaceTool.is_device_answering(sensor) == False

        # it speaks every two days: three days of silence is normal
        sensor.homeAutomationDeviceProtocolDevice = ZwaveDevice(protocolDeviceIsListening=False, protocolDeviceWakeUpInterval=2 * 86400, readOnly=False)
        assert PlaceTool.is_device_answering(sensor) == True

    def test_get_place_sensors(self):
        kitchenSensor = self.create_measure_sensor("temperature", 20)
        silentSensor = self.create_binary_sensor("motion", True, isReachable=False)
        gardenSensor = self.create_measure_sensor("temperature", 5, GARDEN)
        lostSensor = self.create_measure_sensor("temperature", 5, "")
        lamp = HomeAutomationDevice(homeAutomationDevicePlaceId=KITCHEN)
        devices = [kitchenSensor, silentSensor, gardenSensor, lostSensor, lamp]

        assert PlaceTool.get_place_sensors(KITCHEN, devices) == [{"sensor": kitchenSensor, "isAnswering": True}, {"sensor": silentSensor, "isAnswering": False}]
        assert PlaceTool.get_place_sensors("unknown", devices) == PlaceTool.get_place_sensors("", devices) == PlaceTool.get_place_sensors(None, devices) == []

    def test_multi_device(self):
        indoor = self.create_measure_sensor("temperature", 20, "")
        outdoor = self.create_measure_sensor("temperature", 5, GARDEN)
        disabled = self.create_binary_sensor("motion", True, "")
        disabled.isActive = False
        station = MultiSensor(homeAutomationDevicePlaceId=KITCHEN, multiDeviceParts=[indoor, outdoor, disabled], readOnly=False)
        assert station.set_reachable() == True

        # a part without place is in the place of its device
        assert PlaceTool.get_place_measure(KITCHEN, [station], "temperature") == 20
        assert PlaceTool.get_place_measure(GARDEN, [station], "temperature") == 5
        assert PlaceTool.get_place_detections(KITCHEN, [station]) == {"motion": {"isDetected": None, "sensorsCount": 1, "answeringSensorsCount": 0}}

        # the parts are silent with their device
        assert station.set_unreachable() == True
        assert PlaceTool.get_place_measure(GARDEN, [station], "temperature") is None

    def test_get_sensor_measures(self):
        sensor = self.create_measure_sensor("temperature", 20)
        assert sensor.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="humidity", homeAutomationDeviceValueConfirmed=45, readOnly=False)) == True
        assert sensor.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="sleepDuration", homeAutomationDeviceValueConfirmed=300, readOnly=False)) == True
        assert sensor.add_value(HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="pressure", homeAutomationDeviceValueConfirmed=1000, homeAutomationDeviceValueIsSecret=True, readOnly=False)) == True
        assert PlaceTool.get_sensor_measures(sensor) == [{"type": "temperature", "value": 20, "unit": "°C"}, {"type": "humidity", "value": 45, "unit": "%"}]

        # type unknown, and sensor which does not measure
        assert PlaceTool.get_sensor_measures(self.create_measure_sensor("", 20)) == PlaceTool.get_sensor_measures(self.create_binary_sensor("motion")) == []

    def test_get_sensor_detections(self):
        sensor = self.create_binary_sensor("door", True)
        assert sensor.add_value(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="vibration", readOnly=False)) == True
        assert sensor.add_value(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="ledEnabled", homeAutomationDeviceValueConfirmed=True, readOnly=False)) == True
        assert sensor.add_value(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="smoke", homeAutomationDeviceValueIsSecret=True, readOnly=False)) == True
        assert PlaceTool.get_sensor_detections(sensor) == [{"type": "door", "isDetected": True}, {"type": "vibration", "isDetected": None}]
        assert PlaceTool.get_sensor_detections(self.create_binary_sensor("", True)) == PlaceTool.get_sensor_detections(self.create_measure_sensor("humidity")) == []

    def test_convert_measure(self):
        for value, unit, newValue, newUnit in [(68, "°F", 20, "°C"), (32, "°F", 0, "°C"), (1.5, "kW", 1500, "W"), (250, "Wh", 0.25, "kWh"), (12, "dB", 12, "dB")]:
            measure = PlaceTool.convert_measure(value, unit)
            self.assertAlmostEqual(measure["value"], newValue)
            assert measure["unit"] == newUnit

    def test_calculate_measure(self):
        def calculate(measureType, *measures):
            result = PlaceTool.calculate_measure(measureType, [{"value": value, "unit": unit} for value, unit in measures])
            return (result["value"], result["unit"])

        # average, sum, and decimals
        assert calculate("temperature", (20, "°C"), (22, "°C")) == (21, "°C")
        assert calculate("temperature", (20, "°C"), (71.6, "°F")) == (21, "°C")
        assert calculate("humidity", (40, "%"), (40, "%"), (41, "%")) == (40.33, "%")
        assert calculate("power", (100, "W"), (1.5, "kW")) == (1600, "W")

        # unknown values
        assert calculate("temperature", (20, "°C"), (None, "°C")) == (20, "°C")
        assert calculate("temperature", (0, "°C")) == (0, "°C")
        assert calculate("temperature", (None, "°F")) == calculate("temperature") == (None, "°C")

        # units which can not be mixed
        assert calculate("luminosity", (50, "%"), (300, "lx")) == (300, "lx")
        assert calculate("luminosity", (50, "%"), (70, "%")) == (60, "%")
        assert calculate("noise", (40, "dB"), (3, "sone")) == (40, "dB")

    def test_place_measures(self):
        devices = [self.create_measure_sensor("temperature", 20), self.create_measure_sensor("temperature", 22), self.create_measure_sensor("temperature", 99, isReachable=False),
                   self.create_measure_sensor("humidity", 45, isReachable=False), self.create_measure_sensor("noise", 38)]
        assert PlaceTool.get_place_measures(KITCHEN, devices) == {
            "temperature": {"value": 21, "unit": "°C", "sensorsCount": 3, "answeringSensorsCount": 2},
            "humidity": {"value": None, "unit": "%", "sensorsCount": 1, "answeringSensorsCount": 0},
            "noise": {"value": 38, "unit": "", "sensorsCount": 1, "answeringSensorsCount": 1}
        }
        assert PlaceTool.get_place_measure(KITCHEN, devices, "temperature") == 21
        assert PlaceTool.get_place_measure(KITCHEN, devices, "humidity") is PlaceTool.get_place_measure(KITCHEN, devices, "pressure") is None
        assert PlaceTool.get_place_measures(GARDEN, devices) == {}

    def test_place_detections(self):
        devices = [self.create_binary_sensor("motion", False), self.create_binary_sensor("motion", True), self.create_binary_sensor("window", False), self.create_binary_sensor("window"),
                   self.create_binary_sensor("leak", True, isReachable=False)]
        assert PlaceTool.get_place_detections(KITCHEN, devices) == {
            "motion": {"isDetected": True, "sensorsCount": 2, "answeringSensorsCount": 2},
            "window": {"isDetected": False, "sensorsCount": 2, "answeringSensorsCount": 1},
            "leak": {"isDetected": None, "sensorsCount": 1, "answeringSensorsCount": 0}
        }
        assert (PlaceTool.get_place_detection(KITCHEN, devices, "motion"), PlaceTool.get_place_detection(KITCHEN, devices, "window")) == (True, False)
        assert PlaceTool.get_place_detection(KITCHEN, devices, "leak") is PlaceTool.get_place_detection(KITCHEN, devices, "smoke") is None

    def create_thermostat(self, wantedTemperature=None, placeId: str = KITCHEN, unit: str = "°C"):
        thermostat = ThermostatController(homeAutomationDevicePlaceId=placeId, readOnly=False)
        thermostat.get_value("wantedTemperature").homeAutomationDeviceNumberValueUnit = unit
        if wantedTemperature is not None:
            assert thermostat.confirm_value("wantedTemperature", wantedTemperature) == True
        assert thermostat.set_reachable() == True

        return thermostat

    def test_measuring_devices(self):
        plugs = [Plug(homeAutomationDevicePlaceId=KITCHEN, readOnly=False) for index in range(2)]
        for plug in plugs:
            assert plug.confirm_value("power", 100) == plug.set_reachable() == True
        thermostat = self.create_thermostat(20)
        thermostat.confirm_value("temperature", 18)
        switch = Switch(homeAutomationDevicePlaceId=KITCHEN)
        devices = plugs + [thermostat, switch, self.create_measure_sensor("temperature", 20)]

        assert [PlaceTool.is_measuring_device(device) for device in devices] == [True, True, True, False, True]
        assert PlaceTool.is_measuring_device(HomeAutomationDevice()) == PlaceTool.is_measuring_device(None) == False
        # the wanted temperature is never mixed with the measured one
        assert PlaceTool.get_place_measure(KITCHEN, devices, "power") == 200
        assert PlaceTool.get_place_measure(KITCHEN, devices, "temperature") == 19

    def test_place_thermostats(self):
        thermostat = self.create_thermostat()
        part = self.create_thermostat(placeId="")
        multiDevice = MultiDevice(homeAutomationDevicePlaceId=KITCHEN, multiDeviceParts=[part], readOnly=False)
        devices = [thermostat, multiDevice, self.create_thermostat(placeId=GARDEN), self.create_measure_sensor("temperature", 20)]
        assert [device.uuid for device in PlaceTool.get_place_thermostats(KITCHEN, devices)] == [thermostat.uuid, part.uuid]
        assert PlaceTool.get_place_thermostats("", devices) == PlaceTool.get_place_thermostats(None, devices) == []

    def test_wanted_temperature(self):
        for temperature, unit, newTemperature in [(20, "°F", 68), (20, "°C", 20), (19.5, "", 19.5)]:
            assert PlaceTool.convert_wanted_temperature(temperature, unit) == newTemperature

        devices = [self.create_thermostat(20), self.create_thermostat(71.6, unit="°F"), self.create_thermostat(), self.create_thermostat(10, GARDEN)]
        assert PlaceTool.get_place_wanted_temperature(KITCHEN, devices) == 21
        assert PlaceTool.get_place_wanted_temperature(KITCHEN, [self.create_thermostat(19, unit="")]) == 19

        devices[0].set_unreachable()
        assert PlaceTool.get_place_wanted_temperature(KITCHEN, devices) == 22
        devices[1].isActive = False
        devices[2].remove_value("wantedTemperature")
        assert PlaceTool.get_place_wanted_temperature(KITCHEN, devices) is None
        assert PlaceTool.get_place_wanted_temperature(KITCHEN, []) is None

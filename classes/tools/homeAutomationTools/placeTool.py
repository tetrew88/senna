"""extra import"""
from datetime import datetime
from datetime import timezone

"""core imports"""
from globalValues import BINARY_SENSOR_TYPES
from globalValues import HOME_AUTOMATION_SILENCE_LIMIT
from globalValues import HOME_AUTOMATION_VALUE_DETECTED
from globalValues import HOME_AUTOMATION_VALUE_MEASURE
from globalValues import HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE
from globalValues import MEASURE_SENSOR_SUMMED_TYPES
from globalValues import MEASURE_SENSOR_TEMPERATURE
from globalValues import MEASURE_SENSOR_TYPES
from globalValues import MEASURE_SENSOR_UNITS
from globalValues import MEASURE_UNIT_CONVERSIONS
from globalValues import PLACE_MEASURE_DECIMALS
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import ThermostatController
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.sensors.binarySensor import BinarySensor
from classes.homeAutomation.homeAutomationDevices.sensors.measureSensor import MeasureSensor
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of place tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a place tool"

class PlaceTool(Tool):
    """
        class contained all basic information/functinality of a place tool

            it calculates what the sensors of a place (room or exterior) say: temperature, humidity, motion, open window...
                - nothing is written in the place: the answer is always the one of its sensors, now
                - several sensors: the average for a measure (the sum for power and energy), and only one sensor which detects is enough for a detection
                - a sensor which does not answer anymore is ignored. If no sensor answers, the result is None: unknown, never an old value

            a mod adds its own measure only by giving a new type to a sensor: MeasureSensor(measureSensorType="noise")

            example:
                devices = deviceManager.get_devices()

                PlaceTool.get_place_measure(kitchen.placeId, devices, MEASURE_SENSOR_TEMPERATURE)       # 21.5
                PlaceTool.get_place_detection(kitchen.placeId, devices, BINARY_SENSOR_WINDOW)           # True: a window is open
                PlaceTool.get_place_measures(kitchen.placeId, devices)
                    # {"temperature": {"value": 21.5, "unit": "°C", "sensorsCount": 2, "answeringSensorsCount": 2}}

            heritage:
                MainClass
                Tool

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    is_device_answering: method used for know if the values of a device can be trusted now (return: bool (False if it is disabled, unreachable, or silent for too long))
                    is_measuring_device: method used for know if a device gives informations about its place: a sensor, a plug which measures its consumption, a thermostat... (return: bool)
                    get_place_sensors: method used for get the sensors of a place, the parts of the MultiDevice included (return: list(dict) ([{"sensor": Sensor, "isAnswering": bool}]))
                    get_sensor_measures: method used for get what a sensor measures (return: list(dict) ([{"type": str, "value": int or float (None: unknown), "unit": str}]))
                    get_sensor_detections: method used for get what a sensor detects (return: list(dict) ([{"type": str, "isDetected": bool (None: unknown)}]))
                    convert_measure: method used for convert a measure in the unit used by the core (return: dict ({"value": int or float, "unit": str}))
                    calculate_measure: method used for calculate only one measure from the ones of several sensors (return: dict ({"value": int or float (None: unknown), "unit": str}))
                    get_place_measures: method used for get all the measures of a place (return: dict ({type: {"value": int or float (None: unknown), "unit": str, "sensorsCount": int, "answeringSensorsCount": int}}))
                    get_place_measure: method used for get one measure of a place (return: int or float (None if it is unknown))
                    get_place_detections: method used for get all the detections of a place (return: dict ({type: {"isDetected": bool (None: unknown), "sensorsCount": int, "answeringSensorsCount": int}}))
                    get_place_detection: method used for know if something is detected in a place (return: bool (None if it is unknown))
                    get_place_thermostats: method used for get the thermostats of a place, the parts of the MultiDevice included (return: list(ThermostatController))
                    convert_wanted_temperature: method used for convert a temperature in °C in the unit of a thermostat (return: int or float)
                    get_place_wanted_temperature: method used for get the temperature wanted in a place, in °C (return: int or float (None if it is unknown))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PlaceTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PlaceTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PlaceTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "placeTool", toolName: str = "PlaceTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "PlaceTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PlaceTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
                          id=id,
                          readOnly=readOnly,
                          classType=classType,
                          description=description,
                          extraData=extraData,
                          classId=classId,
                          classLevel=classLevel,
                          classCode=classCode,
                          className=className,
                          isActive=isActive,
                          instanceVersion=instanceVersion,
                          classDescription=classDescription,
                          tags=tags,
                          sourceName=sourceName,
                          timeToLive=timeToLive,
                          priority=priority
                          )
        except Exception as error:
            raise error

    ###static methods###
    """sensors methods"""
    @staticmethod
    def is_device_answering(device: HomeAutomationDevice, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for know if the values of a device can be trusted now
            (silenceLimit: duration in seconds without sign, longer for a device which sleeps, see HomeAutomationDeviceTool.get_silence_limit)

                return:
                    bool (False if it is disabled, unreachable, or silent for too long)
        """
        isAnswering = False

        if device.isActive and device.homeAutomationDeviceIsReachable and device.homeAutomationDeviceLastSeenDatetime is not None:
            silence = (datetime.now(timezone.utc) - device.homeAutomationDeviceLastSeenDatetime).total_seconds()
            isAnswering = silence <= HomeAutomationDeviceTool.get_silence_limit(device, silenceLimit)

        return isAnswering

    @staticmethod
    def is_measuring_device(device: HomeAutomationDevice):
        """
            method used for know if a device gives informations about its place: a sensor, but also a plug which measures its consumption, a thermostat...

                return:
                    bool
        """
        isMeasuring = PlaceTool.check_attribute_type_conformity(device, Sensor)

        if isMeasuring == False and PlaceTool.check_attribute_type_conformity(device, ControllableDevice):
            isMeasuring = PlaceTool.get_sensor_measures(device) != [] or PlaceTool.get_sensor_detections(device) != []

        return isMeasuring

    @staticmethod
    def get_place_sensors(placeId: str, devices: list, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for get the sensors of a place, the parts of the MultiDevice included, and the other devices which measure something, see is_measuring_device
            (devices: whole devices, given by HomeAutomationDeviceManager.get_devices. A part without place is in the place of its device)

                return:
                    list(dict) ([{"sensor": Sensor, "isAnswering": bool}])
        """
        sensors = []

        # "": a device which is not in a place, it is never the sensor of a place
        if PlaceTool.check_attribute_type_conformity(placeId, str) and placeId != "":
            for device in devices:
                isDeviceAnswering = PlaceTool.is_device_answering(device, silenceLimit)

                for sensor in [device] + HomeAutomationDeviceTool.get_device_parts(device):
                    sensorPlaceId = sensor.homeAutomationDevicePlaceId or device.homeAutomationDevicePlaceId

                    if sensorPlaceId == placeId and PlaceTool.is_measuring_device(sensor):
                        # there is only one real device: a part answers if its device answers
                        sensors.append({"sensor": sensor, "isAnswering": isDeviceAnswering and sensor.isActive})

        return sensors

    @staticmethod
    def get_sensor_measures(sensor: Sensor):
        """
            method used for get what a sensor measures: its main measure, and its other values whose key is a type of measure ("humidity"...)
            (the settings of the sensor and its secret values are not measures of the place)

                return:
                    list(dict) ([{"type": str, "value": int or float (None: unknown), "unit": str}])
        """
        measures = []

        for value in sensor.homeAutomationDeviceValues:
            measureType = ""

            if PlaceTool.check_attribute_type_conformity(value, HomeAutomationDeviceNumberValue) and value.homeAutomationDeviceValueIsSecret == False:
                if value.homeAutomationDeviceValueKey == HOME_AUTOMATION_VALUE_MEASURE and PlaceTool.check_attribute_type_conformity(sensor, MeasureSensor):
                    measureType = sensor.measureSensorType
                elif value.homeAutomationDeviceValueKey in MEASURE_SENSOR_TYPES:
                    measureType = value.homeAutomationDeviceValueKey

            if measureType != "":
                # a sensor without unit uses the usual one
                unit = value.homeAutomationDeviceNumberValueUnit or MEASURE_SENSOR_UNITS.get(measureType, "")
                measures.append({"type": measureType, "value": value.homeAutomationDeviceValueConfirmed, "unit": unit})

        return measures

    @staticmethod
    def get_sensor_detections(sensor: Sensor):
        """
            method used for get what a sensor detects: its main detection, and its other values whose key is a type of detection ("motion"...)

                return:
                    list(dict) ([{"type": str, "isDetected": bool (None: unknown)}])
        """
        detections = []

        for value in sensor.homeAutomationDeviceValues:
            detectionType = ""

            if PlaceTool.check_attribute_type_conformity(value, HomeAutomationDeviceBooleanValue) and value.homeAutomationDeviceValueIsSecret == False:
                if value.homeAutomationDeviceValueKey == HOME_AUTOMATION_VALUE_DETECTED and PlaceTool.check_attribute_type_conformity(sensor, BinarySensor):
                    detectionType = sensor.binarySensorType
                elif value.homeAutomationDeviceValueKey in BINARY_SENSOR_TYPES:
                    detectionType = value.homeAutomationDeviceValueKey

            if detectionType != "":
                detections.append({"type": detectionType, "isDetected": value.homeAutomationDeviceValueConfirmed})

        return detections

    """calculation methods"""
    @staticmethod
    def convert_measure(value, unit: str):
        """
            method used for convert a measure in the unit used by the core, see MEASURE_UNIT_CONVERSIONS in globalValues

                example:
                    68, "°F" -> {"value": 20.0, "unit": "°C"}

                return:
                    dict ({"value": int or float, "unit": str}, the same ones if the unit is not in the list)
        """
        measure = {"value": value, "unit": unit}

        if unit in MEASURE_UNIT_CONVERSIONS:
            conversion = MEASURE_UNIT_CONVERSIONS[unit]
            measure = {"value": value * conversion["factor"] + conversion["offset"], "unit": conversion["unit"]}

        return measure

    @staticmethod
    def calculate_measure(measureType: str, measures: list):
        """
            method used for calculate only one measure from the ones of several sensors: the average, or the sum (see MEASURE_SENSOR_SUMMED_TYPES in globalValues)
            (measures: list of {"value", "unit"}. Two different units can not be mixed: the usual one is kept, or the one of the first sensor)

                return:
                    dict ({"value": int or float (None: unknown), "unit": str})
        """
        usualUnit = MEASURE_SENSOR_UNITS.get(measureType, "")
        result = {"value": None, "unit": usualUnit}
        convertedMeasures = [PlaceTool.convert_measure(measure["value"], measure["unit"]) for measure in measures if measure["value"] is not None]

        if convertedMeasures != []:
            units = [measure["unit"] for measure in convertedMeasures]

            if usualUnit not in units:
                result["unit"] = units[0]

            values = [measure["value"] for measure in convertedMeasures if measure["unit"] == result["unit"]]
            total = sum(values)

            if measureType not in MEASURE_SENSOR_SUMMED_TYPES:
                total = total / len(values)

            result["value"] = round(total, PLACE_MEASURE_DECIMALS)

            # 21.0 is shown 21
            if result["value"] == int(result["value"]):
                result["value"] = int(result["value"])

        return result

    """place methods"""
    @staticmethod
    def get_place_measures(placeId: str, devices: list, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for get all the measures of a place
            (a measure whose sensors do not answer stays in the result, with None: the user sees that it is unknown)

                return:
                    dict ({type: {"value": int or float (None: unknown), "unit": str, "sensorsCount": int, "answeringSensorsCount": int}})
        """
        sensorsMeasures = {}
        placeMeasures = {}

        for placeSensor in PlaceTool.get_place_sensors(placeId, devices, silenceLimit):
            for measure in PlaceTool.get_sensor_measures(placeSensor["sensor"]):
                if placeSensor["isAnswering"] == False:
                    measure["value"] = None

                sensorsMeasures.setdefault(measure["type"], []).append(measure)

        for measureType, measures in sensorsMeasures.items():
            placeMeasures[measureType] = {
                **PlaceTool.calculate_measure(measureType, measures),
                "sensorsCount": len(measures),
                "answeringSensorsCount": len([measure for measure in measures if measure["value"] is not None])
            }

        return placeMeasures

    @staticmethod
    def get_place_measure(placeId: str, devices: list, measureType: str, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for get one measure of a place

                return:
                    int or float (None if it is unknown: no sensor of this type, or no sensor which answers)
        """
        measure = PlaceTool.get_place_measures(placeId, devices, silenceLimit).get(measureType, {"value": None})

        return measure["value"]

    @staticmethod
    def get_place_detections(placeId: str, devices: list, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for get all the detections of a place: only one sensor which detects is enough

                return:
                    dict ({type: {"isDetected": bool (None: unknown), "sensorsCount": int, "answeringSensorsCount": int}})
        """
        sensorsDetections = {}
        placeDetections = {}

        for placeSensor in PlaceTool.get_place_sensors(placeId, devices, silenceLimit):
            for detection in PlaceTool.get_sensor_detections(placeSensor["sensor"]):
                if placeSensor["isAnswering"] == False:
                    detection["isDetected"] = None

                sensorsDetections.setdefault(detection["type"], []).append(detection["isDetected"])

        for detectionType, detections in sensorsDetections.items():
            answers = [isDetected for isDetected in detections if isDetected is not None]
            isDetected = None

            if answers != []:
                isDetected = True in answers

            placeDetections[detectionType] = {"isDetected": isDetected, "sensorsCount": len(detections), "answeringSensorsCount": len(answers)}

        return placeDetections

    @staticmethod
    def get_place_detection(placeId: str, devices: list, detectionType: str, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for know if something is detected in a place: motion, open window, leak...

                return:
                    bool (None if it is unknown: no sensor of this type, or no sensor which answers)
        """
        detection = PlaceTool.get_place_detections(placeId, devices, silenceLimit).get(detectionType, {"isDetected": None})

        return detection["isDetected"]

    """thermostats methods"""
    @staticmethod
    def get_place_thermostats(placeId: str, devices: list):
        """
            method used for get the thermostats of a place, the parts of the MultiDevice included
            (devices: whole devices, given by HomeAutomationDeviceManager.get_devices. A part without place is in the place of its device)

                return:
                    list(ThermostatController)
        """
        thermostats = []

        if PlaceTool.check_attribute_type_conformity(placeId, str) and placeId != "":
            for device in devices:
                for part in [device] + HomeAutomationDeviceTool.get_device_parts(device):
                    partPlaceId = part.homeAutomationDevicePlaceId or device.homeAutomationDevicePlaceId

                    if PlaceTool.check_attribute_type_conformity(part, ThermostatController) and partPlaceId == placeId:
                        thermostats.append(part)

        return thermostats

    @staticmethod
    def convert_wanted_temperature(temperature: float, unit: str):
        """
            method used for convert a temperature in °C in the unit of a thermostat, it is the opposite of convert_measure

                example:
                    20, "°F" -> 68.0

                return:
                    int or float (the same one if the unit is not in MEASURE_UNIT_CONVERSIONS)
        """
        if unit in MEASURE_UNIT_CONVERSIONS:
            conversion = MEASURE_UNIT_CONVERSIONS[unit]
            temperature = round((temperature - conversion["offset"]) / conversion["factor"], PLACE_MEASURE_DECIMALS)

        return temperature

    @staticmethod
    def get_place_wanted_temperature(placeId: str, devices: list, silenceLimit: float = HOME_AUTOMATION_SILENCE_LIMIT):
        """
            method used for get the temperature wanted in a place, in °C: the one confirmed by its thermostats, the average if they are different
            (it is never kept in the place, like its measures)

                return:
                    int or float (None if it is unknown: no thermostat, or no thermostat which answers)
        """
        wantedTemperatures = []

        for device in devices:
            if PlaceTool.is_device_answering(device, silenceLimit):
                for thermostat in PlaceTool.get_place_thermostats(placeId, [device]):
                    value = thermostat.get_value(HOME_AUTOMATION_VALUE_WANTED_TEMPERATURE)

                    if thermostat.isActive and PlaceTool.check_attribute_type_conformity(value, HomeAutomationDeviceNumberValue):
                        unit = value.homeAutomationDeviceNumberValueUnit or MEASURE_SENSOR_UNITS[MEASURE_SENSOR_TEMPERATURE]
                        wantedTemperatures.append({"value": value.homeAutomationDeviceValueConfirmed, "unit": unit})

        return PlaceTool.calculate_measure(MEASURE_SENSOR_TEMPERATURE, wantedTemperatures)["value"]

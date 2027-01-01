"""core imports"""
from globalValues import MEASURE_MONITOR_INTERVAL
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.homeAutomation.homeAutomationManagers.homeAutomationDeviceManager import HomeAutomationDeviceManager
from classes.measureHistories.measureHistoryManager import MeasureHistoryManager
from classes.monitors.monitor import *
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool
from classes.tools.homeAutomationTools.placeTool import PlaceTool

"""basic values"""
BASIC_DESCRIPTION = "instance of measure monitor"
BASIC_CLASS_DESCRIPTION = "class which looks at the sensors regularly and gives their measures to the history"

class MeasureMonitor(Monitor):
    """
        class which looks at the sensors regularly and gives their measures to the history

            the sensors, but also the plugs, the thermostats...: all the devices which measure something, see PlaceTool.is_measuring_device
            a device which does not answer anymore is not recorded: its curve has a hole, never an old value

            example:
            monitor = MeasureMonitor(monitorName="measures", readOnly=False)
            monitor.set_device_manager(deviceManager)
            monitor.set_history_manager(MeasureHistoryManager.create_computer_manager(historyDirectory))
            monitor.start()

            at the end of the program, for write the last measures:
                monitor.stop()

            heritage:
                MainClass
                Monitor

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

                monitorName: str
                monitorInterval: int or float (in seconds)
                logFilePath: str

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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                monitor work informations (never saved: a monitor loaded from a dict is not started):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)

                measures informations:
                    deviceManager: manager of the sensors, see set_device_manager (HomeAutomationDeviceManager (None: nothing is recorded)) (readonly)
                    historyManager: manager which keeps the measures, see set_history_manager (MeasureHistoryManager (None: nothing is recorded)) (readonly)
                    monitorSensorCount: number of devices which gave a measure at the last check (int) (readonly)
                    monitorMeasureCount: number of measures recorded at the last check (int) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureMonitor)

                set methods:
                    set_device_manager: method used for give the manager of the sensors, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    set_history_manager: method used for give the manager which keeps the measures (return: bool (False if the monitor is locked, or if the value is not a manager))

                monitor manipulation methods:
                    stop: method used for stop the monitor, then write the measures which wait in the memory (return: bool (True if the monitor is stopped, False if it is locked, not started, or if the check in progress is too long))

                measure methods:
                    is_recorded: method used for know if a measure must be recorded, written again by a mod for ignore a device or a type of measure (return: bool)
                    execute_check: work of the monitor, called at each check: it records the measures of all the devices which answer (return: bool (True if all is good, False if a measure can not be recorded or if a manager is missing))
                    record_sensor: method used by execute_check for record the measures of a device, or of a part of a MultiDevice (return: tuple (number of recorded measures, False if one of them was refused))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict ({name of the operation: class of the event}))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MEASURE_MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "MeasureMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
                             monitorName=monitorName,
                             monitorInterval=monitorInterval,
                             logFilePath=logFilePath,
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

            # managers of the sensors and of the history: never saved
            self._deviceManager = None
            self._historyManager = None

            # result of the last check
            self._sensorCount = 0
            self._measureCount = 0

        except Exception as error:
            raise error

    ###Properties###
    @property
    def deviceManager(self):
        return self._deviceManager

    @deviceManager.setter
    def deviceManager(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def historyManager(self):
        return self._historyManager

    @historyManager.setter
    def historyManager(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorSensorCount(self):
        return self._sensorCount

    @monitorSensorCount.setter
    def monitorSensorCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorMeasureCount(self):
        return self._measureCount

    @monitorMeasureCount.setter
    def monitorMeasureCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_device_manager(self, deviceManager: HomeAutomationDeviceManager):
        """
            method used for give the manager of the sensors, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(deviceManager, HomeAutomationDeviceManager):
            with self._monitorLock:
                self._deviceManager = deviceManager
                success = True

        return success

    def set_history_manager(self, historyManager: MeasureHistoryManager):
        """
            method used for give the manager which keeps the measures

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(historyManager, MeasureHistoryManager):
            with self._monitorLock:
                self._historyManager = historyManager
                success = True

        return success

    """monitor manipulation methods"""
    def stop(self, timeout: float = MONITOR_STOP_TIMEOUT):
        """
            method used for stop the monitor, then write the measures which wait in the memory
            (timeout: maximum duration in seconds given to the check in progress)

                return:
                    bool (True if the monitor is stopped, False if it is locked, not started, or if the check in progress is too long)
        """
        success = Monitor.stop(self, timeout)

        if success and self._historyManager is not None:
            self._historyManager.save_measures()

        return success

    """measure methods"""
    def is_recorded(self, device: HomeAutomationDevice, measureType: str):
        """
            method used for know if a measure must be recorded, written again by a mod for ignore a device or a type of measure

                return:
                    bool
        """
        return True

    def execute_check(self):
        """
            work of the monitor, called at each check: it records the measures of all the devices which answer
            (an error on a device does not prevent the record of the others)

                return:
                    bool (True if all is good, False if a measure can not be recorded or if a manager is missing)
        """
        success = False
        sensorCount = 0
        measureCount = 0

        if self._deviceManager is not None and self._historyManager is not None:
            success = True

            for device in self._deviceManager.get_devices():
                try:
                    if PlaceTool.is_device_answering(device):
                        for sensor in [device] + HomeAutomationDeviceTool.get_device_parts(device):
                            recordedCount, isRecorded = self.record_sensor(sensor, device)
                            measureCount += recordedCount
                            sensorCount += recordedCount > 0
                            success = success and isRecorded
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    self.emit_monitor_event("failedCheck", f"{device.homeAutomationDeviceName}: {type(error).__name__}")
                    success = False

        self._sensorCount = sensorCount
        self._measureCount = measureCount

        return success

    def record_sensor(self, sensor: HomeAutomationDevice, device: HomeAutomationDevice):
        """
            method used by execute_check for record the measures of a device, or of a part of a MultiDevice
            (device: the real device, a part without place or without name uses its ones)

                return:
                    tuple (number of recorded measures, False if one of them was refused)
        """
        recordedCount = 0
        success = True

        if sensor.isActive and PlaceTool.is_measuring_device(sensor):
            for measure in PlaceTool.get_sensor_measures(sensor):
                if measure["value"] is not None and self.is_recorded(sensor, measure["type"]):
                    convertedMeasure = PlaceTool.convert_measure(measure["value"], measure["unit"])
                    isRecorded = self._historyManager.record_measure(sourceId=sensor.uuid,
                                                                     measureType=measure["type"],
                                                                     measure=convertedMeasure["value"],
                                                                     unit=convertedMeasure["unit"],
                                                                     placeId=sensor.homeAutomationDevicePlaceId or device.homeAutomationDevicePlaceId,
                                                                     sourceName=sensor.homeAutomationDeviceName or device.homeAutomationDeviceName)
                    recordedCount += isRecorded
                    success = success and isRecorded

        return (recordedCount, success)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class MeasureMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStarted import MeasureMonitorStarted
        from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStopped import MeasureMonitorStopped
        from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStartMeasureMonitor import FailedStartMeasureMonitor
        from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedStopMeasureMonitor import FailedStopMeasureMonitor
        from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorOperationErrors.failedCheckMeasures import FailedCheckMeasures

        return {
            "started": MeasureMonitorStarted,
            "stopped": MeasureMonitorStopped,
            "failedStart": FailedStartMeasureMonitor,
            "failedStop": FailedStopMeasureMonitor,
            "failedCheck": FailedCheckMeasures
        }

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                monitorSensorCount: {self.monitorSensorCount}\n\
                monitorMeasureCount: {self.monitorMeasureCount}\n")
        else:
            return NOT_CONFORM_TEXT

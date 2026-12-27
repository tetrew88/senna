"""extra import"""
import math

"""core imports"""
from globalValues import PROCESSOR_USAGE_LIMIT
from globalValues import PROCESSOR_USAGE_NORMAL_LIMIT
from globalValues import PROCESSOR_OVERLOAD_DURATION
from globalValues import PROCESSOR_TEMPERATURE_LIMIT
from globalValues import PROCESSOR_TEMPERATURE_NORMAL_LIMIT
from globalValues import RAM_USAGE_LIMIT
from globalValues import RAM_USAGE_NORMAL_LIMIT
from globalValues import RAM_FULL_LIMIT
from globalValues import STOCKAGE_USAGE_LIMIT
from globalValues import STOCKAGE_USAGE_NORMAL_LIMIT
from globalValues import STOCKAGE_FULL_LIMIT
from globalValues import PROCESSOR_USAGE_ALERT
from globalValues import PROCESSOR_TEMPERATURE_ALERT
from globalValues import RAM_USAGE_ALERT
from globalValues import RAM_FULL_ALERT
from globalValues import STOCKAGE_USAGE_ALERT
from globalValues import STOCKAGE_FULL_ALERT
from globalValues import ALERT_STARTED
from globalValues import ALERT_ENDED
from globalValues import ALERT_UNCHANGED
from classes.monitors.monitor import *
from classes.systems.mainSystem import MainSystem
from classes.systems.systemComponents.systemComponent import SystemComponent
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import ProcessorTool
from classes.tools.systemTools.systemComponentTools.systemStockageTools.systemStockageTool import SystemStockageTool
from classes.events.classEvents.classStateEvents.classStateEvent import ClassStateEvent
from classes.events.systemEvents.systemMetadataEvents.systemComponentRemoved import SystemComponentRemoved
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverloaded import ProcessorOverloaded
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLoadNormalized import ProcessorLoadNormalized
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverheated import ProcessorOverheated
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorTemperatureNormalized import ProcessorTemperatureNormalized
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageAlmostFull import SystemStockageAlmostFull
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUsageNormalized import SystemStockageUsageNormalized
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramAlmostFull import RamAlmostFull
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStateEvents.ramUsageNormalized import RamUsageNormalized
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.systemStockageFullError import SystemStockageFullError
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.ramFullError import RamFullError

"""basic values"""
BASIC_DESCRIPTION = "instance of system monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the computer and warns when a component has a problem, all is written in a log"

class SystemMonitor(Monitor):
    """
        class which watches the computer and warns when a component has a problem, all is written in a log
        (it only warns: it never stops a program and never deletes a file)
            heritage:
                MainClass
                Monitor

            example:
                monitor = SystemMonitor(monitorName="raspberry", logFilePath="logs/system.log", stockageUsageLimit=95, readOnly=False)
                monitor.start()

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

                processorUsageLimit: int or float (in %)
                processorUsageNormalLimit: int or float (in %)
                processorOverloadDuration: int or float (in seconds)
                processorTemperatureLimit: int or float (in degrees Celsius)
                processorTemperatureNormalLimit: int or float (in degrees Celsius)
                ramUsageLimit: int or float (in %)
                ramUsageNormalLimit: int or float (in %)
                ramFullLimit: int or float (in %)
                stockageUsageLimit: int or float (in %)
                stockageUsageNormalLimit: int or float (in %)
                stockageFullLimit: int or float (in %)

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

                system monitor informations:
                    processorUsageLimit: usage of the processor from which it is overloaded, in % (float (100: no alert))
                    processorUsageNormalLimit: usage of the processor under which the alert ends, in % (float)
                    processorOverloadDuration: duration of the overload before the alert, in seconds: a short peak is normal (float)
                    processorTemperatureLimit: temperature of the processor from which it is too hot, in degrees Celsius (float)
                    processorTemperatureNormalLimit: temperature of the processor under which the alert ends, in degrees Celsius (float)
                    ramUsageLimit: usage of the ram from which it is almost full, in % (float (100: no alert))
                    ramUsageNormalLimit: usage of the ram under which the alert ends, in % (float)
                    ramFullLimit: usage of the ram from which it is full, in % (float (100: no alert))
                    stockageUsageLimit: usage of a stockage from which it is almost full, in % (float (100: no alert))
                    stockageUsageNormalLimit: usage of a stockage under which the alert ends, in % (float)
                    stockageFullLimit: usage of a stockage from which it is full, in % (float (100: no alert))

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no alert):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorAlertCount: number of alerts in progress (int) (readonly)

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

            alerts:
                an alert starts when a value is higher than its limit, and ends when it is lower than its normal limit:
                    one event at the beginning, one event at the end, nothing between them
                    (two limits: a value which moves around only one limit would give an alert at each check)
                    (if the normal limit is higher than the limit, the limit is used for both)

                PROCESSOR_USAGE_ALERT: ProcessorOverloaded, then ProcessorLoadNormalized
                PROCESSOR_TEMPERATURE_ALERT: ProcessorOverheated, then ProcessorTemperatureNormalized (the temperature is given only by Linux)
                RAM_USAGE_ALERT: RamAlmostFull, then RamUsageNormalized
                RAM_FULL_ALERT: RamFullError, it ends with the previous one
                STOCKAGE_USAGE_ALERT: SystemStockageAlmostFull, then SystemStockageUsageNormalized (one alert by stockage)
                STOCKAGE_FULL_ALERT: SystemStockageFullError, it ends with the previous one (one alert by stockage)

                if a stockage is unplugged during its alert, the alert ends with SystemComponentRemoved

            (an unknown value is ignored: it starts nothing and ends nothing)
            (a stockage in read only is not watched: a cd or a system image is always full)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_number_conformity: method used for check if a value is a number, True and False are refused (return: bool)
                    check_percentage_conformity: method used for check if a value can be a percentage (return: bool)
                    check_temperature_conformity: method used for check if a value can be a limit of temperature (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SystemMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SystemMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SystemMonitor)

                check methods:
                    check_processorUsageLimit_conformity: method used for check the conformity of the processorUsageLimit attribute (return: bool)
                    check_processorUsageNormalLimit_conformity: method used for check the conformity of the processorUsageNormalLimit attribute (return: bool)
                    check_processorOverloadDuration_conformity: method used for check the conformity of the processorOverloadDuration attribute (return: bool)
                    check_processorTemperatureLimit_conformity: method used for check the conformity of the processorTemperatureLimit attribute (return: bool)
                    check_processorTemperatureNormalLimit_conformity: method used for check the conformity of the processorTemperatureNormalLimit attribute (return: bool)
                    check_ramUsageLimit_conformity: method used for check the conformity of the ramUsageLimit attribute (return: bool)
                    check_ramUsageNormalLimit_conformity: method used for check the conformity of the ramUsageNormalLimit attribute (return: bool)
                    check_ramFullLimit_conformity: method used for check the conformity of the ramFullLimit attribute (return: bool)
                    check_stockageUsageLimit_conformity: method used for check the conformity of the stockageUsageLimit attribute (return: bool)
                    check_stockageUsageNormalLimit_conformity: method used for check the conformity of the stockageUsageNormalLimit attribute (return: bool)
                    check_stockageFullLimit_conformity: method used for check the conformity of the stockageFullLimit attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                get methods:
                    get_system: method used for get the last state read of the computer (return: MainSystem (None: nothing read))
                    get_alerts: method used for get the alerts in progress (return: dict ({name of the alert: event which started it}))
                    get_stockage_alert_name: method used for get the name of the alert of a stockage (return: str)

                system check methods:
                    run_checks: method executed in the background, it does the checks until the stop (return: None)
                    execute_check: work of the monitor, called at each check (return: bool (True if there is no alert))
                    get_checks: method used for get the checks to do, written again by a mod for add its own check (return: list of methods)
                    read_system: method used for read the state of the computer (return: MainSystem)
                    get_component: method used for get a component of the last state read (return: SystemComponent (None if it is unknown))
                    get_watched_stockages: method used for get the stockages to watch (return: list of SystemStockage)
                    check_processor: method used for check the usage of the processor (return: bool (True if there is no alert))
                    check_temperature: method used for check the temperature of the processor (return: bool (True if there is no alert))
                    check_ram: method used for check the usage of the ram (return: bool (True if there is no alert))
                    check_stockages: method used for check the usage of all the stockages (return: bool (True if there is no alert))
                    check_stockage: method used for check the usage of one stockage (return: bool (True if there is no alert))

                alert methods (a mod can use them for its own checks):
                    check_value: method used for know if a value starts or ends an alert (return: str (ALERT_STARTED, ALERT_ENDED or ALERT_UNCHANGED))
                    start_alert: method used for start an alert and emit its event (return: bool (False if it is already in progress))
                    end_alert: method used for end an alert and emit its event (return: bool (False if it is not in progress))
                    check_component_value: method used for check a value of a component and start or end its alert (return: bool (True if there is no alert))
                    end_removed_stockage_alerts: method used for end the alerts of the unplugged stockages (return: list of str (paths of these stockages))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, processorUsageLimit: float = PROCESSOR_USAGE_LIMIT, processorUsageNormalLimit: float = PROCESSOR_USAGE_NORMAL_LIMIT, processorOverloadDuration: float = PROCESSOR_OVERLOAD_DURATION, processorTemperatureLimit: float = PROCESSOR_TEMPERATURE_LIMIT, processorTemperatureNormalLimit: float = PROCESSOR_TEMPERATURE_NORMAL_LIMIT, ramUsageLimit: float = RAM_USAGE_LIMIT, ramUsageNormalLimit: float = RAM_USAGE_NORMAL_LIMIT, ramFullLimit: float = RAM_FULL_LIMIT, stockageUsageLimit: float = STOCKAGE_USAGE_LIMIT, stockageUsageNormalLimit: float = STOCKAGE_USAGE_NORMAL_LIMIT, stockageFullLimit: float = STOCKAGE_FULL_LIMIT, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "SystemMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_percentage_conformity(processorUsageLimit) == False:
                raise TypeError("processorUsageLimit must be a percentage, between 0 and 100")

            if self.check_percentage_conformity(processorUsageNormalLimit) == False:
                raise TypeError("processorUsageNormalLimit must be a percentage, between 0 and 100")

            if self.check_duration_conformity(processorOverloadDuration) == False:
                raise TypeError("processorOverloadDuration must be a number of seconds, more than 0")

            if self.check_temperature_conformity(processorTemperatureLimit) == False:
                raise TypeError("processorTemperatureLimit must be a temperature in degrees Celsius, more than 0")

            if self.check_temperature_conformity(processorTemperatureNormalLimit) == False:
                raise TypeError("processorTemperatureNormalLimit must be a temperature in degrees Celsius, more than 0")

            if self.check_percentage_conformity(ramUsageLimit) == False:
                raise TypeError("ramUsageLimit must be a percentage, between 0 and 100")

            if self.check_percentage_conformity(ramUsageNormalLimit) == False:
                raise TypeError("ramUsageNormalLimit must be a percentage, between 0 and 100")

            if self.check_percentage_conformity(ramFullLimit) == False:
                raise TypeError("ramFullLimit must be a percentage, between 0 and 100")

            if self.check_percentage_conformity(stockageUsageLimit) == False:
                raise TypeError("stockageUsageLimit must be a percentage, between 0 and 100")

            if self.check_percentage_conformity(stockageUsageNormalLimit) == False:
                raise TypeError("stockageUsageNormalLimit must be a percentage, between 0 and 100")

            if self.check_percentage_conformity(stockageFullLimit) == False:
                raise TypeError("stockageFullLimit must be a percentage, between 0 and 100")

            self._processorUsageLimit = float(processorUsageLimit)
            self._processorUsageNormalLimit = float(processorUsageNormalLimit)
            self._processorOverloadDuration = float(processorOverloadDuration)
            self._processorTemperatureLimit = float(processorTemperatureLimit)
            self._processorTemperatureNormalLimit = float(processorTemperatureNormalLimit)
            self._ramUsageLimit = float(ramUsageLimit)
            self._ramUsageNormalLimit = float(ramUsageNormalLimit)
            self._ramFullLimit = float(ramFullLimit)
            self._stockageUsageLimit = float(stockageUsageLimit)
            self._stockageUsageNormalLimit = float(stockageUsageNormalLimit)
            self._stockageFullLimit = float(stockageFullLimit)

            # last state read of the computer: never saved
            self._system = None

            # {name of the alert: event which started it}
            self._alerts = {}

            # {name of the alert: value at the last check}
            self._lastValues = {}

            # {name of the alert: moment from which the value is higher than its limit}
            self._limitStartTimes = {}

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_number_conformity(number):
        """
            method used for check if a value is a number (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        numberIsConform = False

        if MainClass.check_attribute_type_conformity(number, (int, float)) and MainClass.check_attribute_type_conformity(number, bool) == False:
            # isfinite: the infinite and "not a number" are refused
            if math.isfinite(number):
                numberIsConform = True

        return numberIsConform

    @staticmethod
    def check_percentage_conformity(percentage):
        """
            method used for check if a value can be a percentage: between 0 and 100

                return:
                    bool
        """
        percentageIsConform = False

        if SystemMonitor.check_number_conformity(percentage) and 0 <= percentage <= 100:
            percentageIsConform = True

        return percentageIsConform

    @staticmethod
    def check_temperature_conformity(temperature):
        """
            method used for check if a value can be a limit of temperature: more than 0 degree Celsius

                return:
                    bool
        """
        temperatureIsConform = False

        if SystemMonitor.check_number_conformity(temperature) and temperature > 0:
            temperatureIsConform = True

        return temperatureIsConform

    ###Properties###
    @property
    def processorUsageLimit(self):
        return self._processorUsageLimit

    @processorUsageLimit.setter
    def processorUsageLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._processorUsageLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("processorUsageLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorUsageNormalLimit(self):
        return self._processorUsageNormalLimit

    @processorUsageNormalLimit.setter
    def processorUsageNormalLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._processorUsageNormalLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("processorUsageNormalLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorOverloadDuration(self):
        return self._processorOverloadDuration

    @processorOverloadDuration.setter
    def processorOverloadDuration(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._processorOverloadDuration = float(value)
                self.update_update_informations()
            else:
                raise TypeError("processorOverloadDuration must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorTemperatureLimit(self):
        return self._processorTemperatureLimit

    @processorTemperatureLimit.setter
    def processorTemperatureLimit(self, value):
        if self.readOnly == False:
            if self.check_temperature_conformity(value):
                self._processorTemperatureLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("processorTemperatureLimit must be a temperature in degrees Celsius, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorTemperatureNormalLimit(self):
        return self._processorTemperatureNormalLimit

    @processorTemperatureNormalLimit.setter
    def processorTemperatureNormalLimit(self, value):
        if self.readOnly == False:
            if self.check_temperature_conformity(value):
                self._processorTemperatureNormalLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("processorTemperatureNormalLimit must be a temperature in degrees Celsius, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def ramUsageLimit(self):
        return self._ramUsageLimit

    @ramUsageLimit.setter
    def ramUsageLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._ramUsageLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("ramUsageLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def ramUsageNormalLimit(self):
        return self._ramUsageNormalLimit

    @ramUsageNormalLimit.setter
    def ramUsageNormalLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._ramUsageNormalLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("ramUsageNormalLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def ramFullLimit(self):
        return self._ramFullLimit

    @ramFullLimit.setter
    def ramFullLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._ramFullLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("ramFullLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageUsageLimit(self):
        return self._stockageUsageLimit

    @stockageUsageLimit.setter
    def stockageUsageLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._stockageUsageLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("stockageUsageLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageUsageNormalLimit(self):
        return self._stockageUsageNormalLimit

    @stockageUsageNormalLimit.setter
    def stockageUsageNormalLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._stockageUsageNormalLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("stockageUsageNormalLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def stockageFullLimit(self):
        return self._stockageFullLimit

    @stockageFullLimit.setter
    def stockageFullLimit(self, value):
        if self.readOnly == False:
            if self.check_percentage_conformity(value):
                self._stockageFullLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("stockageFullLimit must be a percentage, between 0 and 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def monitorAlertCount(self):
        return len(self._alerts)

    @monitorAlertCount.setter
    def monitorAlertCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_processorUsageLimit_conformity(self):
        """
            method used for check the processorUsageLimit attribute conformity

                return:
                    bool
        """
        processorUsageLimitIsConform = False

        if self.check_attribute_type_conformity(self.processorUsageLimit, float) and self.check_percentage_conformity(self.processorUsageLimit):
            processorUsageLimitIsConform = True

        return processorUsageLimitIsConform

    def check_processorUsageNormalLimit_conformity(self):
        """
            method used for check the processorUsageNormalLimit attribute conformity

                return:
                    bool
        """
        processorUsageNormalLimitIsConform = False

        if self.check_attribute_type_conformity(self.processorUsageNormalLimit, float) and self.check_percentage_conformity(self.processorUsageNormalLimit):
            processorUsageNormalLimitIsConform = True

        return processorUsageNormalLimitIsConform

    def check_processorOverloadDuration_conformity(self):
        """
            method used for check the processorOverloadDuration attribute conformity

                return:
                    bool
        """
        processorOverloadDurationIsConform = False

        if self.check_attribute_type_conformity(self.processorOverloadDuration, float) and self.check_duration_conformity(self.processorOverloadDuration):
            processorOverloadDurationIsConform = True

        return processorOverloadDurationIsConform

    def check_processorTemperatureLimit_conformity(self):
        """
            method used for check the processorTemperatureLimit attribute conformity

                return:
                    bool
        """
        processorTemperatureLimitIsConform = False

        if self.check_attribute_type_conformity(self.processorTemperatureLimit, float) and self.check_temperature_conformity(self.processorTemperatureLimit):
            processorTemperatureLimitIsConform = True

        return processorTemperatureLimitIsConform

    def check_processorTemperatureNormalLimit_conformity(self):
        """
            method used for check the processorTemperatureNormalLimit attribute conformity

                return:
                    bool
        """
        processorTemperatureNormalLimitIsConform = False

        if self.check_attribute_type_conformity(self.processorTemperatureNormalLimit, float) and self.check_temperature_conformity(self.processorTemperatureNormalLimit):
            processorTemperatureNormalLimitIsConform = True

        return processorTemperatureNormalLimitIsConform

    def check_ramUsageLimit_conformity(self):
        """
            method used for check the ramUsageLimit attribute conformity

                return:
                    bool
        """
        ramUsageLimitIsConform = False

        if self.check_attribute_type_conformity(self.ramUsageLimit, float) and self.check_percentage_conformity(self.ramUsageLimit):
            ramUsageLimitIsConform = True

        return ramUsageLimitIsConform

    def check_ramUsageNormalLimit_conformity(self):
        """
            method used for check the ramUsageNormalLimit attribute conformity

                return:
                    bool
        """
        ramUsageNormalLimitIsConform = False

        if self.check_attribute_type_conformity(self.ramUsageNormalLimit, float) and self.check_percentage_conformity(self.ramUsageNormalLimit):
            ramUsageNormalLimitIsConform = True

        return ramUsageNormalLimitIsConform

    def check_ramFullLimit_conformity(self):
        """
            method used for check the ramFullLimit attribute conformity

                return:
                    bool
        """
        ramFullLimitIsConform = False

        if self.check_attribute_type_conformity(self.ramFullLimit, float) and self.check_percentage_conformity(self.ramFullLimit):
            ramFullLimitIsConform = True

        return ramFullLimitIsConform

    def check_stockageUsageLimit_conformity(self):
        """
            method used for check the stockageUsageLimit attribute conformity

                return:
                    bool
        """
        stockageUsageLimitIsConform = False

        if self.check_attribute_type_conformity(self.stockageUsageLimit, float) and self.check_percentage_conformity(self.stockageUsageLimit):
            stockageUsageLimitIsConform = True

        return stockageUsageLimitIsConform

    def check_stockageUsageNormalLimit_conformity(self):
        """
            method used for check the stockageUsageNormalLimit attribute conformity

                return:
                    bool
        """
        stockageUsageNormalLimitIsConform = False

        if self.check_attribute_type_conformity(self.stockageUsageNormalLimit, float) and self.check_percentage_conformity(self.stockageUsageNormalLimit):
            stockageUsageNormalLimitIsConform = True

        return stockageUsageNormalLimitIsConform

    def check_stockageFullLimit_conformity(self):
        """
            method used for check the stockageFullLimit attribute conformity

                return:
                    bool
        """
        stockageFullLimitIsConform = False

        if self.check_attribute_type_conformity(self.stockageFullLimit, float) and self.check_percentage_conformity(self.stockageFullLimit):
            stockageFullLimitIsConform = True

        return stockageFullLimitIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Monitor.check_attributes_conformity(self):
            if (self.check_processorUsageLimit_conformity()
                    and self.check_processorUsageNormalLimit_conformity()
                    and self.check_processorOverloadDuration_conformity()
                    and self.check_processorTemperatureLimit_conformity()
                    and self.check_processorTemperatureNormalLimit_conformity()
                    and self.check_ramUsageLimit_conformity()
                    and self.check_ramUsageNormalLimit_conformity()
                    and self.check_ramFullLimit_conformity()
                    and self.check_stockageUsageLimit_conformity()
                    and self.check_stockageUsageNormalLimit_conformity()
                    and self.check_stockageFullLimit_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """get methods"""
    def get_system(self):
        """
            method used for get the last state read of the computer: a new instance at each check, the monitor never changes the previous ones

                return:
                    MainSystem (None if nothing was read)
        """
        return self._system

    def get_alerts(self):
        """
            method used for get the alerts in progress

                return:
                    dict ({name of the alert: event which started it})
        """
        # copy: the monitor can start or end an alert at the same time
        return self._alerts.copy()

    def get_stockage_alert_name(self, alertName: str, stockagePath: str):
        """
            method used for get the name of the alert of a stockage: each stockage has its own alerts
            (alertName: STOCKAGE_USAGE_ALERT or STOCKAGE_FULL_ALERT)

                return:
                    str (example: "stockageUsage: /home")
        """
        return f"{alertName}: {stockagePath}"

    """system check methods"""
    def run_checks(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it does the checks until the stop

                return:
                    None
        """
        # the monitor was stopped before: the time without check is not a time of overload
        with self._monitorLock:
            self._limitStartTimes = {}

        Monitor.run_checks(self, stopRequest)

    def execute_check(self):
        """
            work of the monitor, called at each check: the computer is read one time, then each check uses this state
            (an error in a check does not prevent the others)

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            self.read_system()

            for check in self.get_checks():
                try:
                    if check() == False:
                        success = False
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    # (getattr: some checks of a mod can have no name)
                    self.emit_monitor_event("failedCheck", f"{getattr(check, '__name__', 'check')}: {type(error).__name__}")
                    success = False

        return success

    def get_checks(self):
        """
            method used for get the checks to do: written again by a mod for add its own check

                example:
                    class MyMonitor(SystemMonitor):
                        def get_checks(self):
                            return [*SystemMonitor.get_checks(self), self.check_fan]

                return:
                    list of methods (each one returns True if all is good)
        """
        return [self.check_processor, self.check_temperature, self.check_ram, self.check_stockages]

    def read_system(self):
        """
            method used for read the state of the computer (the usage of the processor is measured during PROCESSOR_MEASURE_DURATION)

                return:
                    MainSystem
        """
        self._system = MainSystem(sourceName=self.sourceName)

        return self._system

    def get_component(self, componentKey: str):
        """
            method used for get a component of the last state read, the computer is read if it was never done
            (componentKey: key of systemComponents, example: "processor")

                return:
                    SystemComponent, or list of SystemComponent for "stockages" (None if it is unknown)
        """
        if self._system is None:
            self.read_system()

        return self._system.systemComponents.get(componentKey)

    def get_watched_stockages(self):
        """
            method used for get the stockages to watch: written again by a mod for ignore some of them
            (the stockages in read only are ignored: a cd or a system image is always full)

                return:
                    list of SystemStockage
        """
        watchedStockages = []

        for stockage in self.get_component("stockages") or []:
            if SystemStockageTool.is_stockage_read_only(stockage.folderPath) == False:
                watchedStockages.append(stockage)

        return watchedStockages

    def check_processor(self):
        """
            method used for check the usage of the processor: the alert starts if it is overloaded during processorOverloadDuration

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            processor = self.get_component("processor")

            if processor is not None:
                success = self.check_component_value(PROCESSOR_USAGE_ALERT, processor, "processorUsagePercentage", processor.processorUsagePercentage,
                                                     self.processorUsageLimit, self.processorUsageNormalLimit,
                                                     ProcessorOverloaded, ProcessorLoadNormalized, duration=self.processorOverloadDuration)

        return success

    def check_temperature(self):
        """
            method used for check the temperature of the processor (given only by Linux, ignored on the other systems)

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            processor = self.get_component("processor")

            if processor is not None:
                success = self.check_component_value(PROCESSOR_TEMPERATURE_ALERT, processor, "processorTemperature", ProcessorTool.get_processor_temperature(),
                                                     self.processorTemperatureLimit, self.processorTemperatureNormalLimit,
                                                     ProcessorOverheated, ProcessorTemperatureNormalized)

        return success

    def check_ram(self):
        """
            method used for check the usage of the ram: almost full, then full

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            ram = self.get_component("ram")

            if ram is not None:
                # only one event for the end of the two alerts
                fullEndClass = RamUsageNormalized

                if RAM_USAGE_ALERT in self._alerts:
                    fullEndClass = None

                usageIsGood = self.check_component_value(RAM_USAGE_ALERT, ram, "stockageUsagePercentage", ram.stockageUsagePercentage,
                                                         self.ramUsageLimit, self.ramUsageNormalLimit, RamAlmostFull, RamUsageNormalized)
                isNotFull = self.check_component_value(RAM_FULL_ALERT, ram, "stockageUsagePercentage", ram.stockageUsagePercentage,
                                                       self.ramFullLimit, self.ramUsageNormalLimit, RamFullError, fullEndClass)
                success = usageIsGood and isNotFull

        return success

    def check_stockages(self):
        """
            method used for check the usage of all the stockages, and end the alerts of the unplugged ones

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            self.end_removed_stockage_alerts()

            for stockage in self.get_watched_stockages():
                if self.check_stockage(stockage) == False:
                    success = False

        return success

    def check_stockage(self, stockage: SystemComponent):
        """
            method used for check the usage of one stockage: almost full, then full

                return:
                    bool (True if there is no alert)
        """
        with self._monitorLock:
            stockagePath = stockage.folderPath
            usageAlertName = self.get_stockage_alert_name(STOCKAGE_USAGE_ALERT, stockagePath)
            fullAlertName = self.get_stockage_alert_name(STOCKAGE_FULL_ALERT, stockagePath)

            # only one event for the end of the two alerts
            fullEndClass = SystemStockageUsageNormalized

            if usageAlertName in self._alerts:
                fullEndClass = None

            usageIsGood = self.check_component_value(usageAlertName, stockage, "stockageUsagePercentage", stockage.stockageUsagePercentage,
                                                     self.stockageUsageLimit, self.stockageUsageNormalLimit,
                                                     SystemStockageAlmostFull, SystemStockageUsageNormalized, subEvent=stockagePath)
            isNotFull = self.check_component_value(fullAlertName, stockage, "stockageUsagePercentage", stockage.stockageUsagePercentage,
                                                   self.stockageFullLimit, self.stockageUsageNormalLimit,
                                                   SystemStockageFullError, fullEndClass, subEvent=stockagePath)

        return usageIsGood and isNotFull

    """alert methods"""
    def check_value(self, alertName: str, value: float, limit: float, normalLimit: float, duration: float = 0):
        """
            method used for know if a value starts or ends an alert, start_alert or end_alert must be called after
                - value: a negative value is unknown, it is ignored
                - duration: duration in seconds during which the value must be higher than the limit, 0 for start the alert immediately

                example (check of a mod):
                    change = self.check_value("fan", speed, 3000, 2500)

                    if change == ALERT_STARTED:
                        self.start_alert("fan", Event(event="fan too fast"))
                    elif change == ALERT_ENDED:
                        self.end_alert("fan", Event(event="fan speed normalized"))

                return:
                    str (ALERT_STARTED, ALERT_ENDED or ALERT_UNCHANGED)
        """
        change = ALERT_UNCHANGED

        with self._monitorLock:
            if value >= 0:
                if alertName in self._alerts:
                    if value < min(limit, normalLimit):
                        change = ALERT_ENDED

                elif value > limit:
                    # monotonic: clock which never goes back, even if the hour of the computer is changed
                    now = time.monotonic()
                    startTime = self._limitStartTimes.setdefault(alertName, now)

                    if now - startTime >= duration:
                        change = ALERT_STARTED

                else:
                    # the value came back under its limit: the duration starts again from 0
                    self._limitStartTimes.pop(alertName, None)

        return change

    def start_alert(self, alertName: str, event: Event):
        """
            method used for start an alert and emit its event

                return:
                    bool (False if the alert is already in progress)
        """
        success = False

        with self._monitorLock:
            if alertName not in self._alerts:
                # before the event: on_event already sees the alert in get_alerts
                self._alerts[alertName] = event
                self._limitStartTimes.pop(alertName, None)
                self.emit_event(event)
                success = True

        return success

    def end_alert(self, alertName: str, event: Event = None):
        """
            method used for end an alert and emit its event
            (event: None for end the alert without event)

                return:
                    bool (False if the alert is not in progress)
        """
        success = False

        with self._monitorLock:
            if alertName in self._alerts:
                self._alerts.pop(alertName)

                if event is not None:
                    self.emit_event(event)

                success = True

        return success

    def check_component_value(self, alertName: str, component: SystemComponent, stateName: str, value: float, limit: float, normalLimit: float, startClass, endClass, subEvent: str = "", duration: float = 0):
        """
            method used for check a value of a component, and start or end its alert
                - stateName: name of the value, written in the event
                - startClass, endClass: classes of the events of the beginning and of the end of the alert (endClass: None for no event)

                return:
                    bool (True if there is no alert)
        """
        with self._monitorLock:
            change = self.check_value(alertName, value, limit, normalLimit, duration)
            eventClass = None

            if change == ALERT_STARTED:
                eventClass = startClass
            elif change == ALERT_ENDED:
                eventClass = endClass

            event = None

            if eventClass is not None:
                oldState = ""

                if alertName in self._lastValues:
                    oldState = str(self._lastValues[alertName])

                event = eventClass(stateName=stateName, oldState=oldState, newState=str(value), subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
                event.set_target_from_component(component)

            # unknown value: the last known one is kept
            if value >= 0:
                self._lastValues[alertName] = value

            if change == ALERT_STARTED:
                self.start_alert(alertName, event)
            elif change == ALERT_ENDED:
                self.end_alert(alertName, event)

            return alertName not in self._alerts

    def end_removed_stockage_alerts(self):
        """
            method used for end the alerts of the unplugged stockages: their usage will never be normal again

                return:
                    list of str (paths of these stockages)
        """
        removedPaths = []

        with self._monitorLock:
            stockages = self.get_component("stockages")

            # no stockage at all: the computer did not answer, nothing is unplugged
            if stockages:
                knownAlertNames = []

                for stockage in stockages:
                    knownAlertNames.append(self.get_stockage_alert_name(STOCKAGE_USAGE_ALERT, stockage.folderPath))
                    knownAlertNames.append(self.get_stockage_alert_name(STOCKAGE_FULL_ALERT, stockage.folderPath))

                # list: a copy, the values are removed during the loop
                for alertName in list(self._lastValues.keys()):
                    if alertName.startswith((f"{STOCKAGE_USAGE_ALERT}: ", f"{STOCKAGE_FULL_ALERT}: ")) and alertName not in knownAlertNames:
                        self._lastValues.pop(alertName)
                        self._limitStartTimes.pop(alertName, None)

                        if self.end_alert(alertName):
                            stockagePath = alertName.split(": ", 1)[1]

                            # a full stockage has two alerts: only one event
                            if stockagePath not in removedPaths:
                                removedPaths.append(stockagePath)

                for stockagePath in removedPaths:
                    event = SystemComponentRemoved(subEvent=stockagePath, sourceName=self.sourceName, readOnly=False)
                    event.set_target_from_system(self._system)
                    self.emit_event(event)

        return removedPaths

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class SystemMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStarted import SystemMonitorStarted
        from classes.events.monitorEvents.systemMonitorEvents.systemMonitorOperationEvents.systemMonitorStopped import SystemMonitorStopped
        from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStartSystemMonitor import FailedStartSystemMonitor
        from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStopSystemMonitor import FailedStopSystemMonitor
        from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedCheckSystem import FailedCheckSystem

        return {
            "started": SystemMonitorStarted,
            "stopped": SystemMonitorStopped,
            "failedStart": FailedStartSystemMonitor,
            "failedStop": FailedStopSystemMonitor,
            "failedCheck": FailedCheckSystem
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the value which started or ended the alert

                return:
                    str (example: "ram almost full (92.5 %)")
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, ClassStateEvent):
            if event.stateName == "processorTemperature":
                text = f"{text} ({event.newState} °C)"
            elif event.stateName in ("processorUsagePercentage", "stockageUsagePercentage"):
                text = f"{text} ({event.newState} %)"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        # RamAlmostFull is also a SystemStockageAlmostFull
        if self.check_attribute_type_conformity(event, (ProcessorOverloaded, ProcessorOverheated, SystemStockageAlmostFull)):
            level = "WARNING"

        return level

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next check, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "processorUsageLimit":
                        self.processorUsageLimit = updateData[key]
                        success = True

                    elif key == "processorUsageNormalLimit":
                        self.processorUsageNormalLimit = updateData[key]
                        success = True

                    elif key == "processorOverloadDuration":
                        self.processorOverloadDuration = updateData[key]
                        success = True

                    elif key == "processorTemperatureLimit":
                        self.processorTemperatureLimit = updateData[key]
                        success = True

                    elif key == "processorTemperatureNormalLimit":
                        self.processorTemperatureNormalLimit = updateData[key]
                        success = True

                    elif key == "ramUsageLimit":
                        self.ramUsageLimit = updateData[key]
                        success = True

                    elif key == "ramUsageNormalLimit":
                        self.ramUsageNormalLimit = updateData[key]
                        success = True

                    elif key == "ramFullLimit":
                        self.ramFullLimit = updateData[key]
                        success = True

                    elif key == "stockageUsageLimit":
                        self.stockageUsageLimit = updateData[key]
                        success = True

                    elif key == "stockageUsageNormalLimit":
                        self.stockageUsageNormalLimit = updateData[key]
                        success = True

                    elif key == "stockageFullLimit":
                        self.stockageFullLimit = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Monitor.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the state of the computer and the alerts are not given: only the settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Monitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'processorUsageLimit': self.processorUsageLimit,
                    'processorUsageNormalLimit': self.processorUsageNormalLimit,
                    'processorOverloadDuration': self.processorOverloadDuration,
                    'processorTemperatureLimit': self.processorTemperatureLimit,
                    'processorTemperatureNormalLimit': self.processorTemperatureNormalLimit,
                    'ramUsageLimit': self.ramUsageLimit,
                    'ramUsageNormalLimit': self.ramUsageNormalLimit,
                    'ramFullLimit': self.ramFullLimit,
                    'stockageUsageLimit': self.stockageUsageLimit,
                    'stockageUsageNormalLimit': self.stockageUsageNormalLimit,
                    'stockageFullLimit': self.stockageFullLimit
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.processorUsageLimit = data['processorUsageLimit']
                    self.processorUsageNormalLimit = data['processorUsageNormalLimit']
                    self.processorOverloadDuration = data['processorOverloadDuration']
                    self.processorTemperatureLimit = data['processorTemperatureLimit']
                    self.processorTemperatureNormalLimit = data['processorTemperatureNormalLimit']
                    self.ramUsageLimit = data['ramUsageLimit']
                    self.ramUsageNormalLimit = data['ramUsageNormalLimit']
                    self.ramFullLimit = data['ramFullLimit']
                    self.stockageUsageLimit = data['stockageUsageLimit']
                    self.stockageUsageNormalLimit = data['stockageUsageNormalLimit']
                    self.stockageFullLimit = data['stockageFullLimit']

                    if Monitor.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                processorUsageLimit: {self.processorUsageLimit}\n\
                processorUsageNormalLimit: {self.processorUsageNormalLimit}\n\
                processorOverloadDuration: {self.processorOverloadDuration}\n\
                processorTemperatureLimit: {self.processorTemperatureLimit}\n\
                processorTemperatureNormalLimit: {self.processorTemperatureNormalLimit}\n\
                ramUsageLimit: {self.ramUsageLimit}\n\
                ramUsageNormalLimit: {self.ramUsageNormalLimit}\n\
                ramFullLimit: {self.ramFullLimit}\n\
                stockageUsageLimit: {self.stockageUsageLimit}\n\
                stockageUsageNormalLimit: {self.stockageUsageNormalLimit}\n\
                stockageFullLimit: {self.stockageFullLimit}\n\
                monitorAlertCount: {self.monitorAlertCount}\n")
        else:
            return NOT_CONFORM_TEXT

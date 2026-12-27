"""extra import"""
import json
import platform
import subprocess

import psutil

"""core imports"""
from globalValues import MACOS_COMMAND_TIMEOUT
from globalValues import PROCESSOR_MEASURE_DURATION
from globalValues import PROCESSOR_SENSOR_NAMES
from globalValues import PROCESSOR_FILE_PATH
from globalValues import COMPATIBLE_FILE_PATH
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import OperatingSystemTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of processor tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a processor tool"

class ProcessorTool(Tool):
    """
        class contained all basic information/functionality of a processor tool:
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
                    toolType: category/type of the tool (str: processorTool)
                    toolName: name of the tool (str: ProcessorTool)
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
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict (return: ProcessorTool)
                        __init_from_json__: method used for initialize the class from json value (return: ProcessorTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: ProcessorTool)

                    identity methods:
                        get_processor_name: method used for get the commercial name of the processor: "Intel(R) Core(TM) i7-9700K CPU @ 3.60GHz" (return: str (technical name if the commercial name is unknown, "" if nothing is known))
                        read_windows_processor_name: method used for read the commercial name of the processor in the registry of Windows (nothing is changed in it) (return: str ("" if the name is not found))
                        read_linux_processor_name: method used for read the commercial name of the processor in the file /proc/cpuinfo of Linux (return: str ("" if the name is not found))
                        read_raspberry_processor_name: method used for read the name of the processor of a Raspberry Pi (return: str)
                        read_macos_processor_name: method used for read the commercial name of the processor with the sysctl command of macOS (return: str)
                        get_processor_core_count: method used for get the number of physical cores of the processor (return: int (-1 if the number is unknown))
                        get_processor_thread_count: method used for get the number of threads of the processor (tasks which it can do at the same time) (return: int (-1 if the number is unknown))

                    frequency methods:
                        get_processor_max_frequency: method used for get the maximum frequency of the processor, in MHz (return: float (-1.0 if the frequency is unknown))
                        get_processor_min_frequency: method used for get the minimum frequency of the processor, in MHz (return: float (-1.0 if the frequency is unknown))
                        get_processor_current_frequency: method used for get the current frequency of the processor, in MHz (return: float (-1.0 if the frequency is unknown))

                    usage methods:
                        get_processor_usage_percentage: method used for measure the usage of the processor, the program waits during the measure (in seconds) (return: float between 0 and 100 (-1.0 if the usage is unknown or if the duration is not usable))
                        get_processor_usage_by_thread: method used for measure the usage of each thread of the processor, the program waits during the measure (in seconds) (return: list of float ([] if the usage is unknown or if the duration is not usable))
                        get_processor_temperature: method used for get the temperature of the processor in degrees Celsius (given only by Linux) (return: float (-1.0 if the temperature is unknown))

                    informations methods:
                        get_processor_informations: method used for get all the informations of the processor in one time (return: dict (name, maxFrequency, minFrequency, currentFrequency, usagePercentage, coreCount, threadCount))
    """

    def __init__(self, toolId: int = 1, toolType: str = "processorTool", toolName: str = "ProcessorTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "ProcessorTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProcessorTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """init methods"""
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    ProcessorTool
        """
        self = False

        try:
            if ProcessorTool.check_attribute_type_conformity(data, dict):
                try:
                    self = ProcessorTool(
                        id=data["id"],
                        toolId=data["toolId"],
                        toolType=data["toolType"],
                        toolName=data["toolName"],
                        toolVersion=data["toolVersion"],
                        toolConfig=data["toolConfig"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    ProcessorTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = ProcessorTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    ProcessorTool
        """
        self = dictData = False

        try:
            if ProcessorTool.check_attribute_type_conformity(data, bytes):
                self = ProcessorTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """identity methods"""
    @staticmethod
    def get_processor_name():
        """
            method used for get the commercial name of the processor: "Intel(R) Core(TM) i7-9700K CPU @ 3.60GHz"

                return:
                    str (technical name if the commercial name is unknown, "" if nothing is known)
        """
        processorName = ""

        if OperatingSystemTool.is_windows():
            processorName = ProcessorTool.read_windows_processor_name()

        elif OperatingSystemTool.is_linux():
            processorName = ProcessorTool.read_linux_processor_name()

        elif OperatingSystemTool.is_macos():
            processorName = ProcessorTool.read_macos_processor_name()

        if processorName == "":
            try:
                processorName = platform.processor()
            except Exception:
                processorName = ""

        # some systems give no name (example: Linux on some card computers): type of machine
        if processorName == "":
            try:
                processorName = platform.machine()
            except Exception:
                processorName = ""

        return processorName

    @staticmethod
    def read_windows_processor_name():
        """
            method used for read the commercial name of the processor in the registry of Windows (nothing is changed in it)

                return:
                    str ("" if the name is not found)
        """
        processorName = ""

        try:
            # this module exists only on Windows
            import winreg

            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as processorKey:
                processorName = str(winreg.QueryValueEx(processorKey, "ProcessorNameString")[0]).strip()
        except Exception:
            processorName = ""

        return processorName

    @staticmethod
    def read_linux_processor_name():
        """
            method used for read the commercial name of the processor in the file /proc/cpuinfo of Linux

                return:
                    str ("" if the name is not found)
        """
        processorName = ""

        for line in OperatingSystemTool.read_system_file(PROCESSOR_FILE_PATH).splitlines():
            if line.startswith("model name") and ":" in line:
                processorName = line.split(":", 1)[1].strip()
                break

        if processorName == "":
            processorName = ProcessorTool.read_raspberry_processor_name()

        return processorName

    @staticmethod
    def read_raspberry_processor_name():
        """
            method used for read the name of the processor of a Raspberry Pi: "BCM2712" (its 64 bits systems do not write it in /proc/cpuinfo)

                return:
                    str ("" if the computer is not a Raspberry Pi)
        """
        processorName = ""

        # example of content: "raspberrypi,5-model-b" and "brcm,bcm2712", separated by an empty character
        content = OperatingSystemTool.read_system_file(COMPATIBLE_FILE_PATH)

        if content.startswith("raspberrypi,"):
            for compatibleName in content.split("\x00"):
                if compatibleName.startswith("brcm,"):
                    processorName = compatibleName.split(",", 1)[1].strip().upper()

        return processorName

    @staticmethod
    def read_macos_processor_name():
        """
            method used for read the commercial name of the processor with the sysctl command of macOS (nothing is changed on the computer)

                return:
                    str ("" if the name is not found)
        """
        processorName = ""

        try:
            result = subprocess.run(["/usr/sbin/sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, timeout=MACOS_COMMAND_TIMEOUT)

            if result.returncode == 0:
                processorName = result.stdout.decode(BYTES_ENCODING).strip()
        except Exception:
            processorName = ""

        return processorName

    @staticmethod
    def get_processor_core_count():
        """
            method used for get the number of physical cores of the processor

                return:
                    int (-1 if the number is unknown)
        """
        count = -1

        try:
            foundCount = psutil.cpu_count(logical=False)

            if foundCount is not None:
                count = foundCount
        except Exception:
            count = -1

        return count

    @staticmethod
    def get_processor_thread_count():
        """
            method used for get the number of threads of the processor (tasks which it can do at the same time)

                return:
                    int (-1 if the number is unknown)
        """
        count = -1

        try:
            foundCount = psutil.cpu_count(logical=True)

            if foundCount is not None:
                count = foundCount
        except Exception:
            count = -1

        return count

    """frequency methods"""
    @staticmethod
    def get_processor_max_frequency():
        """
            method used for get the maximum frequency of the processor, in MHz

                return:
                    float (-1.0 if the frequency is unknown)
        """
        maxFrequency = -1.0

        try:
            frequency = float(psutil.cpu_freq().max)

            # the systems which do not know the frequency give 0
            if frequency > 0:
                maxFrequency = frequency
        except Exception:
            maxFrequency = -1.0

        return maxFrequency

    @staticmethod
    def get_processor_min_frequency():
        """
            method used for get the minimum frequency of the processor, in MHz

                return:
                    float (-1.0 if the frequency is unknown)
        """
        minFrequency = -1.0

        try:
            frequency = float(psutil.cpu_freq().min)

            # the systems which do not know the frequency give 0
            if frequency > 0:
                minFrequency = frequency
        except Exception:
            minFrequency = -1.0

        return minFrequency

    @staticmethod
    def get_processor_current_frequency():
        """
            method used for get the current frequency of the processor, in MHz

                return:
                    float (-1.0 if the frequency is unknown)
        """
        currentFrequency = -1.0

        try:
            frequency = float(psutil.cpu_freq().current)

            # the systems which do not know the frequency give 0
            if frequency > 0:
                currentFrequency = frequency
        except Exception:
            currentFrequency = -1.0

        return currentFrequency

    """usage methods"""
    @staticmethod
    def get_processor_usage_percentage(measureDuration: float = PROCESSOR_MEASURE_DURATION):
        """
            method used for measure the usage of the processor, the program waits during the measure (in seconds)

                return:
                    float between 0 and 100 (-1.0 if the usage is unknown or if the duration is not usable)
        """
        usagePercentage = -1.0

        if ProcessorTool.check_attribute_type_conformity(measureDuration, (int, float)) and measureDuration > 0:
            try:
                usagePercentage = float(psutil.cpu_percent(interval=measureDuration))
            except Exception:
                usagePercentage = -1.0

        return usagePercentage

    @staticmethod
    def get_processor_usage_by_thread(measureDuration: float = PROCESSOR_MEASURE_DURATION):
        """
            method used for measure the usage of each thread of the processor, the program waits during the measure (in seconds)

                return:
                    list of float ([] if the usage is unknown or if the duration is not usable)
        """
        usageByThread = []

        if ProcessorTool.check_attribute_type_conformity(measureDuration, (int, float)) and measureDuration > 0:
            try:
                usageByThread = [float(usage) for usage in psutil.cpu_percent(interval=measureDuration, percpu=True)]
            except Exception:
                usageByThread = []

        return usageByThread

    @staticmethod
    def get_processor_temperature():
        """
            method used for get the temperature of the processor in degrees Celsius (given only by Linux)

                return:
                    float (-1.0 if the temperature is unknown)
        """
        temperature = -1.0

        try:
            temperatures = psutil.sensors_temperatures()

            for sensorName in PROCESSOR_SENSOR_NAMES:
                if sensorName in temperatures.keys() and len(temperatures[sensorName]) > 0:
                    temperature = float(temperatures[sensorName][0].current)
                    break
        except Exception:
            temperature = -1.0

        return temperature

    """informations methods"""
    @staticmethod
    def get_processor_informations():
        """
            method used for get all the informations of the processor in one time

                return:
                    dict (name, maxFrequency, minFrequency, currentFrequency, usagePercentage, coreCount, threadCount)
        """
        return {
            "name": ProcessorTool.get_processor_name(),
            "maxFrequency": ProcessorTool.get_processor_max_frequency(),
            "minFrequency": ProcessorTool.get_processor_min_frequency(),
            "currentFrequency": ProcessorTool.get_processor_current_frequency(),
            "usagePercentage": ProcessorTool.get_processor_usage_percentage(),
            "coreCount": ProcessorTool.get_processor_core_count(),
            "threadCount": ProcessorTool.get_processor_thread_count()
        }

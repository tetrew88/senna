"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *
from classes.systems.systemComponents.processors.processor import *
from classes.tools.systemTools.systemComponentTools.processorTools.processorTool import ProcessorTool

"""basic values"""
BASIC_DESCRIPTION = "instance of main processor"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the processor of the computer which executes the program, searched with the ProcessorTool"

class MainProcessor(MainSystemComponent, Processor):
    """
        class contained all informations of the processor of the computer which executes the program, searched with the ProcessorTool:
            heritage:
                MainClass
                SystemComponent
                MainSystemComponent
                Processor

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

                componentType: str
                systemId: int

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

                component informations:
                    componentName: name of the component, searched on the computer (str) (readonly)
                    componentType: type of the component, fixed at the creation (str) (readonly)
                    systemId: id of the system associated to the component (int)

                processor informations (snapshot of the computer at the last search):
                    processorMaxFrequency: maximum frequency of the processor in MHz, -1.0 if it is unknown (float) (readonly)
                    processorMinFrequency: minimum frequency of the processor in MHz, -1.0 if it is unknown (float) (readonly)
                    processorCurrentFrequency: current frequency of the processor in MHz, -1.0 if it is unknown (float) (readonly)
                    processorUsagePercentage: usage percentage of the processor, -1.0 if it is unknown (float) (readonly)
                    processorCoreCount: number of physical cores of the processor, -1 if it is unknown (int) (readonly)
                    processorThreadCount: number of threads of the processor, -1 if it is unknown (int) (readonly)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: MainProcessor)
                    __init_from_json__: method used for initialize the class from json value (return: MainProcessor)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: MainProcessor)

                search methods:
                    search_component_informations: method used for search the informations of the component on the computer (return: dict)

                refresh methods:
                    refresh: method used for search again the informations of the component on the computer (return: bool)
    """

    def __init__(self, componentType: str = "mainProcessor", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "MainProcessor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MainProcessor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Processor.__init__(self,
                               componentType=componentType,
                               systemId=systemId,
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

            self.restore_component_informations(self.search_component_informations())

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict, the saved informations are kept

                return:
                    MainProcessor
        """
        self = False

        try:
            if MainProcessor.check_attribute_type_conformity(data, dict):
                try:
                    self = MainProcessor(
                        systemId=data["systemId"],
                        id=data["id"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        description=data["description"],
                        extraData=data["extraData"],
                        classId=data["classId"],
                        classLevel=data["classLevel"],
                        classCode=data["classCode"],
                        className=data["className"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        classDescription=data["classDescription"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_component_informations(data)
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
                    MainProcessor
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = MainProcessor.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    MainProcessor
        """
        self = dictData = False

        try:
            if MainProcessor.check_attribute_type_conformity(data, bytes):
                self = MainProcessor.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def processorMaxFrequency(self):
        return self._processorMaxFrequency

    @processorMaxFrequency.setter
    def processorMaxFrequency(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processorMinFrequency(self):
        return self._processorMinFrequency

    @processorMinFrequency.setter
    def processorMinFrequency(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processorCurrentFrequency(self):
        return self._processorCurrentFrequency

    @processorCurrentFrequency.setter
    def processorCurrentFrequency(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processorUsagePercentage(self):
        return self._processorUsagePercentage

    @processorUsagePercentage.setter
    def processorUsagePercentage(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processorCoreCount(self):
        return self._processorCoreCount

    @processorCoreCount.setter
    def processorCoreCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def processorThreadCount(self):
        return self._processorThreadCount

    @processorThreadCount.setter
    def processorThreadCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """search methods"""
    def search_component_informations(self):
        """
            method used for search the informations of the processor on the computer with the ProcessorTool

                return:
                    dict
        """
        informations = ProcessorTool.get_processor_informations()

        return {
            'componentName': informations["name"],
            'componentType': self.componentType,
            'systemId': self.systemId,
            'processorMaxFrequency': informations["maxFrequency"],
            'processorMinFrequency': informations["minFrequency"],
            'processorCurrentFrequency': informations["currentFrequency"],
            'processorUsagePercentage': informations["usagePercentage"],
            'processorCoreCount': informations["coreCount"],
            'processorThreadCount': informations["threadCount"]
        }

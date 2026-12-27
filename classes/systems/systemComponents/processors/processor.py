"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.systemComponent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of processor"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a processor"

class Processor(SystemComponent):
    """
        class contained all informations of a processor:
            heritage:
                MainClass
                SystemComponent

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

                componentName: str
                componentType: str
                systemId: int

                processorMaxFrequency: float
                processorMinFrequency: float
                processorCurrentFrequency: float
                processorUsagePercentage: float
                processorCoreCount: int
                processorThreadCount: int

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
                    componentName: name of the component (str)
                    componentType: type of the component, fixed at the creation (str) (readonly)
                    systemId: id of the system associated to the component (int)

                processor informations:
                    processorMaxFrequency: maximum frequency of the processor in MHz, -1.0 if it is unknown (float)
                    processorMinFrequency: minimum frequency of the processor in MHz, -1.0 if it is unknown (float)
                    processorCurrentFrequency: current frequency of the processor in MHz, -1.0 if it is unknown (float)
                    processorUsagePercentage: usage percentage of the processor, -1.0 if it is unknown (float)
                    processorCoreCount: number of physical cores of the processor, -1 if it is unknown (int)
                    processorThreadCount: number of threads of the processor, -1 if it is unknown (int)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: Processor)
                    __init_from_json__: method used for initialize the class from json value (return: Processor)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: Processor)

                check methods:
                    check_processorMaxFrequency_conformity: method used for check the conformity of the processorMaxFrequency attribute (return: bool)
                    check_processorMinFrequency_conformity: method used for check the conformity of the processorMinFrequency attribute (return: bool)
                    check_processorCurrentFrequency_conformity: method used for check the conformity of the processorCurrentFrequency attribute (return: bool)
                    check_processorUsagePercentage_conformity: method used for check the conformity of the processorUsagePercentage attribute (return: bool)
                    check_processorCoreCount_conformity: method used for check the conformity of the processorCoreCount attribute (return: bool)
                    check_processorThreadCount_conformity: method used for check the conformity of the processorThreadCount attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_component_informations: method used for set the informations of the component from a dict (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, componentName: str = "", processorMaxFrequency: float = -1.0, processorMinFrequency: float = -1.0, processorCurrentFrequency: float = -1.0, processorUsagePercentage: float = -1.0, processorCoreCount: int = -1, processorThreadCount: int = -1, componentType: str = "processor", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "Processor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Processor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponent.__init__(self,
                                     componentName=componentName,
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

            Processor.restore_component_informations(self, {
                'componentName': componentName,
                'componentType': componentType,
                'systemId': systemId,
                'processorMaxFrequency': processorMaxFrequency,
                'processorMinFrequency': processorMinFrequency,
                'processorCurrentFrequency': processorCurrentFrequency,
                'processorUsagePercentage': processorUsagePercentage,
                'processorCoreCount': processorCoreCount,
                'processorThreadCount': processorThreadCount
            })

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    Processor
        """
        self = False

        try:
            if Processor.check_attribute_type_conformity(data, dict):
                try:
                    self = Processor(
                        componentName=data["componentName"],
                        processorMaxFrequency=data["processorMaxFrequency"],
                        processorMinFrequency=data["processorMinFrequency"],
                        processorCurrentFrequency=data["processorCurrentFrequency"],
                        processorUsagePercentage=data["processorUsagePercentage"],
                        processorCoreCount=data["processorCoreCount"],
                        processorThreadCount=data["processorThreadCount"],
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
                    Processor
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = Processor.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    Processor
        """
        self = dictData = False

        try:
            if Processor.check_attribute_type_conformity(data, bytes):
                self = Processor.__init_from_json__(data.decode(BYTES_ENCODING))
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
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, (int, float)):
                self._processorMaxFrequency = value
                self.update_update_informations()
            else:
                raise TypeError("processorMaxFrequency must be int or float")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorMinFrequency(self):
        return self._processorMinFrequency

    @processorMinFrequency.setter
    def processorMinFrequency(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, (int, float)):
                self._processorMinFrequency = value
                self.update_update_informations()
            else:
                raise TypeError("processorMinFrequency must be int or float")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorCurrentFrequency(self):
        return self._processorCurrentFrequency

    @processorCurrentFrequency.setter
    def processorCurrentFrequency(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, (int, float)):
                self._processorCurrentFrequency = value
                self.update_update_informations()
            else:
                raise TypeError("processorCurrentFrequency must be int or float")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorUsagePercentage(self):
        return self._processorUsagePercentage

    @processorUsagePercentage.setter
    def processorUsagePercentage(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, (int, float)):
                self._processorUsagePercentage = value
                self.update_update_informations()
            else:
                raise TypeError("processorUsagePercentage must be int or float")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorCoreCount(self):
        return self._processorCoreCount

    @processorCoreCount.setter
    def processorCoreCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._processorCoreCount = value
                self.update_update_informations()
            else:
                raise TypeError("processorCoreCount must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def processorThreadCount(self):
        return self._processorThreadCount

    @processorThreadCount.setter
    def processorThreadCount(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._processorThreadCount = value
                self.update_update_informations()
            else:
                raise TypeError("processorThreadCount must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_processorMaxFrequency_conformity(self):
        """
            method used for check the processorMaxFrequency attribute conformity

                return:
                    bool
        """
        processorMaxFrequencyIsConform = False

        if self.check_attribute_type_conformity(self.processorMaxFrequency, (int, float)):
            processorMaxFrequencyIsConform = True

        return processorMaxFrequencyIsConform

    def check_processorMinFrequency_conformity(self):
        """
            method used for check the processorMinFrequency attribute conformity

                return:
                    bool
        """
        processorMinFrequencyIsConform = False

        if self.check_attribute_type_conformity(self.processorMinFrequency, (int, float)):
            processorMinFrequencyIsConform = True

        return processorMinFrequencyIsConform

    def check_processorCurrentFrequency_conformity(self):
        """
            method used for check the processorCurrentFrequency attribute conformity

                return:
                    bool
        """
        processorCurrentFrequencyIsConform = False

        if self.check_attribute_type_conformity(self.processorCurrentFrequency, (int, float)):
            processorCurrentFrequencyIsConform = True

        return processorCurrentFrequencyIsConform

    def check_processorUsagePercentage_conformity(self):
        """
            method used for check the processorUsagePercentage attribute conformity

                return:
                    bool
        """
        processorUsagePercentageIsConform = False

        if self.check_attribute_type_conformity(self.processorUsagePercentage, (int, float)):
            processorUsagePercentageIsConform = True

        return processorUsagePercentageIsConform

    def check_processorCoreCount_conformity(self):
        """
            method used for check the processorCoreCount attribute conformity

                return:
                    bool
        """
        processorCoreCountIsConform = False

        if self.check_attribute_type_conformity(self.processorCoreCount, int):
            processorCoreCountIsConform = True

        return processorCoreCountIsConform

    def check_processorThreadCount_conformity(self):
        """
            method used for check the processorThreadCount attribute conformity

                return:
                    bool
        """
        processorThreadCountIsConform = False

        if self.check_attribute_type_conformity(self.processorThreadCount, int):
            processorThreadCountIsConform = True

        return processorThreadCountIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if SystemComponent.check_attributes_conformity(self):
            if (self.check_processorMaxFrequency_conformity()
                    and self.check_processorMinFrequency_conformity()
                    and self.check_processorCurrentFrequency_conformity()
                    and self.check_processorUsagePercentage_conformity()
                    and self.check_processorCoreCount_conformity()
                    and self.check_processorThreadCount_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_component_informations(self, data: dict):
        """
            method used for set the informations of the component from a dict

                return:
                    bool
        """
        if self.check_attribute_type_conformity(data["processorMaxFrequency"], (int, float)) == False:
            raise TypeError("processorMaxFrequency must be int or float")

        if self.check_attribute_type_conformity(data["processorMinFrequency"], (int, float)) == False:
            raise TypeError("processorMinFrequency must be int or float")

        if self.check_attribute_type_conformity(data["processorCurrentFrequency"], (int, float)) == False:
            raise TypeError("processorCurrentFrequency must be int or float")

        if self.check_attribute_type_conformity(data["processorUsagePercentage"], (int, float)) == False:
            raise TypeError("processorUsagePercentage must be int or float")

        if self.check_attribute_type_conformity(data["processorCoreCount"], int) == False:
            raise TypeError("processorCoreCount must be int")

        if self.check_attribute_type_conformity(data["processorThreadCount"], int) == False:
            raise TypeError("processorThreadCount must be int")

        SystemComponent.restore_component_informations(self, data)

        self._processorMaxFrequency = data["processorMaxFrequency"]
        self._processorMinFrequency = data["processorMinFrequency"]
        self._processorCurrentFrequency = data["processorCurrentFrequency"]
        self._processorUsagePercentage = data["processorUsagePercentage"]
        self._processorCoreCount = data["processorCoreCount"]
        self._processorThreadCount = data["processorThreadCount"]

        return True

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                if "processorMaxFrequency" in updateData.keys():
                    self.processorMaxFrequency = updateData["processorMaxFrequency"]
                    success = True

                if "processorMinFrequency" in updateData.keys():
                    self.processorMinFrequency = updateData["processorMinFrequency"]
                    success = True

                if "processorCurrentFrequency" in updateData.keys():
                    self.processorCurrentFrequency = updateData["processorCurrentFrequency"]
                    success = True

                if "processorUsagePercentage" in updateData.keys():
                    self.processorUsagePercentage = updateData["processorUsagePercentage"]
                    success = True

                if "processorCoreCount" in updateData.keys():
                    self.processorCoreCount = updateData["processorCoreCount"]
                    success = True

                if "processorThreadCount" in updateData.keys():
                    self.processorThreadCount = updateData["processorThreadCount"]
                    success = True

                # the mother updates its own attributes
                if SystemComponent.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = SystemComponent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'processorMaxFrequency': self.processorMaxFrequency,
                    'processorMinFrequency': self.processorMinFrequency,
                    'processorCurrentFrequency': self.processorCurrentFrequency,
                    'processorUsagePercentage': self.processorUsagePercentage,
                    'processorCoreCount': self.processorCoreCount,
                    'processorThreadCount': self.processorThreadCount
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{SystemComponent.__str__(self)}\
                processorMaxFrequency: {self.processorMaxFrequency}\n\
                processorMinFrequency: {self.processorMinFrequency}\n\
                processorCurrentFrequency: {self.processorCurrentFrequency}\n\
                processorUsagePercentage: {self.processorUsagePercentage}\n\
                processorCoreCount: {self.processorCoreCount}\n\
                processorThreadCount: {self.processorThreadCount}\n")
        else:
            return NOT_CONFORM_TEXT

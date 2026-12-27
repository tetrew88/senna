"""extra import"""
import json

"""core imports"""
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system component"
BASIC_CLASS_DESCRIPTION = "class contained all basic informations of a component of a system"

class SystemComponent(MainClass):
    """
        class contained all basic informations of a component of a system:
            heritage:
                MainClass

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
                    __init_from_dict__: method used for initialize the class from a dict (return: SystemComponent)
                    __init_from_json__: method used for initialize the class from json value (return: SystemComponent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: SystemComponent)

                check methods:
                    check_componentName_conformity: method used for check the conformity of the componentName attribute (return: bool)
                    check_componentType_conformity: method used for check the conformity of the componentType attribute (return: bool)
                    check_systemId_conformity: method used for check the conformity of the systemId attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_component_informations: method used for set the informations of the component from a dict (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, componentName: str = "", componentType: str = "systemComponent", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "SystemComponent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SystemComponent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if self.check_attribute_type_conformity(componentName, str):
                if self.check_attribute_type_conformity(componentType, str):
                    if self.check_attribute_type_conformity(systemId, int):
                        self._componentName = componentName
                        self._componentType = componentType
                        self._systemId = systemId
                    else:
                        raise TypeError("systemId must be int")
                else:
                    raise TypeError("componentType must be str")
            else:
                raise TypeError("componentName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    SystemComponent
        """
        self = False

        try:
            if SystemComponent.check_attribute_type_conformity(data, dict):
                try:
                    self = SystemComponent(
                        componentName=data["componentName"],
                        componentType=data["componentType"],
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
                    SystemComponent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = SystemComponent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    SystemComponent
        """
        self = dictData = False

        try:
            if SystemComponent.check_attribute_type_conformity(data, bytes):
                self = SystemComponent.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def componentName(self):
        return self._componentName

    @componentName.setter
    def componentName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._componentName = value
                self.update_update_informations()
            else:
                raise TypeError("componentName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def componentType(self):
        return self._componentType

    @componentType.setter
    def componentType(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemId(self):
        return self._systemId

    @systemId.setter
    def systemId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._systemId = value
                self.update_update_informations()
            else:
                raise TypeError("systemId must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_componentName_conformity(self):
        """
            method used for check the componentName attribute conformity

                return:
                    bool
        """
        componentNameIsConform = False

        if self.check_attribute_type_conformity(self.componentName, str):
            componentNameIsConform = True

        return componentNameIsConform

    def check_componentType_conformity(self):
        """
            method used for check the componentType attribute conformity

                return:
                    bool
        """
        componentTypeIsConform = False

        if self.check_attribute_type_conformity(self.componentType, str):
            componentTypeIsConform = True

        return componentTypeIsConform

    def check_systemId_conformity(self):
        """
            method used for check the systemId attribute conformity

                return:
                    bool
        """
        systemIdIsConform = False

        if self.check_attribute_type_conformity(self.systemId, int):
            systemIdIsConform = True

        return systemIdIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_componentName_conformity() and self.check_componentType_conformity() and self.check_systemId_conformity():
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_component_informations(self, data: dict):
        """
            method used for set the informations of the component from a dict

                return:
                    bool
        """
        if self.check_attribute_type_conformity(data["componentName"], str) == False:
            raise TypeError("componentName must be str")

        if self.check_attribute_type_conformity(data["systemId"], int) == False:
            raise TypeError("systemId must be int")

        # the informations of a ram can not be put in a processor
        if data["componentType"] != self.componentType:
            raise ValueError(f"componentType must be {self.componentType}")

        self._componentName = data["componentName"]
        self._systemId = data["systemId"]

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
                if "componentName" in updateData.keys():
                    self.componentName = updateData["componentName"]
                    success = True

                if "systemId" in updateData.keys():
                    self.systemId = updateData["systemId"]
                    success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'componentName': self.componentName,
                    'componentType': self.componentType,
                    'systemId': self.systemId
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
                    # each component has its own restore_component_informations method
                    self.restore_component_informations(data)

                    if MainClass.from_dict(self, data):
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
            return (f"{MainClass.__str__(self)}\
                componentName: {self.componentName}\n\
                componentType: {self.componentType}\n\
                systemId: {self.systemId}\n")
        else:
            return NOT_CONFORM_TEXT

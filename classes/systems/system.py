"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.systems.systemComponents.systemComponent import *
from classes.systems.systemComponents.operatingSystems.operatingSystem import *
from classes.systems.systemComponents.processors.processor import *
from classes.systems.systemComponents.systemStockages.systemStockage import *
from classes.systems.systemComponents.systemStockages.ram import *
from classes.systems.systemComponents.mainSystemComponent import *
from classes.systems.systemComponents.operatingSystems.mainOperatingSystem import *
from classes.systems.systemComponents.processors.mainProcessor import *
from classes.systems.systemComponents.systemStockages.mainSystemStockage import *
from classes.systems.systemComponents.systemStockages.mainRam import *

"""basic values"""
BASIC_DESCRIPTION = "instance of system"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a system (computer, server, ...)"

# class of each type of component: used for build again the components of a saved system
COMPONENT_CLASSES = {
    "systemComponent": SystemComponent,
    "operatingSystem": OperatingSystem,
    "processor": Processor,
    "systemStockage": SystemStockage,
    "ram": Ram,
    "mainSystemComponent": MainSystemComponent,
    "mainOperatingSystem": MainOperatingSystem,
    "mainProcessor": MainProcessor,
    "mainSystemStockage": MainSystemStockage,
    "mainRam": MainRam
}

class System(MainClass):
    """
        class contained all informations of a system (computer, server, ...):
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

                systemName: str
                systemMachine: str
                systemMacAddress: str
                systemIp: str
                systemBootDatetime: datetime
                systemDatetime: datetime
                systemComponents: dict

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

                system informations:
                    systemName: name of the system on the network (str)
                    systemMachine: type of machine of the system ("AMD64", "x86_64", "arm64") (str)
                    systemMacAddress: mac address of the system (str)
                    systemIp: ip address of the system on its local network (str)
                    systemBootDatetime: datetime of the last start of the system, in UTC (datetime or None)
                    systemBootDatetimeIsoFormat (str) (readonly)
                    systemDatetime: datetime of the system when its informations were read, in UTC (datetime or None)
                    systemDatetimeIsoFormat (str) (readonly)
                    systemComponents: components of the system, each key contains a component or a list of components (dict)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: System)
                    __init_from_json__: method used for initialize the class from json value (return: System)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: System)
                    get_component_class: method used for get the class of a type of component (return: class)
                    check_component_conformity: method used for check if a value is a conform component or a list of conform components (return: bool)
                    copy_components: method used for copy a dict of components and its lists (return: dict)
                    component_to_dict: method used for trans type a component or a list of components (return: dict or list)
                    convert_system_datetime: method used for convert a datetime of the system in UTC (return: datetime (None if the datetime is unknown))
                    component_from_dict: method used for build again a component or a list of components (return: SystemComponent or list)

                check methods:
                    check_systemName_conformity: method used for check the conformity of the systemName attribute (return: bool)
                    check_systemMachine_conformity: method used for check the conformity of the systemMachine attribute (return: bool)
                    check_systemMacAddress_conformity: method used for check the conformity of the systemMacAddress attribute (return: bool)
                    check_systemIp_conformity: method used for check the conformity of the systemIp attribute (return: bool)
                    check_systemBootDatetime_conformity: method used for check the conformity of the systemBootDatetime attribute (return: bool)
                    check_systemDatetime_conformity: method used for check the conformity of the systemDatetime attribute (return: bool)
                    check_systemBootDatetimeIsoFormat_conformity: method used for check the conformity of the systemBootDatetimeIsoFormat attribute (return: bool)
                    check_systemDatetimeIsoFormat_conformity: method used for check the conformity of the systemDatetimeIsoFormat attribute (return: bool)
                    check_systemComponents_conformity: method used for check the conformity of the systemComponents attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                have methods:
                    have_component: method used for check if the system have a component (return: bool)

                add methods:
                    add_component: method used for add a component or a list of components, an existing key is refused (return: bool)

                remove methods:
                    remove_component: method used for remove a component (return: bool)

                restore methods:
                    restore_system_informations: method used for set the informations of the system from a dict (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, systemName: str = "", systemMachine: str = "", systemMacAddress: str = "", systemIp: str = "", systemBootDatetime: datetime = None, systemDatetime: datetime = None, systemComponents: dict = None, id: int = 0, readOnly: bool = True, classType: str = "System", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "System", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(systemName, str) == False:
                raise TypeError("systemName must be str")

            if self.check_attribute_type_conformity(systemMachine, str) == False:
                raise TypeError("systemMachine must be str")

            if self.check_attribute_type_conformity(systemMacAddress, str) == False:
                raise TypeError("systemMacAddress must be str")

            if self.check_attribute_type_conformity(systemIp, str) == False:
                raise TypeError("systemIp must be str")

            if (systemBootDatetime is None or self.check_attribute_type_conformity(systemBootDatetime, datetime)) == False:
                raise TypeError("systemBootDatetime must be datetime or None")

            if (systemDatetime is None or self.check_attribute_type_conformity(systemDatetime, datetime)) == False:
                raise TypeError("systemDatetime must be datetime or None")

            if systemComponents is None:
                systemComponents = {}

            self._systemName = systemName
            self._systemMachine = systemMachine
            self._systemMacAddress = systemMacAddress
            self._systemIp = systemIp
            self._systemBootDatetime = self.convert_system_datetime(systemBootDatetime, "systemBootDatetime")
            self._systemDatetime = self.convert_system_datetime(systemDatetime, "systemDatetime")
            self._systemComponents = systemComponents

            if self.check_systemComponents_conformity() == False:
                raise TypeError("systemComponents must be dict of conform components with str keys")

            # copy: the dict given by the user can be changed later
            self._systemComponents = System.copy_components(systemComponents)

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    System
        """
        self = False

        try:
            if System.check_attribute_type_conformity(data, dict):
                try:
                    self = System(
                        systemName=data["systemName"],
                        systemMachine=data["systemMachine"],
                        systemMacAddress=data["systemMacAddress"],
                        systemIp=data["systemIp"],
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
                    self.restore_system_informations(data)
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
                    System
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = System.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    System
        """
        self = dictData = False

        try:
            if System.check_attribute_type_conformity(data, bytes):
                self = System.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def get_component_class(componentType: str):
        """
            method used for get the class of a type of component, SystemComponent is used for an unknown type

                return:
                    class
        """
        return COMPONENT_CLASSES.get(componentType, SystemComponent)

    @staticmethod
    def check_component_conformity(component):
        """
            method used for check if a value is a conform component or a list of conform components

                return:
                    bool
        """
        componentIsConform = False

        if System.check_attribute_type_conformity(component, list):
            componentIsConform = True

            # only one bad component is enough for refuse the list
            for subComponent in component:
                if System.check_attribute_type_conformity(subComponent, SystemComponent) == False or System.check_component_conformity(subComponent) == False:
                    componentIsConform = False
                    break

        elif System.check_attribute_type_conformity(component, SystemComponent):
            # the class must be the one of its type: else the component could not be built again
            if component.check_conformity() and type(component) == System.get_component_class(component.componentType):
                componentIsConform = True

        return componentIsConform

    @staticmethod
    def copy_components(systemComponents: dict):
        """
            method used for copy a dict of components and its lists, the components are the same instances

                return:
                    dict
        """
        copiedComponents = {}

        for componentKey in systemComponents.keys():
            component = systemComponents[componentKey]

            if System.check_attribute_type_conformity(component, list):
                component = component.copy()

            copiedComponents[componentKey] = component

        return copiedComponents

    @staticmethod
    def component_to_dict(component, excludeChecksum: bool = False):
        """
            method used for trans type a component or a list of components

                return:
                    dict or list
        """
        data = False

        if System.check_attribute_type_conformity(component, list):
            data = []

            for subComponent in component:
                data.append(subComponent.to_dict(excludeChecksum))
        else:
            data = component.to_dict(excludeChecksum)

        return data

    @staticmethod
    def convert_system_datetime(value: datetime, attributeName: str):
        """
            method used for convert a datetime of the system in UTC, a datetime without timezone is in the local time of the computer

                return:
                    datetime (None if the datetime is unknown)
        """
        utcDatetime = None

        if value is not None:
            utcDatetime = System.get_utc_datetime(value)

            if utcDatetime is None:
                raise ValueError(f"{attributeName} is out of the dates known by python")

        return utcDatetime

    @staticmethod
    def component_from_dict(data):
        """
            method used for build again a component or a list of components, without search on the computer for the saved values

                return:
                    SystemComponent or list
        """
        component = False

        if System.check_attribute_type_conformity(data, list):
            component = []

            for subData in data:
                component.append(System.component_from_dict(subData))

        elif System.check_attribute_type_conformity(data, dict):
            component = System.get_component_class(data["componentType"]).__init_from_dict__(data)
        else:
            raise TypeError("component must be dict or list")

        return component

    ###Properties###
    @property
    def systemName(self):
        return self._systemName

    @systemName.setter
    def systemName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._systemName = value
                self.update_update_informations()
            else:
                raise TypeError("systemName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def systemMachine(self):
        return self._systemMachine

    @systemMachine.setter
    def systemMachine(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._systemMachine = value
                self.update_update_informations()
            else:
                raise TypeError("systemMachine must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def systemMacAddress(self):
        return self._systemMacAddress

    @systemMacAddress.setter
    def systemMacAddress(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._systemMacAddress = value
                self.update_update_informations()
            else:
                raise TypeError("systemMacAddress must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def systemIp(self):
        return self._systemIp

    @systemIp.setter
    def systemIp(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._systemIp = value
                self.update_update_informations()
            else:
                raise TypeError("systemIp must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def systemBootDatetime(self):
        return self._systemBootDatetime

    @systemBootDatetime.setter
    def systemBootDatetime(self, value):
        if self.readOnly == False:
            if value is None or self.check_attribute_type_conformity(value, datetime):
                self._systemBootDatetime = self.convert_system_datetime(value, "systemBootDatetime")
                self.update_update_informations()
            else:
                raise TypeError("systemBootDatetime must be datetime or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def systemBootDatetimeIsoFormat(self):
        isoFormat = ""

        if self.systemBootDatetime is not None:
            isoFormat = self.systemBootDatetime.isoformat()

        return isoFormat

    @systemBootDatetimeIsoFormat.setter
    def systemBootDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemDatetime(self):
        return self._systemDatetime

    @systemDatetime.setter
    def systemDatetime(self, value):
        if self.readOnly == False:
            if value is None or self.check_attribute_type_conformity(value, datetime):
                self._systemDatetime = self.convert_system_datetime(value, "systemDatetime")
                self.update_update_informations()
            else:
                raise TypeError("systemDatetime must be datetime or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def systemDatetimeIsoFormat(self):
        isoFormat = ""

        if self.systemDatetime is not None:
            isoFormat = self.systemDatetime.isoformat()

        return isoFormat

    @systemDatetimeIsoFormat.setter
    def systemDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemComponents(self):
        # locked system: the dict given can be changed without effect on the system
        if self.readOnly and self.check_attribute_type_conformity(self._systemComponents, dict):
            return System.copy_components(self._systemComponents)

        return self._systemComponents

    @systemComponents.setter
    def systemComponents(self, value):
        if self.readOnly == False:
            backup = self._systemComponents
            self._systemComponents = value

            if self.check_systemComponents_conformity():
                self._systemComponents = System.copy_components(value)
                self.update_update_informations()
            else:
                self._systemComponents = backup
                raise TypeError("systemComponents must be dict of conform components with str keys")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_systemName_conformity(self):
        """
            method used for check the systemName attribute conformity

                return:
                    bool
        """
        systemNameIsConform = False

        if self.check_attribute_type_conformity(self.systemName, str):
            systemNameIsConform = True

        return systemNameIsConform

    def check_systemMachine_conformity(self):
        """
            method used for check the systemMachine attribute conformity

                return:
                    bool
        """
        systemMachineIsConform = False

        if self.check_attribute_type_conformity(self.systemMachine, str):
            systemMachineIsConform = True

        return systemMachineIsConform

    def check_systemMacAddress_conformity(self):
        """
            method used for check the systemMacAddress attribute conformity

                return:
                    bool
        """
        systemMacAddressIsConform = False

        if self.check_attribute_type_conformity(self.systemMacAddress, str):
            systemMacAddressIsConform = True

        return systemMacAddressIsConform

    def check_systemIp_conformity(self):
        """
            method used for check the systemIp attribute conformity

                return:
                    bool
        """
        systemIpIsConform = False

        if self.check_attribute_type_conformity(self.systemIp, str):
            systemIpIsConform = True

        return systemIpIsConform

    def check_systemBootDatetime_conformity(self):
        """
            method used for check the systemBootDatetime attribute conformity

                return:
                    bool
        """
        systemBootDatetimeIsConform = False

        if self.systemBootDatetime is None or self.check_attribute_type_conformity(self.systemBootDatetime, datetime):
            systemBootDatetimeIsConform = True

        return systemBootDatetimeIsConform

    def check_systemDatetime_conformity(self):
        """
            method used for check the systemDatetime attribute conformity

                return:
                    bool
        """
        systemDatetimeIsConform = False

        if self.systemDatetime is None or self.check_attribute_type_conformity(self.systemDatetime, datetime):
            systemDatetimeIsConform = True

        return systemDatetimeIsConform

    def check_systemBootDatetimeIsoFormat_conformity(self):
        """
            method used for check the systemBootDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        systemBootDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.systemBootDatetimeIsoFormat, str):
            systemBootDatetimeIsoFormatIsConform = True

        return systemBootDatetimeIsoFormatIsConform

    def check_systemDatetimeIsoFormat_conformity(self):
        """
            method used for check the systemDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        systemDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.systemDatetimeIsoFormat, str):
            systemDatetimeIsoFormatIsConform = True

        return systemDatetimeIsoFormatIsConform

    def check_systemComponents_conformity(self):
        """
            method used for check the systemComponents attribute conformity

                return:
                    bool
        """
        systemComponentsIsConform = False

        if self.check_attribute_type_conformity(self.systemComponents, dict):
            systemComponentsIsConform = True

            for componentKey in self.systemComponents.keys():
                if self.check_attribute_type_conformity(componentKey, str) == False or self.check_component_conformity(self.systemComponents[componentKey]) == False:
                    systemComponentsIsConform = False
                    break

        return systemComponentsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_systemName_conformity()
                    and self.check_systemMachine_conformity()
                    and self.check_systemMacAddress_conformity()
                    and self.check_systemIp_conformity()
                    and self.check_systemBootDatetime_conformity()
                    and self.check_systemDatetime_conformity()
                    and self.check_systemBootDatetimeIsoFormat_conformity()
                    and self.check_systemDatetimeIsoFormat_conformity()
                    and self.check_systemComponents_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """have methods"""
    def have_component(self, componentKey: str):
        """
            method used for check if the system have a component

                return:
                    bool
        """
        haveComponent = False

        if self.check_attribute_type_conformity(componentKey, str):
            if componentKey in self.systemComponents.keys():
                haveComponent = True

        return haveComponent

    """add methods"""
    def add_component(self, componentKey: str, component):
        """
            method used for add a component or a list of components, an existing key is refused

                return:
                    bool
        """
        componentAdded = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(componentKey, str) and self.check_component_conformity(component):
                if self.have_component(componentKey) == False:
                    self.systemComponents[componentKey] = component
                    self.update_update_informations()
                    componentAdded = True

        return componentAdded

    """remove methods"""
    def remove_component(self, componentKey: str):
        """
            method used for remove a component

                return:
                    bool
        """
        componentRemoved = False

        if self.readOnly == False:
            if self.have_component(componentKey):
                del self.systemComponents[componentKey]
                self.update_update_informations()
                componentRemoved = True

        return componentRemoved

    """restore methods"""
    def restore_system_informations(self, data: dict):
        """
            method used for set the informations of the system from a dict, the components are built again

                return:
                    bool
        """
        systemDatetimes = {}
        systemComponents = {}

        for key in ["systemName", "systemMachine", "systemMacAddress", "systemIp"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

        for key in ["systemBootDatetimeIsoFormat", "systemDatetimeIsoFormat"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

            systemDatetimes[key] = self.get_utc_datetime_from_iso_format(data[key]) if data[key] != "" else None

        if self.check_attribute_type_conformity(data["systemComponents"], dict) == False:
            raise TypeError("systemComponents must be dict")

        for componentKey in data["systemComponents"].keys():
            systemComponents[componentKey] = self.component_from_dict(data["systemComponents"][componentKey])

        self._systemName = data["systemName"]
        self._systemMachine = data["systemMachine"]
        self._systemMacAddress = data["systemMacAddress"]
        self._systemIp = data["systemIp"]
        self._systemBootDatetime = systemDatetimes["systemBootDatetimeIsoFormat"]
        self._systemDatetime = systemDatetimes["systemDatetimeIsoFormat"]
        self._systemComponents = systemComponents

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
                if "systemName" in updateData.keys():
                    self.systemName = updateData["systemName"]
                    success = True

                if "systemMachine" in updateData.keys():
                    self.systemMachine = updateData["systemMachine"]
                    success = True

                if "systemMacAddress" in updateData.keys():
                    self.systemMacAddress = updateData["systemMacAddress"]
                    success = True

                if "systemIp" in updateData.keys():
                    self.systemIp = updateData["systemIp"]
                    success = True

                if "systemBootDatetime" in updateData.keys():
                    self.systemBootDatetime = updateData["systemBootDatetime"]
                    success = True

                if "systemDatetime" in updateData.keys():
                    self.systemDatetime = updateData["systemDatetime"]
                    success = True

                if "systemComponents" in updateData.keys():
                    self.systemComponents = updateData["systemComponents"]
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
        systemComponents = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                for componentKey in self.systemComponents.keys():
                    systemComponents[componentKey] = self.component_to_dict(self.systemComponents[componentKey], excludeChecksum)

                data = {
                    'systemName': self.systemName,
                    'systemMachine': self.systemMachine,
                    'systemMacAddress': self.systemMacAddress,
                    'systemIp': self.systemIp,
                    'systemBootDatetimeIsoFormat': self.systemBootDatetimeIsoFormat,
                    'systemDatetimeIsoFormat': self.systemDatetimeIsoFormat,
                    'systemComponents': systemComponents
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
                    self.restore_system_informations(data)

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
                systemName: {self.systemName}\n\
                systemMachine: {self.systemMachine}\n\
                systemMacAddress: {self.systemMacAddress}\n\
                systemIp: {self.systemIp}\n\
                systemBootDatetimeIsoFormat: {self.systemBootDatetimeIsoFormat}\n\
                systemDatetimeIsoFormat: {self.systemDatetimeIsoFormat}\n\
                systemComponents: {list(self.systemComponents.keys())}\n")
        else:
            return NOT_CONFORM_TEXT

"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.systemComponent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of main system component"
BASIC_CLASS_DESCRIPTION = "class contained all basic informations of a component of the computer which executes the program"

class MainSystemComponent(SystemComponent):
    """
        class contained all basic informations of a component of the computer which executes the program:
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
                    __init_from_dict__: method used for initialize the class from a dict (return: MainSystemComponent)
                    __init_from_json__: method used for initialize the class from json value (return: MainSystemComponent)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: MainSystemComponent)

                search methods:
                    search_component_informations: method used for search the informations of the component on the computer (return: dict)

                refresh methods:
                    refresh: method used for search again the informations of the component on the computer (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)
    """

    def __init__(self, componentType: str = "mainSystemComponent", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "MainSystemComponent", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MainSystemComponent", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponent.__init__(self,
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    MainSystemComponent
        """
        self = False

        try:
            if MainSystemComponent.check_attribute_type_conformity(data, dict):
                try:
                    self = MainSystemComponent(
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
                    MainSystemComponent
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = MainSystemComponent.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    MainSystemComponent
        """
        self = dictData = False

        try:
            if MainSystemComponent.check_attribute_type_conformity(data, bytes):
                self = MainSystemComponent.__init_from_json__(data.decode(BYTES_ENCODING))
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
        raise PermissionError("readOnly attribute")

    ###methods###
    """search methods"""
    def search_component_informations(self):
        """
            method used for search the informations of the component on the computer
            (each component has its own method: here nothing is searched)

                return:
                    dict
        """
        return {
            'componentName': self.componentName,
            'componentType': self.componentType,
            'systemId': self.systemId
        }

    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations of the component on the computer

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.restore_component_informations(self.search_component_informations())
            self.update_update_informations()
            success = True

        return success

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
                # the other informations are searched on the computer: they can not be chosen
                if "systemId" in updateData.keys():
                    self.systemId = updateData["systemId"]
                    success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.mainSystemComponent import *
from classes.systems.systemComponents.operatingSystems.operatingSystem import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import OperatingSystemTool

"""basic values"""
BASIC_DESCRIPTION = "instance of main operating system"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the operating system of the computer which executes the program, searched with the OperatingSystemTool"

class MainOperatingSystem(MainSystemComponent, OperatingSystem):
    """
        class contained all informations of the operating system of the computer which executes the program, searched with the OperatingSystemTool:
            heritage:
                MainClass
                SystemComponent
                MainSystemComponent
                OperatingSystem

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

                operating system informations (snapshot of the computer at the last search):
                    operatingSystemRelease: release of the operating system (str) (readonly)
                    operatingSystemVersion: complete version of the operating system (str) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: MainOperatingSystem)
                    __init_from_json__: method used for initialize the class from json value (return: MainOperatingSystem)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: MainOperatingSystem)

                search methods:
                    search_component_informations: method used for search the informations of the component on the computer (return: dict)

                refresh methods:
                    refresh: method used for search again the informations of the component on the computer (return: bool)
    """

    def __init__(self, componentType: str = "mainOperatingSystem", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "MainOperatingSystem", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MainOperatingSystem", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            OperatingSystem.__init__(self,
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
                    MainOperatingSystem
        """
        self = False

        try:
            if MainOperatingSystem.check_attribute_type_conformity(data, dict):
                try:
                    self = MainOperatingSystem(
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
                    MainOperatingSystem
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = MainOperatingSystem.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    MainOperatingSystem
        """
        self = dictData = False

        try:
            if MainOperatingSystem.check_attribute_type_conformity(data, bytes):
                self = MainOperatingSystem.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def operatingSystemRelease(self):
        return self._operatingSystemRelease

    @operatingSystemRelease.setter
    def operatingSystemRelease(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def operatingSystemVersion(self):
        return self._operatingSystemVersion

    @operatingSystemVersion.setter
    def operatingSystemVersion(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """search methods"""
    def search_component_informations(self):
        """
            method used for search the informations of the operating system on the computer with the OperatingSystemTool

                return:
                    dict
        """
        informations = OperatingSystemTool.get_operating_system_informations()

        return {
            'componentName': informations["name"],
            'componentType': self.componentType,
            'systemId': self.systemId,
            'operatingSystemRelease': informations["release"],
            'operatingSystemVersion': informations["version"]
        }

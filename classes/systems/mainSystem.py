"""extra import"""
import json

"""core imports"""
from classes.systems.system import *
from classes.tools.systemTools.systemTool import SystemTool

"""basic values"""
BASIC_DESCRIPTION = "instance of main system"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the computer which executes the program, searched with the SystemTool"

class MainSystem(System):
    """
        class contained all informations of the computer which executes the program, searched with the SystemTool:
            heritage:
                MainClass
                System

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

                system informations (snapshot of the computer at the last search):
                    systemName: name of the system on the network (str) (readonly)
                    systemMachine: type of machine of the system ("AMD64", "x86_64", "arm64") (str) (readonly)
                    systemMacAddress: mac address of the system (str) (readonly)
                    systemIp: ip address of the system on its local network (str) (readonly)
                    systemBootDatetime: datetime of the last start of the system (datetime or None) (readonly)
                    systemBootDatetimeIsoFormat (str) (readonly)
                    systemDatetime: datetime of the system when its informations were read (datetime or None) (readonly)
                    systemDatetimeIsoFormat (str) (readonly)
                    systemComponents: components of the system, each key contains a component or a list of components (dict) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: MainSystem)
                    __init_from_json__: method used for initialize the class from json value (return: MainSystem)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: MainSystem)

                search methods:
                    search_system_informations: method used for search the informations of the computer (return: bool)
                    search_system_components: method used for search the components of the computer (return: dict)

                refresh methods:
                    refresh: method used for search again the informations and the components of the computer (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "MainSystem", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MainSystem", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            System.__init__(self,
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

            self.search_system_informations()

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict, the saved informations are kept

                return:
                    MainSystem
        """
        self = False

        try:
            if MainSystem.check_attribute_type_conformity(data, dict):
                try:
                    self = MainSystem(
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
                    MainSystem
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = MainSystem.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    MainSystem
        """
        self = dictData = False

        try:
            if MainSystem.check_attribute_type_conformity(data, bytes):
                self = MainSystem.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def systemName(self):
        return self._systemName

    @systemName.setter
    def systemName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemMachine(self):
        return self._systemMachine

    @systemMachine.setter
    def systemMachine(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemMacAddress(self):
        return self._systemMacAddress

    @systemMacAddress.setter
    def systemMacAddress(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemIp(self):
        return self._systemIp

    @systemIp.setter
    def systemIp(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemBootDatetime(self):
        return self._systemBootDatetime

    @systemBootDatetime.setter
    def systemBootDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemDatetime(self):
        return self._systemDatetime

    @systemDatetime.setter
    def systemDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def systemComponents(self):
        # locked system: the dict given can be changed without effect on the system
        if self.readOnly and self.check_attribute_type_conformity(self._systemComponents, dict):
            return System.copy_components(self._systemComponents)

        return self._systemComponents

    @systemComponents.setter
    def systemComponents(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """search methods"""
    def search_system_informations(self):
        """
            method used for search the informations of the computer with the SystemTool, the components added by the user are kept

                return:
                    bool
        """
        informations = SystemTool.get_system_informations()
        systemComponents = self.systemComponents | self.search_system_components()

        self._systemName = informations["name"]
        self._systemMachine = informations["machine"]
        self._systemMacAddress = informations["macAddress"]
        self._systemIp = informations["ip"]
        self._systemBootDatetime = self.convert_system_datetime(informations["bootDatetime"], "systemBootDatetime")
        self._systemDatetime = self.convert_system_datetime(informations["datetime"], "systemDatetime")
        self._systemComponents = systemComponents

        return True

    def search_system_components(self):
        """
            method used for search the components of the computer

                return:
                    dict (processor, operatingSystem, ram, stockages (list))
        """
        stockages = []

        for stockagePath in SystemStockageTool.get_stockage_paths():
            stockages.append(MainSystemStockage(folderPath=stockagePath, systemId=self.id))

        return {
            'processor': MainProcessor(systemId=self.id),
            'operatingSystem': MainOperatingSystem(systemId=self.id),
            'ram': MainRam(systemId=self.id),
            'stockages': stockages
        }

    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations and the components of the computer

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            self.search_system_informations()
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
        # the informations of the system are searched on the computer: they can not be chosen
        return MainClass.update(self, updateData)

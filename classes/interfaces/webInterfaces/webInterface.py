"""extra import"""
from pathlib import Path

"""core imports"""
from globalValues import HOME_FOLDER_NAME
from globalValues import INTERFACE_CHOICES_FILE_NAME
from globalValues import WEB_FOLDER_NAME
from globalValues import WEB_INTERFACE_LAUNCHER_FILE_NAME
from globalValues import WEB_INTERFACE_NAME
from globalValues import WEB_LOCAL_ADDRESS
from globalValues import WEB_PORT
from classes.interfaces.graphicInterfaces.graphicInterface import GraphicInterface
from classes.interfaces.interface import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.webTools.webTool import WebTool

"""basic values"""
BASIC_DESCRIPTION = "instance of web interface"
BASIC_CLASS_DESCRIPTION = "web interface of a system: the graphic interface, shown in the browsers of the house"

class WebInterface(Interface):
    """
        web interface of a system: the graphic interface, shown in the browsers of the house:

            example:
                homeAutomationEngine.webInterface = WebInterface(interfaceSystemName="homeAutomationEngine", interfaceIsOpenToTheHouse=True, readOnly=False)
                homeAutomationEngine.webInterface.set_graphic_interface(homeAutomationEngine.graphicInterface)
                homeAutomationEngine.webInterface.enable()

                print(homeAutomationEngine.webInterface.get_url())

            - each visitor logs in with its account, and has its own window: see WebApplication, the class of the server
            - what the browser shows is the window of the graphic interface itself: a change of its design is never written two times
            - if the graphic interface of the system can not be opened in a browser, the one of senna takes its place, as on the screen

            heritage:
                MainClass
                Interface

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
                interfaceName: str
                interfaceSystemName: str
                interfaceDirectory: str
                interfaceLauncherPath: str
                interfaceStartsWithSystem: bool
                interfaceIsSpared: bool
                interfacePort: int
                interfaceIsOpenToTheHouse: bool
                interfaceGraphicDirectory: str
                interfaceGraphicLauncherPath: str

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

                web interface informations:
                    interfacePort: port of the computer where the browsers enter (int)
                    interfaceIsOpenToTheHouse: allow to know who can enter: only the computer itself (False), or all the computers and phones of the house, with https (True) (bool)
                    interfaceGraphicDirectory: folder of the graphic interface shown in the browsers (empty: the one of senna), see set_graphic_interface (str)
                    interfaceGraphicLauncherPath: python file which opens the graphic interface shown in the browsers (empty: the one of senna), see set_graphic_interface (str)
                    interfaceState: state of the interface now: closed, open, crashed or spared (the spare interface has taken its place) (str) (readonly)
                    interfaceName: name of the interface, example: graphicInterface (str)
                    interfaceSystemName: name of the system which uses the interface, example: homeAutomationEngine (str)
                    interfaceDirectory: folder of the interface: its data folder keeps its choices and its log (empty: a folder is chosen at the first enable) (str)
                    interfaceLauncherPath: python file which opens the interface of the system (empty: the one of senna) (str)
                    interfaceStartsWithSystem: allow to know if the interface must be opened at the same time as the system, see start_with_system (bool)
                    interfaceIsSpared: allow to know if the spare interface is opened after too many crashes (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WebInterface)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WebInterface)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WebInterface)
                    get_senna_launcher_path: method used for get the file which opens the web interface of senna (return: str)

                check methods:
                    check_interfacePort_conformity: method used for check the interfacePort attribute conformity (return: bool)
                    check_interfaceIsOpenToTheHouse_conformity: method used for check the interfaceIsOpenToTheHouse attribute conformity (return: bool)
                    check_interfaceGraphicDirectory_conformity: method used for check the interfaceGraphicDirectory attribute conformity (return: bool)
                    check_interfaceGraphicLauncherPath_conformity: method used for check the interfaceGraphicLauncherPath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                graphic interface methods:
                    set_graphic_interface: method used for show a graphic interface in the browsers: the same window, with the same folder. What changes in it also changes in the browsers (return: bool (False if the class is locked or if the value is not a GraphicInterface))
                    get_graphic_directory: method used for get the folder of the graphic interface shown in the browsers (return: str)
                    get_url: method used for get the address to write in a browser (return: str)

                parameters methods:
                    get_launcher_path: method used for get the file which opens the server: the one of the system, or the one of senna (return: str)
                    get_spare_command: method used for get the program opened after too many crashes: the web interface of senna (return: list of str)
                    get_basic_directory: method used for choose the folder of the interface if interfaceDirectory is empty: the one used when the user opens the server by hand (return: str)
                    get_server_choices: method used for get the parameters given to the server (return: dict (names read by read_interface_choices of the WebApplication))
                    prepare_directory: method used for create the folder of the interface before its opening, and write the parameters of the server in it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, interfacePort: int = WEB_PORT, interfaceIsOpenToTheHouse: bool = False, interfaceGraphicDirectory: str = "", interfaceGraphicLauncherPath: str = "", interfaceName: str = WEB_INTERFACE_NAME, interfaceSystemName: str = "", interfaceDirectory: str = "", interfaceLauncherPath: str = "", interfaceStartsWithSystem: bool = True, interfaceIsSpared: bool = True, id: int = 0, readOnly: bool = True, classType: str = "WebInterface", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WebInterface", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Interface.__init__(self,
                               interfaceName=interfaceName,
                               interfaceSystemName=interfaceSystemName,
                               interfaceDirectory=interfaceDirectory,
                               interfaceLauncherPath=interfaceLauncherPath,
                               interfaceStartsWithSystem=interfaceStartsWithSystem,
                               interfaceIsSpared=interfaceIsSpared,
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

            if NetworkTool.check_port_conformity(interfacePort):
                if self.check_attribute_type_conformity(interfaceIsOpenToTheHouse, bool):
                    if self.check_attribute_type_conformity(interfaceGraphicDirectory, str):
                        if self.check_attribute_type_conformity(interfaceGraphicLauncherPath, str):
                            self._interfacePort = interfacePort
                            self._interfaceIsOpenToTheHouse = interfaceIsOpenToTheHouse
                            self._interfaceGraphicDirectory = interfaceGraphicDirectory
                            self._interfaceGraphicLauncherPath = interfaceGraphicLauncherPath
                        else:
                            raise TypeError("interfaceGraphicLauncherPath must be str")
                    else:
                        raise TypeError("interfaceGraphicDirectory must be str")
                else:
                    raise TypeError("interfaceIsOpenToTheHouse must be bool")
            else:
                raise TypeError("interfacePort must be a port (from 1 to 65535)")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_senna_launcher_path():
        """
            method used for get the file which opens the web interface of senna

                return:
                    str
        """
        return str(Path(__file__).resolve().parents[3] / WEB_INTERFACE_LAUNCHER_FILE_NAME)

    ###Properties###
    @property
    def interfacePort(self):
        return self._interfacePort

    @interfacePort.setter
    def interfacePort(self, value):
        if self.readOnly == False:
            if NetworkTool.check_port_conformity(value):
                self._interfacePort = value
                self.update_update_informations()
            else:
                raise TypeError("interfacePort must be a port (from 1 to 65535)")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceIsOpenToTheHouse(self):
        return self._interfaceIsOpenToTheHouse

    @interfaceIsOpenToTheHouse.setter
    def interfaceIsOpenToTheHouse(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._interfaceIsOpenToTheHouse = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceIsOpenToTheHouse must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceGraphicDirectory(self):
        return self._interfaceGraphicDirectory

    @interfaceGraphicDirectory.setter
    def interfaceGraphicDirectory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._interfaceGraphicDirectory = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceGraphicDirectory must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceGraphicLauncherPath(self):
        return self._interfaceGraphicLauncherPath

    @interfaceGraphicLauncherPath.setter
    def interfaceGraphicLauncherPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._interfaceGraphicLauncherPath = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceGraphicLauncherPath must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_interfacePort_conformity(self):
        """
            method used for check the interfacePort attribute conformity

                return:
                    bool
        """
        interfacePortIsConform = False

        if NetworkTool.check_port_conformity(self.interfacePort):
            interfacePortIsConform = True

        return interfacePortIsConform

    def check_interfaceIsOpenToTheHouse_conformity(self):
        """
            method used for check the interfaceIsOpenToTheHouse attribute conformity

                return:
                    bool
        """
        interfaceIsOpenToTheHouseIsConform = False

        if self.check_attribute_type_conformity(self.interfaceIsOpenToTheHouse, bool):
            interfaceIsOpenToTheHouseIsConform = True

        return interfaceIsOpenToTheHouseIsConform

    def check_interfaceGraphicDirectory_conformity(self):
        """
            method used for check the interfaceGraphicDirectory attribute conformity

                return:
                    bool
        """
        interfaceGraphicDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.interfaceGraphicDirectory, str):
            interfaceGraphicDirectoryIsConform = True

        return interfaceGraphicDirectoryIsConform

    def check_interfaceGraphicLauncherPath_conformity(self):
        """
            method used for check the interfaceGraphicLauncherPath attribute conformity

                return:
                    bool
        """
        interfaceGraphicLauncherPathIsConform = False

        if self.check_attribute_type_conformity(self.interfaceGraphicLauncherPath, str):
            interfaceGraphicLauncherPathIsConform = True

        return interfaceGraphicLauncherPathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Interface.check_attributes_conformity(self):
            if all([self.check_interfacePort_conformity(),
                    self.check_interfaceIsOpenToTheHouse_conformity(),
                    self.check_interfaceGraphicDirectory_conformity(),
                    self.check_interfaceGraphicLauncherPath_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """graphic interface methods"""
    def set_graphic_interface(self, graphicInterface: GraphicInterface):
        """
            method used for show a graphic interface in the browsers: the same window, with the same folder. What changes in it also changes in the browsers
            (the graphic interface does not need to be enabled: a computer without screen can only have a web interface)

                return:
                    bool (False if the class is locked or if the value is not a GraphicInterface)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(graphicInterface, GraphicInterface):
            self.interfaceGraphicDirectory = graphicInterface.interfaceDirectory or graphicInterface.get_basic_directory()
            self.interfaceGraphicLauncherPath = graphicInterface.interfaceLauncherPath
            success = True

        return success

    def get_graphic_directory(self):
        """
            method used for get the folder of the graphic interface shown in the browsers

                return:
                    str
        """
        return self.interfaceGraphicDirectory or Interface.get_user_path(HOME_FOLDER_NAME)

    def get_url(self):
        """
            method used for get the address to write in a browser

                return:
                    str
        """
        protocol, address = "http", WEB_LOCAL_ADDRESS

        if self.interfaceIsOpenToTheHouse:
            protocol, address = "https", WebTool.get_house_address()

        return f"{protocol}://{address}:{self.interfacePort}"

    """parameters methods"""
    def get_launcher_path(self):
        """
            method used for get the file which opens the server: the one of the system, or the one of senna

                return:
                    str
        """
        return self.interfaceLauncherPath or WebInterface.get_senna_launcher_path()

    def get_spare_command(self):
        """
            method used for get the program opened after too many crashes: the web interface of senna

                return:
                    list of str
        """
        return [ProcessTool.get_python_path(), WebInterface.get_senna_launcher_path(), self.interfaceDirectory]

    def get_basic_directory(self):
        """
            method used for choose the folder of the interface if interfaceDirectory is empty: the one used when the user opens the server by hand

                return:
                    str
        """
        return Interface.get_user_path(WEB_FOLDER_NAME)

    def get_server_choices(self):
        """
            method used for get the parameters given to the server

                return:
                    dict (names read by read_interface_choices of the WebApplication)
        """
        return {"port": self.interfacePort, "isOpenToTheHouse": self.interfaceIsOpenToTheHouse, "homeDirectory": self.get_graphic_directory(), "launcherPath": self.interfaceGraphicLauncherPath, "isSpared": self.interfaceIsSpared}

    def prepare_directory(self):
        """
            method used for create the folder of the interface before its opening, and write the parameters of the server in it

                return:
                    bool
        """
        return Interface.prepare_directory(self) and JsonFileTool.write_json_file(self.get_data_path(INTERFACE_CHOICES_FILE_NAME), self.get_server_choices())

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
                for key in ["interfacePort", "interfaceIsOpenToTheHouse", "interfaceGraphicDirectory", "interfaceGraphicLauncherPath"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if Interface.update(self, updateData):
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
            superData = Interface.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'interfacePort': self.interfacePort,
                    'interfaceIsOpenToTheHouse': self.interfaceIsOpenToTheHouse,
                    'interfaceGraphicDirectory': self.interfaceGraphicDirectory,
                    'interfaceGraphicLauncherPath': self.interfaceGraphicLauncherPath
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
                    self.interfacePort = data['interfacePort']
                    self.interfaceIsOpenToTheHouse = data['interfaceIsOpenToTheHouse']
                    self.interfaceGraphicDirectory = data['interfaceGraphicDirectory']
                    self.interfaceGraphicLauncherPath = data['interfaceGraphicLauncherPath']

                    if Interface.from_dict(self, data):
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
            return (f"{Interface.__str__(self)}\
                interfacePort: {self.interfacePort}\n\
                interfaceIsOpenToTheHouse: {self.interfaceIsOpenToTheHouse}\n\
                interfaceGraphicDirectory: {self.interfaceGraphicDirectory}\n\
                interfaceGraphicLauncherPath: {self.interfaceGraphicLauncherPath}\n")
        else:
            return NOT_CONFORM_TEXT

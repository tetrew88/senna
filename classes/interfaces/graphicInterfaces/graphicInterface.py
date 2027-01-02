"""extra import"""
from pathlib import Path

"""core imports"""
from globalValues import GRAPHIC_INTERFACE_LAUNCHER_FILE_NAME
from globalValues import GRAPHIC_INTERFACE_LOCK_DELAY
from globalValues import GRAPHIC_INTERFACE_NAME
from globalValues import GRAPHIC_TASK_BAR_ALIGNMENTS
from globalValues import GRAPHIC_TASK_BAR_SIDES
from globalValues import HOME_FOLDER_NAME
from globalValues import INTERFACE_CHOICES_FILE_NAME
from classes.interfaces.interface import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic interface"
BASIC_CLASS_DESCRIPTION = "graphic interface of a system: a window on the screen of the computer"

class GraphicInterface(Interface):
    """
        graphic interface of a system: a window on the screen of the computer:

            example:
                homeAutomationEngine.graphicInterface = GraphicInterface(interfaceSystemName="homeAutomationEngine", interfaceIsFullScreen=True, readOnly=False)
                homeAutomationEngine.graphicInterface.enable()

            - without interfaceLauncherPath, it is the interface of senna: see GraphicInterfaceApplication, the class of its window
            - a system which has its own window gives its launcher: the interface of senna is then the spare one
            - the parameters are the first choices of the window: what the user changes in the settings is stronger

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
                interfaceIsFullScreen: bool
                interfaceBarSide: str
                interfaceBarAlignment: str
                interfaceLockDelay: int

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

                graphic interface informations:
                    interfaceIsFullScreen: allow to know if the window takes all the screen (bool)
                    interfaceBarSide: side of the window where the task bar is: left or bottom (str)
                    interfaceBarAlignment: place of the pages and of the shortcuts in the bar: start (left, or top on the side of the window), center or end (str)
                    interfaceLockDelay: duration in seconds without touch before the lock of the session of the user (0: never) (int)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicInterface)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicInterface)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicInterface)
                    check_lock_delay_conformity: method used for check if a value is a duration in seconds, 0 for never (return: bool)
                    get_senna_launcher_path: method used for get the file which opens the graphic interface of senna (return: str)

                check methods:
                    check_interfaceIsFullScreen_conformity: method used for check the interfaceIsFullScreen attribute conformity (return: bool)
                    check_interfaceBarSide_conformity: method used for check the interfaceBarSide attribute conformity (return: bool)
                    check_interfaceBarAlignment_conformity: method used for check the interfaceBarAlignment attribute conformity (return: bool)
                    check_interfaceLockDelay_conformity: method used for check the interfaceLockDelay attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parameters methods:
                    get_launcher_path: method used for get the file which opens the window: the one of the system, or the one of senna (return: str)
                    get_spare_command: method used for get the program opened after too many crashes: the graphic interface of senna (return: list of str)
                    get_basic_directory: method used for choose the folder of the interface if interfaceDirectory is empty: the one used when the user opens the window by hand (return: str)
                    get_first_choices: method used for get the parameters given to the window (return: dict (names of the choices of GraphicInterfaceApplication, see HOME_CHOICES))
                    prepare_directory: method used for create the folder of the interface before its opening, and write the first choices of the window in it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, interfaceIsFullScreen: bool = False, interfaceBarSide: str = "left", interfaceBarAlignment: str = "start", interfaceLockDelay: int = GRAPHIC_INTERFACE_LOCK_DELAY, interfaceName: str = GRAPHIC_INTERFACE_NAME, interfaceSystemName: str = "", interfaceDirectory: str = "", interfaceLauncherPath: str = "", interfaceStartsWithSystem: bool = True, interfaceIsSpared: bool = True, id: int = 0, readOnly: bool = True, classType: str = "GraphicInterface", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicInterface", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(interfaceIsFullScreen, bool):
                if interfaceBarSide in GRAPHIC_TASK_BAR_SIDES:
                    if interfaceBarAlignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
                        if GraphicInterface.check_lock_delay_conformity(interfaceLockDelay):
                            self._interfaceIsFullScreen = interfaceIsFullScreen
                            self._interfaceBarSide = interfaceBarSide
                            self._interfaceBarAlignment = interfaceBarAlignment
                            self._interfaceLockDelay = interfaceLockDelay
                        else:
                            raise TypeError("interfaceLockDelay must be a positive int or 0")
                    else:
                        raise TypeError("interfaceBarAlignment must be start, center or end")
                else:
                    raise TypeError("interfaceBarSide must be left or bottom")
            else:
                raise TypeError("interfaceIsFullScreen must be bool")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_lock_delay_conformity(delay: int):
        """
            method used for check if a value is a duration in seconds, 0 for never
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        return GraphicInterface.check_attribute_type_conformity(delay, int) and GraphicInterface.check_attribute_type_conformity(delay, bool) == False and delay >= 0

    @staticmethod
    def get_senna_launcher_path():
        """
            method used for get the file which opens the graphic interface of senna

                return:
                    str
        """
        return str(Path(__file__).resolve().parents[3] / GRAPHIC_INTERFACE_LAUNCHER_FILE_NAME)

    ###Properties###
    @property
    def interfaceIsFullScreen(self):
        return self._interfaceIsFullScreen

    @interfaceIsFullScreen.setter
    def interfaceIsFullScreen(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._interfaceIsFullScreen = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceIsFullScreen must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceBarSide(self):
        return self._interfaceBarSide

    @interfaceBarSide.setter
    def interfaceBarSide(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_SIDES:
                self._interfaceBarSide = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceBarSide must be left or bottom")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceBarAlignment(self):
        return self._interfaceBarAlignment

    @interfaceBarAlignment.setter
    def interfaceBarAlignment(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_TASK_BAR_ALIGNMENTS:
                self._interfaceBarAlignment = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceBarAlignment must be start, center or end")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceLockDelay(self):
        return self._interfaceLockDelay

    @interfaceLockDelay.setter
    def interfaceLockDelay(self, value):
        if self.readOnly == False:
            if GraphicInterface.check_lock_delay_conformity(value):
                self._interfaceLockDelay = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceLockDelay must be a positive int or 0")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_interfaceIsFullScreen_conformity(self):
        """
            method used for check the interfaceIsFullScreen attribute conformity

                return:
                    bool
        """
        interfaceIsFullScreenIsConform = False

        if self.check_attribute_type_conformity(self.interfaceIsFullScreen, bool):
            interfaceIsFullScreenIsConform = True

        return interfaceIsFullScreenIsConform

    def check_interfaceBarSide_conformity(self):
        """
            method used for check the interfaceBarSide attribute conformity

                return:
                    bool
        """
        interfaceBarSideIsConform = False

        if self.interfaceBarSide in GRAPHIC_TASK_BAR_SIDES:
            interfaceBarSideIsConform = True

        return interfaceBarSideIsConform

    def check_interfaceBarAlignment_conformity(self):
        """
            method used for check the interfaceBarAlignment attribute conformity

                return:
                    bool
        """
        interfaceBarAlignmentIsConform = False

        if self.interfaceBarAlignment in GRAPHIC_TASK_BAR_ALIGNMENTS:
            interfaceBarAlignmentIsConform = True

        return interfaceBarAlignmentIsConform

    def check_interfaceLockDelay_conformity(self):
        """
            method used for check the interfaceLockDelay attribute conformity

                return:
                    bool
        """
        interfaceLockDelayIsConform = False

        if GraphicInterface.check_lock_delay_conformity(self.interfaceLockDelay):
            interfaceLockDelayIsConform = True

        return interfaceLockDelayIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Interface.check_attributes_conformity(self):
            if all([self.check_interfaceIsFullScreen_conformity(),
                    self.check_interfaceBarSide_conformity(),
                    self.check_interfaceBarAlignment_conformity(),
                    self.check_interfaceLockDelay_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parameters methods"""
    def get_launcher_path(self):
        """
            method used for get the file which opens the window: the one of the system, or the one of senna

                return:
                    str
        """
        return self.interfaceLauncherPath or GraphicInterface.get_senna_launcher_path()

    def get_spare_command(self):
        """
            method used for get the program opened after too many crashes: the graphic interface of senna

                return:
                    list of str
        """
        return [ProcessTool.get_python_path(), GraphicInterface.get_senna_launcher_path(), self.interfaceDirectory]

    def get_basic_directory(self):
        """
            method used for choose the folder of the interface if interfaceDirectory is empty: the one used when the user opens the window by hand

                return:
                    str
        """
        return Interface.get_user_path(HOME_FOLDER_NAME)

    def get_first_choices(self):
        """
            method used for get the parameters given to the window

                return:
                    dict (names of the choices of GraphicInterfaceApplication, see HOME_CHOICES)
        """
        return {"windowIsFullScreen": self.interfaceIsFullScreen, "taskBarSide": self.interfaceBarSide, "taskBarAlignment": self.interfaceBarAlignment, "lockDelay": self.interfaceLockDelay}

    def prepare_directory(self):
        """
            method used for create the folder of the interface before its opening, and write the first choices of the window in it

                return:
                    bool
        """
        return Interface.prepare_directory(self) and JsonFileTool.write_json_file(self.get_data_path(INTERFACE_CHOICES_FILE_NAME), self.get_first_choices())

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
                for key in ["interfaceIsFullScreen", "interfaceBarSide", "interfaceBarAlignment", "interfaceLockDelay"]:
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
                    'interfaceIsFullScreen': self.interfaceIsFullScreen,
                    'interfaceBarSide': self.interfaceBarSide,
                    'interfaceBarAlignment': self.interfaceBarAlignment,
                    'interfaceLockDelay': self.interfaceLockDelay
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
                    self.interfaceIsFullScreen = data['interfaceIsFullScreen']
                    self.interfaceBarSide = data['interfaceBarSide']
                    self.interfaceBarAlignment = data['interfaceBarAlignment']
                    self.interfaceLockDelay = data['interfaceLockDelay']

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
                interfaceIsFullScreen: {self.interfaceIsFullScreen}\n\
                interfaceBarSide: {self.interfaceBarSide}\n\
                interfaceBarAlignment: {self.interfaceBarAlignment}\n\
                interfaceLockDelay: {self.interfaceLockDelay}\n")
        else:
            return NOT_CONFORM_TEXT

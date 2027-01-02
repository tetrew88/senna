"""extra import"""
import os

"""core imports"""
from globalValues import APPLICATION_DATA_FOLDER_NAME
from globalValues import APPLICATION_RUNNING_FILE_NAME
from globalValues import INTERFACE_ALREADY_ENABLED
from globalValues import INTERFACE_CLOSED
from globalValues import INTERFACE_CRASHED
from globalValues import INTERFACE_LOG_FILE_NAME
from globalValues import INTERFACE_NO_LAUNCHER
from globalValues import INTERFACE_NOT_ENABLED
from globalValues import INTERFACE_NOT_STARTED
from globalValues import INTERFACE_OPEN
from globalValues import INTERFACE_PROCESS_NAME
from globalValues import INTERFACE_SPARED
from globalValues import INTERFACE_STILL_RUNNING
from globalValues import INTERFACE_STOP_TIMEOUT
from globalValues import PROCESS_CRASHED
from globalValues import PROCESS_RUNNING
from globalValues import PROCESS_STOPPED
from globalValues import PROCESS_WAITING
from globalValues import SPARE_INTERFACE_PROCESS_NAME
from globalValues import SENNA_USER_FOLDER_NAME
from classes.interfaces.interfaceMonitor import InterfaceMonitor
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.processTools.processTool import ProcessTool
from classes.utils.processes.sennaProcess import SennaProcess
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of interface"
BASIC_CLASS_DESCRIPTION = "class mother of all the interfaces between a system and its users: graphic interface, web interface..."

class Interface(MainClass):
    """
        class mother of all the interfaces between a system and its users: graphic interface, web interface...:

            a system has an interface as a parameter, and chooses when it is open:

                homeAutomationEngine.graphicInterface = GraphicInterface(interfaceSystemName="homeAutomationEngine", readOnly=False)
                homeAutomationEngine.graphicInterface.enable()
                homeAutomationEngine.graphicInterface.interfaceState     -> "open"
                homeAutomationEngine.graphicInterface.disable()

            - the interface is opened in its own program: a crash of the interface never stops the system, and it is opened again
            - after too many crashes, the spare interface takes its place (see get_spare_command)

            for write a new kind of interface: a daughter which gives the file to start (see get_launcher_path)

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
                interfaceName: str
                interfaceSystemName: str
                interfaceDirectory: str
                interfaceLauncherPath: str
                interfaceStartsWithSystem: bool
                interfaceIsSpared: bool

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

                interface informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Interface)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Interface)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Interface)
                    get_user_path: method used for get the path of a folder of senna in the folder of the user (return: str)

                check methods:
                    check_interfaceName_conformity: method used for check the interfaceName attribute conformity (return: bool)
                    check_interfaceSystemName_conformity: method used for check the interfaceSystemName attribute conformity (return: bool)
                    check_interfaceDirectory_conformity: method used for check the interfaceDirectory attribute conformity (return: bool)
                    check_interfaceLauncherPath_conformity: method used for check the interfaceLauncherPath attribute conformity (return: bool)
                    check_interfaceStartsWithSystem_conformity: method used for check the interfaceStartsWithSystem attribute conformity (return: bool)
                    check_interfaceIsSpared_conformity: method used for check the interfaceIsSpared attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                use methods:
                    enable: method used by a system for open its interface, and keep it open: it is opened again if it crashes (return: bool (False if the class is locked, if it is already enabled, or if the program can not be started))
                    disable: method used by a system for close its interface, the system continues: the program is first asked to close itself (return: bool (False if the class is locked, if it is not enabled, or if it is still in progress after the timeout))
                    restart: method used for close then open the interface, for example after a change of its parameters (return: bool (False if it can not be closed or opened))
                    start_with_system: method called by a system at its start: the interface is only opened if interfaceStartsWithSystem is True (return: bool (True if the interface is enabled))

                state methods:
                    is_enabled: method used for know if the interface is open, or will be opened again after a crash (return: bool (False if nobody opened it, if the user closed it, or after too many crashes))
                    is_open: method used for know if the user has an interface now: the one of the system, or the spare one (return: bool)
                    get_process: method used for get the program of the interface (return: SennaProcess (None if it is not enabled))
                    get_interface_state: method used by interfaceState for read the state of the program (return: str (see INTERFACE_STATES))

                parameters methods:
                    get_launcher_path: method used for get the file which opens the interface, a daughter gives the one of senna when interfaceLauncherPath is empty (return: str ("" if there is no file))
                    get_interface_command: method used for get the program of the interface: the python of senna executes the launcher, which receives the folder of the interface (return: list of str ([] if there is no launcher))
                    get_spare_command: method written again by a daughter which has an interface of senna: the program opened after too many crashes (return: list of str ([]: no spare interface))
                    get_basic_directory: method used for choose the folder of the interface if interfaceDirectory is empty: in the folder .senna of the user (return: str)
                    prepare_directory: method used for create the folder of the interface before its opening, a daughter writes its parameters in it (return: bool)
                    get_data_path: method used for get the path of a file of the data folder of the interface ("" for the folder) (return: str)

                program methods:
                    get_interface_monitor: method used for get the class which watches the program, created the first time (return: InterfaceMonitor)
                    open_program: method used by enable for start the program, it is watched just after (return: bool)
                    create_process: method used for create the program of the interface: if the user already opened it by hand, this one is watched (return: SennaProcess)
                    close_program: method used by disable for close the program: it is asked, then stopped by force if it does not answer (return: bool)

                event methods:
                    on_event: method called for each event and each error of the interface: written again by a system for react to them, or give them to its buses (return: None)
                    get_event_classes: method used for get the classes of the events and of the errors of the interface: a daughter adds its own ones (return: dict ({operation: class}))
                    receive_process_event: method called by the InterfaceMonitor for each event of the program: the interface gives its own events (return: None)
                    emit_interface_event: method used for create an event about the interface and give it to on_event, after its writing in the log (return: bool (False if on_event failed))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # class which watches the program, never saved
    _interfaceMonitor = None

    def __init__(self, interfaceName: str = "", interfaceSystemName: str = "", interfaceDirectory: str = "", interfaceLauncherPath: str = "", interfaceStartsWithSystem: bool = True, interfaceIsSpared: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Interface", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Interface", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(interfaceName, str):
                if self.check_attribute_type_conformity(interfaceSystemName, str):
                    if self.check_attribute_type_conformity(interfaceDirectory, str):
                        if self.check_attribute_type_conformity(interfaceLauncherPath, str):
                            if self.check_attribute_type_conformity(interfaceStartsWithSystem, bool):
                                if self.check_attribute_type_conformity(interfaceIsSpared, bool):
                                    self._interfaceName = interfaceName
                                    self._interfaceSystemName = interfaceSystemName
                                    self._interfaceDirectory = interfaceDirectory
                                    self._interfaceLauncherPath = interfaceLauncherPath
                                    self._interfaceStartsWithSystem = interfaceStartsWithSystem
                                    self._interfaceIsSpared = interfaceIsSpared
                                else:
                                    raise TypeError("interfaceIsSpared must be bool")
                            else:
                                raise TypeError("interfaceStartsWithSystem must be bool")
                        else:
                            raise TypeError("interfaceLauncherPath must be str")
                    else:
                        raise TypeError("interfaceDirectory must be str")
                else:
                    raise TypeError("interfaceSystemName must be str")
            else:
                raise TypeError("interfaceName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_user_path(name: str):
        """
            method used for get the path of a folder of senna in the folder of the user

                return:
                    str
        """
        return os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, name)

    ###Properties###
    @property
    def interfaceName(self):
        return self._interfaceName

    @interfaceName.setter
    def interfaceName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._interfaceName = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceSystemName(self):
        return self._interfaceSystemName

    @interfaceSystemName.setter
    def interfaceSystemName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._interfaceSystemName = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceSystemName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceDirectory(self):
        return self._interfaceDirectory

    @interfaceDirectory.setter
    def interfaceDirectory(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._interfaceDirectory = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceDirectory must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceLauncherPath(self):
        return self._interfaceLauncherPath

    @interfaceLauncherPath.setter
    def interfaceLauncherPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._interfaceLauncherPath = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceLauncherPath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceStartsWithSystem(self):
        return self._interfaceStartsWithSystem

    @interfaceStartsWithSystem.setter
    def interfaceStartsWithSystem(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._interfaceStartsWithSystem = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceStartsWithSystem must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceIsSpared(self):
        return self._interfaceIsSpared

    @interfaceIsSpared.setter
    def interfaceIsSpared(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._interfaceIsSpared = value
                self.update_update_informations()
            else:
                raise TypeError("interfaceIsSpared must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def interfaceState(self):
        return self.get_interface_state()

    @interfaceState.setter
    def interfaceState(self, value):
        raise PermissionError("readOnly attribute, see enable and disable")

    ###methods###
    """check methods"""
    def check_interfaceName_conformity(self):
        """
            method used for check the interfaceName attribute conformity

                return:
                    bool
        """
        interfaceNameIsConform = False

        if self.check_attribute_type_conformity(self.interfaceName, str):
            interfaceNameIsConform = True

        return interfaceNameIsConform

    def check_interfaceSystemName_conformity(self):
        """
            method used for check the interfaceSystemName attribute conformity

                return:
                    bool
        """
        interfaceSystemNameIsConform = False

        if self.check_attribute_type_conformity(self.interfaceSystemName, str):
            interfaceSystemNameIsConform = True

        return interfaceSystemNameIsConform

    def check_interfaceDirectory_conformity(self):
        """
            method used for check the interfaceDirectory attribute conformity

                return:
                    bool
        """
        interfaceDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.interfaceDirectory, str):
            interfaceDirectoryIsConform = True

        return interfaceDirectoryIsConform

    def check_interfaceLauncherPath_conformity(self):
        """
            method used for check the interfaceLauncherPath attribute conformity

                return:
                    bool
        """
        interfaceLauncherPathIsConform = False

        if self.check_attribute_type_conformity(self.interfaceLauncherPath, str):
            interfaceLauncherPathIsConform = True

        return interfaceLauncherPathIsConform

    def check_interfaceStartsWithSystem_conformity(self):
        """
            method used for check the interfaceStartsWithSystem attribute conformity

                return:
                    bool
        """
        interfaceStartsWithSystemIsConform = False

        if self.check_attribute_type_conformity(self.interfaceStartsWithSystem, bool):
            interfaceStartsWithSystemIsConform = True

        return interfaceStartsWithSystemIsConform

    def check_interfaceIsSpared_conformity(self):
        """
            method used for check the interfaceIsSpared attribute conformity

                return:
                    bool
        """
        interfaceIsSparedIsConform = False

        if self.check_attribute_type_conformity(self.interfaceIsSpared, bool):
            interfaceIsSparedIsConform = True

        return interfaceIsSparedIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_interfaceName_conformity(),
                    self.check_interfaceSystemName_conformity(),
                    self.check_interfaceDirectory_conformity(),
                    self.check_interfaceLauncherPath_conformity(),
                    self.check_interfaceStartsWithSystem_conformity(),
                    self.check_interfaceIsSpared_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """use methods"""
    def enable(self):
        """
            method used by a system for open its interface, and keep it open: it is opened again if it crashes
            (an interface already opened by the user is found again: there are never two ones)

                return:
                    bool (False if the class is locked, if it is already enabled, or if the program can not be started)
        """
        success = False

        if self.readOnly == False:
            reason = INTERFACE_ALREADY_ENABLED

            if self.is_enabled() == False:
                self.prepare_directory()
                command = self.get_interface_command()
                reason = INTERFACE_NO_LAUNCHER

                if command != []:
                    reason = INTERFACE_NOT_STARTED
                    success = self.open_program(command)

            if success:
                # before the monitor: the events of a program which crashes immediately come after this one
                self.emit_interface_event("opened")
                self.get_interface_monitor().start()
            else:
                self.emit_interface_event("failedOpen", reason)

        return success

    def disable(self, timeout: float = INTERFACE_STOP_TIMEOUT):
        """
            method used by a system for close its interface, the system continues: the program is first asked to close itself
            (timeout: maximum duration in seconds given to the program)

                return:
                    bool (False if the class is locked, if it is not enabled, or if it is still in progress after the timeout)
        """
        success = False

        if self.readOnly == False:
            reason = INTERFACE_NOT_ENABLED

            if self.is_enabled():
                reason = INTERFACE_STILL_RUNNING
                success = self.close_program(timeout)

            if success:
                self.emit_interface_event("closed")
            else:
                self.emit_interface_event("failedClose", reason)

        return success

    def restart(self):
        """
            method used for close then open the interface, for example after a change of its parameters

                return:
                    bool (False if it can not be closed or opened)
        """
        success = self.readOnly == False

        if self.is_enabled():
            success = self.disable()

        return success and self.enable()

    def start_with_system(self):
        """
            method called by a system at its start: the interface is only opened if interfaceStartsWithSystem is True

                return:
                    bool (True if the interface is enabled)
        """
        if self.interfaceStartsWithSystem and self.is_enabled() == False:
            self.enable()

        return self.is_enabled()

    """state methods"""
    def is_enabled(self):
        """
            method used for know if the interface is open, or will be opened again after a crash

                return:
                    bool (False if nobody opened it, if the user closed it, or after too many crashes)
        """
        name = self.get_interface_monitor().get_interface_process_name()

        return name is not None and self.get_interface_monitor().get_process_state(name) in (PROCESS_WAITING, PROCESS_RUNNING, PROCESS_CRASHED)

    def is_open(self):
        """
            method used for know if the user has an interface now: the one of the system, or the spare one

                return:
                    bool
        """
        return self.interfaceState in (INTERFACE_OPEN, INTERFACE_SPARED)

    def get_process(self):
        """
            method used for get the program of the interface

                return:
                    SennaProcess (None if it is not enabled)
        """
        monitor = self.get_interface_monitor()
        process = None

        if monitor.get_interface_process_name() is not None:
            process = monitor.get_process(monitor.get_interface_process_name())

        return process

    def get_interface_state(self):
        """
            method used by interfaceState for read the state of the program

                return:
                    str (see INTERFACE_STATES)
        """
        state = INTERFACE_CLOSED

        if self._interfaceMonitor is not None:
            name = self._interfaceMonitor.get_interface_process_name()

            if name is not None:
                processState = self._interfaceMonitor.get_process_state(name)
                state = {PROCESS_RUNNING: INTERFACE_OPEN, PROCESS_WAITING: INTERFACE_CLOSED, PROCESS_STOPPED: INTERFACE_CLOSED}.get(processState, INTERFACE_CRASHED)

                if name == SPARE_INTERFACE_PROCESS_NAME and state == INTERFACE_OPEN:
                    state = INTERFACE_SPARED

        return state

    """parameters methods"""
    def get_launcher_path(self):
        """
            method used for get the file which opens the interface, a daughter gives the one of senna when interfaceLauncherPath is empty

                return:
                    str ("" if there is no file)
        """
        return self.interfaceLauncherPath

    def get_interface_command(self):
        """
            method used for get the program of the interface: the python of senna executes the launcher, which receives the folder of the interface

                return:
                    list of str ([] if there is no launcher)
        """
        command = []

        if self.get_launcher_path() != "":
            command = [ProcessTool.get_python_path(), self.get_launcher_path(), self.interfaceDirectory]

        return command

    def get_spare_command(self):
        """
            method written again by a daughter which has an interface of senna: the program opened after too many crashes

                return:
                    list of str ([]: no spare interface)
        """
        return []

    def get_basic_directory(self):
        """
            method used for choose the folder of the interface if interfaceDirectory is empty: in the folder .senna of the user

                return:
                    str
        """
        return Interface.get_user_path(self.interfaceName or self.className)

    def prepare_directory(self):
        """
            method used for create the folder of the interface before its opening, a daughter writes its parameters in it

                return:
                    bool
        """
        if self.interfaceDirectory == "":
            self.interfaceDirectory = self.get_basic_directory()

        return FolderTool.create_folder(self.get_data_path(), createParents=True)

    def get_data_path(self, fileName: str = ""):
        """
            method used for get the path of a file of the data folder of the interface ("" for the folder)

                return:
                    str
        """
        return os.path.join(self.interfaceDirectory, APPLICATION_DATA_FOLDER_NAME, fileName)

    """program methods"""
    def get_interface_monitor(self):
        """
            method used for get the class which watches the program, created the first time

                return:
                    InterfaceMonitor
        """
        if self._interfaceMonitor is None:
            self._interfaceMonitor = InterfaceMonitor(monitorName=self.interfaceName, readOnly=False)
            self._interfaceMonitor.set_interface(self)

        return self._interfaceMonitor

    def open_program(self, command: list):
        """
            method used by enable for start the program, it is watched just after

                return:
                    bool
        """
        success = False
        monitor = self.get_interface_monitor()
        # it can still watch an interface closed by the user
        monitor.stop()
        monitor.forget_processes()
        monitor.logFilePath = self.get_data_path(INTERFACE_LOG_FILE_NAME)
        spareCommand = self.get_spare_command()

        if self.interfaceIsSpared and spareCommand not in ([], command):
            monitor.set_spare_process(SennaProcess(processCommand=spareCommand, readOnly=False))
        else:
            monitor.set_spare_process(None)

        if monitor.add_process(INTERFACE_PROCESS_NAME, self.create_process(command)):
            # False: the user has already opened it by hand
            success = monitor.get_process_state(INTERFACE_PROCESS_NAME) == PROCESS_RUNNING or monitor.start_process(INTERFACE_PROCESS_NAME)

        return success

    def create_process(self, command: list):
        """
            method used for create the program of the interface: if the user already opened it by hand, this one is watched

                return:
                    SennaProcess
        """
        process = SennaProcess(processCommand=command, readOnly=False)
        record = ApplicationTool.read_process_record(self.interfaceDirectory, APPLICATION_RUNNING_FILE_NAME)

        if record != {} and ProcessTool.process_exists(record["pid"], record["identity"]):
            process.processPid = record["pid"]

        return process

    def close_program(self, timeout: float):
        """
            method used by disable for close the program: it is asked, then stopped by force if it does not answer

                return:
                    bool
        """
        monitor = self.get_interface_monitor()
        name = monitor.get_interface_process_name()
        process = monitor.get_process(name)

        # without the monitor: it would start the interface again during its end
        monitor.stop()

        if process.processIsRunning and ApplicationTool.ask_application_to_stop(self.interfaceDirectory, process.processPid, process.processIdentity):
            process.wait(timeout)

        success = monitor.stop_process(name, timeout, forceStop=True)

        if success:
            monitor.forget_processes()
        else:
            monitor.start()

        return success

    """event methods"""
    def on_event(self, event: MainClass):
        """
            method called for each event and each error of the interface: written again by a system for react to them, or give them to its buses

                example:
                    graphicInterface.on_event = busManager.publish

                return:
                    None
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors of the interface: a daughter adds its own ones
            (imported here: these classes import Interface)

                return:
                    dict ({operation: class})
        """
        from classes.events.interfaceEvents.interfaceOperationEvents.interfaceCrashed import InterfaceCrashed
        from classes.events.interfaceEvents.interfaceOperationEvents.interfaceClosed import InterfaceClosed
        from classes.events.interfaceEvents.interfaceOperationEvents.interfaceOpened import InterfaceOpened
        from classes.events.interfaceEvents.interfaceOperationEvents.interfaceRestarted import InterfaceRestarted
        from classes.events.interfaceEvents.interfaceOperationEvents.spareInterfaceOpened import SpareInterfaceOpened
        from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedCloseInterface import FailedCloseInterface
        from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedOpenInterface import FailedOpenInterface
        from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceRestartLimitReached import InterfaceRestartLimitReached

        return {
            "opened": InterfaceOpened,
            "closed": InterfaceClosed,
            "crashed": InterfaceCrashed,
            "restarted": InterfaceRestarted,
            "spared": SpareInterfaceOpened,
            "failedOpen": FailedOpenInterface,
            "failedClose": FailedCloseInterface,
            "abandoned": InterfaceRestartLimitReached
        }

    def receive_process_event(self, event: MainClass, processName: str):
        """
            method called by the InterfaceMonitor for each event of the program: the interface gives its own events
            (processName: program watched now, the interface or the spare one)

                return:
                    None
        """
        if event.className == "ProcessCrashed":
            self.emit_interface_event("crashed", exitCode=event.exitCode)
        elif event.className == "ProcessRestarted":
            self.emit_interface_event("restarted")
        elif event.className == "ProcessRestartLimitReached":
            self.emit_interface_event("abandoned", restartCount=event.restartCount, restartPeriod=event.restartPeriod)
        elif event.className in ("ProcessStarted", "ProcessRefreshed") and processName == SPARE_INTERFACE_PROCESS_NAME:
            self.emit_interface_event("spared")

    def emit_interface_event(self, operation: str, subEvent: str = "", **values):
        """
            method used for create an event about the interface and give it to on_event, after its writing in the log
                - operation: key of get_event_classes
                - values: attributes which only exist in this event, for example exitCode

                return:
                    bool (False if on_event failed)
        """
        success = False
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)
        event.set_target_from_instance(self)
        text = f"{self.interfaceName} {event.event}"

        if subEvent != "":
            text = f"{text}: {subEvent}"

        self.get_interface_monitor().write_log(text)

        try:
            self.on_event(event)
            success = True
        except Exception as error:
            # an error in the on_event of a system never stops its interface: only its name is written
            self.get_interface_monitor().write_log(f"on_event failed: {type(error).__name__}", "ERROR")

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
                for key in ["interfaceName", "interfaceSystemName", "interfaceDirectory", "interfaceLauncherPath", "interfaceStartsWithSystem", "interfaceIsSpared"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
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
                    'interfaceName': self.interfaceName,
                    'interfaceSystemName': self.interfaceSystemName,
                    'interfaceDirectory': self.interfaceDirectory,
                    'interfaceLauncherPath': self.interfaceLauncherPath,
                    'interfaceStartsWithSystem': self.interfaceStartsWithSystem,
                    'interfaceIsSpared': self.interfaceIsSpared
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
                    self.interfaceName = data['interfaceName']
                    self.interfaceSystemName = data['interfaceSystemName']
                    self.interfaceDirectory = data['interfaceDirectory']
                    self.interfaceLauncherPath = data['interfaceLauncherPath']
                    self.interfaceStartsWithSystem = data['interfaceStartsWithSystem']
                    self.interfaceIsSpared = data['interfaceIsSpared']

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
                interfaceState: {self.interfaceState}\n\
                interfaceName: {self.interfaceName}\n\
                interfaceSystemName: {self.interfaceSystemName}\n\
                interfaceDirectory: {self.interfaceDirectory}\n\
                interfaceLauncherPath: {self.interfaceLauncherPath}\n\
                interfaceStartsWithSystem: {self.interfaceStartsWithSystem}\n\
                interfaceIsSpared: {self.interfaceIsSpared}\n")
        else:
            return NOT_CONFORM_TEXT

"""extra import"""
import time
from concurrent.futures import ThreadPoolExecutor

"""core imports"""
from globalValues import NETWORK_CONNECTION_TIMEOUT
from globalValues import NETWORK_CONNECTED
from globalValues import NETWORK_REFUSED
from globalValues import UNKNOWN_RESPONSE_TIME
from globalValues import NETWORK_MONITOR_INTERVAL
from globalValues import HOST_FAILURE_LIMIT
from globalValues import HOST_SLOW_LIMIT
from globalValues import HOST_SLOW_NORMAL_LIMIT
from globalValues import MAX_HOST_CHECKS
from globalValues import HOST_UNKNOWN
from globalValues import HOST_REACHABLE
from globalValues import HOST_SLOW
from globalValues import HOST_UNREACHABLE
from globalValues import SENNA_HOST_LOST_DELAY
from globalValues import EXTERNAL_HOST_LOST_DELAY
from globalValues import EXTERNAL_HOST_SEARCH_INTERVAL
from globalValues import NETWORK_SERVER_LISTEN_INTERVAL
from classes.monitors.monitor import *
from classes.networks.hosts.externalHost import ExternalHost
from classes.networks.hosts.host import Host
from classes.networks.hosts.sennaHost import SennaHost
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.events.hostEvents.hostStateEvents.hostDiscovered import HostDiscovered
from classes.events.hostEvents.hostStateEvents.hostLost import HostLost
from classes.events.hostEvents.hostStateEvents.hostReachable import HostReachable
from classes.events.hostEvents.hostStateEvents.hostResponseNormalized import HostResponseNormalized
from classes.events.hostEvents.hostStateEvents.hostSlow import HostSlow
from classes.events.hostEvents.hostStateEvents.hostUnreachable import HostUnreachable
from classes.events.hostEvents.hostStorageEvents.hostRegistered import HostRegistered
from classes.events.hostEvents.hostStorageEvents.hostUnregistered import HostUnregistered
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCreateHost import FailedCreateHost

"""basic values"""
BASIC_DESCRIPTION = "instance of network monitor"
BASIC_CLASS_DESCRIPTION = "class which watches computers of the network and warns when one of them does not answer, all is written in a log"

class NetworkMonitor(Monitor):
    """
        class which watches computers of the network and warns when one of them does not answer, all is written in a log
        (it only warns. The computers do not need senna: an internet box, a NAS, a printer or a web site can be watched)
            heritage:
                MainClass
                Monitor

            example:
                monitor = NetworkMonitor(monitorName="network", logFilePath="logs/network.log", readOnly=False)
                monitor.add_host("box", "192.168.1.1", 80)
                monitor.add_host("nas", "nas.local", 445)
                monitor.start()

            example, the list of the computers of the network, always up to date:
                monitor.start_discovery(secretKey)

                for host in monitor.get_discovered_hosts():
                    print(host.className, host.hostName, host.hostAddress)

                (the event HostDiscovered tells that a computer appears, HostLost that it is gone)
                (a discovered computer is not watched like the ones of add_host: only its presence is known)

            example of mod, a message when a computer is lost:
                class MessageMonitor(NetworkMonitor):
                    def on_event(self, event):
                        if isinstance(event, HostUnreachable):
                            print(f"{event.targetHostName} does not answer")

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

                monitorName: str
                monitorInterval: int or float (in seconds)
                logFilePath: str

                hostFailureLimit: int
                hostTimeout: int or float (in seconds)
                hostSlowLimit: int or float (in seconds)
                hostSlowNormalLimit: int or float (in seconds)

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

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                network monitor informations:
                    hostFailureLimit: number of bad checks which must follow each other before an alert, 1 for warn immediately (int)
                    hostTimeout: maximum duration of the wait for the answer of a computer, in seconds (float)
                    hostSlowLimit: response time from which a computer is slow, in seconds (float (more than hostTimeout: no alert))
                    hostSlowNormalLimit: response time under which a slow computer is normal again, in seconds (float)

                monitor work informations (never saved: a monitor loaded from a dict is not started and watches nothing):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorHostCount: number of watched computers (int) (readonly)
                    monitorReachableHostCount: number of watched computers which answer, the slow ones are counted too (int) (readonly)
                    monitorDiscoveryIsRunning: allow to know if the search of the computers of the network is started (bool) (readonly)

                extra:
                    states of a watched computer:
                HOST_UNKNOWN: just added, it has not answered yet
                HOST_REACHABLE: it answers
                HOST_SLOW: it answers too slowly
                HOST_UNREACHABLE: it does not answer anymore

            alerts:
                one event at the beginning, one event at the end, nothing between them:
                    HostUnreachable: after hostFailureLimit checks without answer, then HostReachable at the first answer
                    HostSlow: after hostFailureLimit slow answers, then HostResponseNormalized at the first answer under hostSlowNormalLimit
                    (if a slow computer does not answer anymore, HostUnreachable replaces its alert)
                    (if the normal limit is higher than the limit, the limit is used for both)

            (a computer which refuses the connection is on, only its program does not listen: it answers. See hostConnectionState of Host)
            (the address of a computer is never in an event or in the log: only the name chosen in add_host)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_failure_limit_conformity: method used for check if a value can be a number of bad checks, 1 or more (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkMonitor)

                check methods:
                    check_hostFailureLimit_conformity: method used for check the conformity of the hostFailureLimit attribute (return: bool)
                    check_hostTimeout_conformity: method used for check the conformity of the hostTimeout attribute (return: bool)
                    check_hostSlowLimit_conformity: method used for check the conformity of the hostSlowLimit attribute (return: bool)
                    check_hostSlowNormalLimit_conformity: method used for check the conformity of the hostSlowNormalLimit attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                get methods:
                    get_host_names: method used for get the names of the watched computers (return: list of str)
                    get_hosts: method used for get the watched computers (return: list of Host)
                    get_host: method used for get a watched computer (return: Host (None if the name is unknown))
                    get_host_state: method used for get the state of a watched computer (return: str ("" if the name is unknown))

                host manipulation methods:
                    add_host: method used for give a computer to watch (return: bool)
                    remove_host: method used for stop watching a computer (return: bool)
                    create_host: method used for create the Host of a computer, written again by a mod which has its own Host (return: Host)

                discovery methods:
                    start_discovery: method used for start the search of the computers of the network in the background (return: bool (False if it is not started))
                    stop_discovery: method used for stop the search (return: bool (False if it is locked or not started))
                    stop: method used for stop the monitor and its discovery (return: bool)
                    get_discovered_hosts: method used for get the computers present on the network (return: list of Host (SennaHost and ExternalHost))
                    listen_senna_hosts: method executed in the background, it receives the announcements of the programs which use senna (return: None)
                    search_external_hosts: method executed in the background, it searches the other computers again and again (return: None)
                    handle_senna_host: method used when a program announces itself (return: None)
                    handle_external_hosts: method used after a search of the other computers (return: None)
                    register_discovered_host: method used for add a new computer to the list, or note that it is still there (return: None)
                    forget_lost_hosts: method used for remove the computers without sign since a long time (return: None)
                    get_discovered_host_name: method used for get the name of a computer written in its events (return: str)
                    get_senna_addresses: method used for get the addresses of the programs which use senna (return: list of str)

                host check methods:
                    run_checks: method executed in the background, it does the checks until the stop (return: None)
                    execute_check: work of the monitor, called at each check (return: bool (True if there is no alert))
                    check_hosts: method used for check all the watched computers (return: bool (True if there is no alert))
                    check_host: method used for check one watched computer (return: bool (True if there is no alert))
                    ask_hosts: method used for ask an answer to several computers at the same time (return: dict ({name: answer}))
                    ask_host: method used for ask an answer to a computer, written again by a mod for check it in another way (return: dict ({"state": str, "responseTime": float}))
                    handle_host_response: method used when a computer has answered (return: None)
                    handle_host_silence: method used when a computer has not answered (return: None)
                    check_host_speed: method used for know if a computer which answers is slow (return: None)
                    change_host_state: method used for change the state of a watched computer (return: str (previous state))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)
                    emit_host_event: method used for create an event about a watched computer and emit it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, hostFailureLimit: int = HOST_FAILURE_LIMIT, hostTimeout: float = NETWORK_CONNECTION_TIMEOUT, hostSlowLimit: float = HOST_SLOW_LIMIT, hostSlowNormalLimit: float = HOST_SLOW_NORMAL_LIMIT, monitorName: str = "", monitorInterval: float = NETWORK_MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "NetworkMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
                             monitorName=monitorName,
                             monitorInterval=monitorInterval,
                             logFilePath=logFilePath,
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

            if self.check_failure_limit_conformity(hostFailureLimit) == False:
                raise TypeError("hostFailureLimit must be int, 1 or more")

            if NetworkTool.check_timeout_conformity(hostTimeout) == False:
                raise TypeError("hostTimeout must be a number of seconds, more than 0 and one day at most")

            if self.check_duration_conformity(hostSlowLimit) == False:
                raise TypeError("hostSlowLimit must be a number of seconds, more than 0")

            if self.check_duration_conformity(hostSlowNormalLimit) == False:
                raise TypeError("hostSlowNormalLimit must be a number of seconds, more than 0")

            self._hostFailureLimit = hostFailureLimit
            self._hostTimeout = float(hostTimeout)
            self._hostSlowLimit = float(hostSlowLimit)
            self._hostSlowNormalLimit = float(hostSlowNormalLimit)

            # {name chosen for the computer: {"host": Host, "state": str, "failureCount": int, "slowCount": int}}
            self._watchedHosts = {}

            # computers found by the discovery: {key: {"host": Host, "addresses": {address: time of its last sign}, "lastTime": time of the last sign}}
            # key: ("sennaHost", name of the program) or ("externalHost", mac address)
            self._discoveredHosts = {}

            # request read by the threads of the discovery: they end when it is set (None: never started)
            self._discoveryStopRequest = None

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_failure_limit_conformity(failureLimit):
        """
            method used for check if a value can be a number of bad checks: 1 or more
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        failureLimitIsConform = False

        if MainClass.check_attribute_type_conformity(failureLimit, int) and MainClass.check_attribute_type_conformity(failureLimit, bool) == False:
            if failureLimit >= 1:
                failureLimitIsConform = True

        return failureLimitIsConform

    ###Properties###
    @property
    def hostFailureLimit(self):
        return self._hostFailureLimit

    @hostFailureLimit.setter
    def hostFailureLimit(self, value):
        if self.readOnly == False:
            if self.check_failure_limit_conformity(value):
                self._hostFailureLimit = value
                self.update_update_informations()
            else:
                raise TypeError("hostFailureLimit must be int, 1 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostTimeout(self):
        return self._hostTimeout

    @hostTimeout.setter
    def hostTimeout(self, value):
        if self.readOnly == False:
            if NetworkTool.check_timeout_conformity(value):
                self._hostTimeout = float(value)
                self.update_update_informations()
            else:
                raise TypeError("hostTimeout must be a number of seconds, more than 0 and one day at most")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostSlowLimit(self):
        return self._hostSlowLimit

    @hostSlowLimit.setter
    def hostSlowLimit(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._hostSlowLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("hostSlowLimit must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostSlowNormalLimit(self):
        return self._hostSlowNormalLimit

    @hostSlowNormalLimit.setter
    def hostSlowNormalLimit(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._hostSlowNormalLimit = float(value)
                self.update_update_informations()
            else:
                raise TypeError("hostSlowNormalLimit must be a number of seconds, more than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def monitorHostCount(self):
        return len(self._watchedHosts)

    @monitorHostCount.setter
    def monitorHostCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorReachableHostCount(self):
        # copy: the monitor can receive another computer during the count
        return len([watched for watched in self._watchedHosts.copy().values() if watched["state"] in (HOST_REACHABLE, HOST_SLOW)])

    @monitorReachableHostCount.setter
    def monitorReachableHostCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorDiscoveryIsRunning(self):
        return self._discoveryStopRequest is not None and self._discoveryStopRequest.is_set() == False

    @monitorDiscoveryIsRunning.setter
    def monitorDiscoveryIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_hostFailureLimit_conformity(self):
        """
            method used for check the hostFailureLimit attribute conformity

                return:
                    bool
        """
        hostFailureLimitIsConform = False

        if self.check_failure_limit_conformity(self.hostFailureLimit):
            hostFailureLimitIsConform = True

        return hostFailureLimitIsConform

    def check_hostTimeout_conformity(self):
        """
            method used for check the hostTimeout attribute conformity

                return:
                    bool
        """
        hostTimeoutIsConform = False

        if self.check_attribute_type_conformity(self.hostTimeout, float) and NetworkTool.check_timeout_conformity(self.hostTimeout):
            hostTimeoutIsConform = True

        return hostTimeoutIsConform

    def check_hostSlowLimit_conformity(self):
        """
            method used for check the hostSlowLimit attribute conformity

                return:
                    bool
        """
        hostSlowLimitIsConform = False

        if self.check_attribute_type_conformity(self.hostSlowLimit, float) and self.check_duration_conformity(self.hostSlowLimit):
            hostSlowLimitIsConform = True

        return hostSlowLimitIsConform

    def check_hostSlowNormalLimit_conformity(self):
        """
            method used for check the hostSlowNormalLimit attribute conformity

                return:
                    bool
        """
        hostSlowNormalLimitIsConform = False

        if self.check_attribute_type_conformity(self.hostSlowNormalLimit, float) and self.check_duration_conformity(self.hostSlowNormalLimit):
            hostSlowNormalLimitIsConform = True

        return hostSlowNormalLimitIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Monitor.check_attributes_conformity(self):
            if (self.check_hostFailureLimit_conformity()
                    and self.check_hostTimeout_conformity()
                    and self.check_hostSlowLimit_conformity()
                    and self.check_hostSlowNormalLimit_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """get methods"""
    def get_host_names(self):
        """
            method used for get the names of the watched computers

                return:
                    list of str
        """
        # copy: the monitor can receive another computer at the same time
        return list(self._watchedHosts.copy().keys())

    def get_hosts(self):
        """
            method used for get the watched computers: these instances are the ones used by the monitor, each check updates them

                return:
                    list of Host
        """
        # copy: the monitor can receive another computer at the same time
        return [watched["host"] for watched in self._watchedHosts.copy().values()]

    def get_host(self, name: str):
        """
            method used for get a watched computer: it is the instance used by the monitor, each check updates it

                return:
                    Host (None if the name is unknown)
        """
        host = None

        # copy: the monitor can remove the computer at the same time
        watchedHosts = self._watchedHosts.copy()

        if name in list(watchedHosts.keys()):
            host = watchedHosts[name]["host"]

        return host

    def get_host_state(self, name: str):
        """
            method used for get the state of a watched computer at the last check

                return:
                    str ("" if the name is unknown)
        """
        state = ""

        # copy: the monitor can remove the computer at the same time
        watchedHosts = self._watchedHosts.copy()

        if name in list(watchedHosts.keys()):
            state = watchedHosts[name]["state"]

        return state

    """host manipulation methods"""
    def add_host(self, name: str, address: str, port: int):
        """
            method used for give a computer to watch, from the next check
                - name: name chosen for the computer, it is written in the events and in the log ("nas", "raspberry kitchen"...)
                - address: name or ip address of the computer, it is never written in the events and in the log
                - port: port of a program which always listens on this computer (80: web page, 443: secure web page, 22: ssh, 445: shared folders, 53: dns)

            (the computers are never saved: give them again at each start of your program)

                return:
                    bool (False if a value is not conform, if the name is already used or if the monitor is locked)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and Host.check_name_conformity(name) and name not in self.get_host_names():
                if NetworkTool.check_host_conformity(address) and NetworkTool.check_port_conformity(port):
                    try:
                        host = self.create_host(name, address, port)

                        if self.check_attribute_type_conformity(host, Host) == False:
                            raise TypeError("create_host must return a Host")

                        self._watchedHosts[name] = {"host": host, "state": HOST_UNKNOWN, "failureCount": 0, "slowCount": 0}
                        success = True
                    except Exception as error:
                        # error in the create_host of a mod: its text can contain a secret, only its name is given
                        self.emit_event(FailedCreateHost(subEvent=f"{name}: {type(error).__name__}", sourceName=self.sourceName, readOnly=False))

                    if success:
                        self.emit_host_event(HostRegistered, name, host, storageName=self.monitorName)

        return success

    def remove_host(self, name: str):
        """
            method used for stop watching a computer

                return:
                    bool (False if the name is unknown or if the monitor is locked)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and name in self.get_host_names():
                watched = self._watchedHosts.pop(name)
                self.emit_host_event(HostUnregistered, name, watched["host"], storageName=self.monitorName)
                success = True

        return success

    def create_host(self, name: str, address: str, port: int):
        """
            method used for create the Host of a computer, called by add_host: written again by a mod which has its own Host

                example:
                    class RoomMonitor(NetworkMonitor):
                        def create_host(self, name, address, port):
                            return RoomHost(hostName=name, hostAddress=address, hostPort=port, readOnly=False)

                return:
                    Host (not locked: the monitor updates it at each check)
        """
        return Host(hostName=name, hostAddress=address, hostPort=port, sourceName=self.sourceName, readOnly=False)

    """discovery methods"""
    def start_discovery(self, secretKey: str = "", findExternalHosts: bool = True):
        """
            method used for start the search of the computers of the network in the background, the monitor does not need to be started
                - secretKey: key shared by the programs, "" for not recognize them. It is never saved with the monitor
                - findExternalHosts: True for also search the computers which do not use senna
                - each new computer gives the event HostDiscovered: at the start, there is one for each computer present
                - the list of the previous discovery is forgotten

                return:
                    bool (False if a value is not conform, if there is nothing to search, if the monitor is locked or if the discovery is already started)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and self.monitorDiscoveryIsRunning == False and self.check_attribute_type_conformity(findExternalHosts, bool):
                keyIsConform = EncryptionTool.check_secret_key_conformity(secretKey)

                if keyIsConform or (secretKey == "" and findExternalHosts):
                    # a new request for each start: the old one asked the end
                    stopRequest = threading.Event()

                    try:
                        # daemon: the program can end without waiting for the discovery
                        if keyIsConform:
                            threading.Thread(target=self.listen_senna_hosts, args=(secretKey, stopRequest), daemon=True).start()

                        if findExternalHosts:
                            threading.Thread(target=self.search_external_hosts, args=(stopRequest,), daemon=True).start()

                        self._discoveredHosts = {}
                        self._discoveryStopRequest = stopRequest
                        success = True
                    except Exception as error:
                        stopRequest.set()
                        self.emit_monitor_event("failedStart", f"discovery: {type(error).__name__}")

        return success

    def stop_discovery(self):
        """
            method used for stop the search of the computers of the network, the list stays as it is
            (the search in progress is not waited: it ends by itself and its result is ignored)

                return:
                    bool (False if the monitor is locked or if the discovery is not started)
        """
        success = False

        with self._monitorLock:
            if self.readOnly == False and self.monitorDiscoveryIsRunning:
                self._discoveryStopRequest.set()
                success = True

        return success

    def stop(self, timeout: float = MONITOR_STOP_TIMEOUT):
        """
            method used for stop the monitor and its discovery: the check in progress is finished before
            (timeout: maximum duration in seconds given to the check in progress)

                return:
                    bool (True if the monitor is stopped, False if it is locked, not started, or if the check in progress is too long)
        """
        # without the lock: a check in progress would keep it
        if self.readOnly == False and self.monitorDiscoveryIsRunning:
            self._discoveryStopRequest.set()

        return Monitor.stop(self, timeout)

    def get_discovered_hosts(self):
        """
            method used for get the computers present on the network: the programs which use senna, then the other computers
            (these instances are the ones used by the monitor, it updates them at each sign of the computer)

                return:
                    list of Host (SennaHost and ExternalHost)
        """
        # copy: the monitor can discover another computer at the same time
        hosts = [discovered["host"] for discovered in self._discoveredHosts.copy().values()]
        sennaHosts = [host for host in hosts if self.check_attribute_type_conformity(host, SennaHost)]
        externalHosts = [host for host in hosts if self.check_attribute_type_conformity(host, ExternalHost)]

        return sennaHosts + externalHosts

    def listen_senna_hosts(self, secretKey: str, stopRequest: threading.Event):
        """
            method executed in the background by start_discovery: it receives the announcements of the programs which use senna, until the stop
            (an error never stops it: it is given to on_event and the listening continues)

                return:
                    None
        """
        listener = None

        while stopRequest.is_set() == False:
            try:
                if listener is None:
                    listener = NetworkDiscoveryTool.start_listening_announcements()

                if listener is None:
                    # another program uses the port: it is tried again later
                    self.emit_monitor_event("failedCheck", "discovery port not opened")
                    stopRequest.wait(EXTERNAL_HOST_SEARCH_INTERVAL)
                else:
                    host = NetworkDiscoveryTool.receive_announcement(listener, secretKey, NETWORK_SERVER_LISTEN_INTERVAL)

                    with self._monitorLock:
                        if stopRequest.is_set() == False:
                            if host is not None:
                                self.handle_senna_host(host)

                            self.forget_lost_hosts("sennaHost", SENNA_HOST_LOST_DELAY)

            except Exception as error:
                self.emit_monitor_event("failedCheck", f"discovery: {type(error).__name__}")
                stopRequest.wait(NETWORK_SERVER_LISTEN_INTERVAL)

        NetworkDiscoveryTool.close_connection(listener)

    def search_external_hosts(self, stopRequest: threading.Event):
        """
            method executed in the background by start_discovery: it searches the computers which do not use senna, again and again until the stop
            (an error never stops it: it is given to on_event and the next search is done)

                return:
                    None
        """
        while stopRequest.is_set() == False:
            try:
                hosts = NetworkDiscoveryTool.find_external_hosts()

                with self._monitorLock:
                    if stopRequest.is_set() == False:
                        self.handle_external_hosts(hosts)
                        self.forget_lost_hosts("externalHost", EXTERNAL_HOST_LOST_DELAY)

            except Exception as error:
                self.emit_monitor_event("failedCheck", f"discovery: {type(error).__name__}")

            stopRequest.wait(EXTERNAL_HOST_SEARCH_INTERVAL)

    def handle_senna_host(self, host: SennaHost):
        """
            method used when a program which uses senna announces itself

                return:
                    None
        """
        # its computer could be found before its first announcement: it is not an external computer anymore
        for key in list(self._discoveredHosts.keys()):
            if key[0] == "externalHost" and self._discoveredHosts[key]["host"].hostAddress == host.hostAddress:
                del self._discoveredHosts[key]

        self.register_discovered_host(("sennaHost", host.hostName), host)

    def handle_external_hosts(self, hosts: list):
        """
            method used after a search of the computers which do not use senna
            (the computers of the programs which use senna are ignored: they are already in the list)

                return:
                    None
        """
        sennaAddresses = self.get_senna_addresses()

        for host in hosts:
            if host.hostAddress not in sennaAddresses:
                self.register_discovered_host(("externalHost", host.externalHostMacAddress), host)

    def register_discovered_host(self, key: tuple, host: Host):
        """
            method used for add a new computer to the list, or note that it is still there
            (a computer with a cable and the wifi has two addresses: the first one is kept while it gives signs)

                return:
                    None
        """
        now = time.monotonic()
        discovered = self._discoveredHosts.get(key)

        if discovered is None:
            self._discoveredHosts[key] = {"host": host, "addresses": {host.hostAddress: now}, "lastTime": now}
            self.emit_host_event(HostDiscovered, self.get_discovered_host_name(host), host, oldState=HOST_UNKNOWN, newState=HOST_REACHABLE)
        else:
            knownHost = discovered["host"]
            discovered["lastTime"] = now
            discovered["addresses"][host.hostAddress] = now

            # a host locked by the program does not change
            if knownHost.readOnly == False:
                lastAddressTime = discovered["addresses"].get(knownHost.hostAddress, 0)

                # an external computer has only one mac address: its new address replaces the old one immediately
                if key[0] == "externalHost" or now - lastAddressTime > SENNA_HOST_LOST_DELAY:
                    knownHost.hostAddress = host.hostAddress

                if host.hostName != "":
                    knownHost.hostName = host.hostName

                # a program which starts again can use another port
                knownHost.hostPort = host.hostPort
                knownHost.hostLastResponseDatetime = host.hostLastResponseDatetime

    def forget_lost_hosts(self, family: str, delay: float):
        """
            method used for remove from the list the computers which give no sign anymore
                - family: "sennaHost" or "externalHost"
                - delay: duration without sign, in seconds

                return:
                    None
        """
        now = time.monotonic()

        for key in list(self._discoveredHosts.keys()):
            discovered = self._discoveredHosts.get(key)

            # None: on_event has just started a new discovery
            if discovered is not None and key[0] == family and now - discovered["lastTime"] > delay:
                host = discovered["host"]
                del self._discoveredHosts[key]

                if host.readOnly == False:
                    host.hostState = HOST_UNREACHABLE

                self.emit_host_event(HostLost, self.get_discovered_host_name(host), host, oldState=HOST_REACHABLE, newState=HOST_UNREACHABLE)

    def get_discovered_host_name(self, host: Host):
        """
            method used for get the name of a discovered computer written in its events and in the log
            (the network does not know the names of all the computers, and the address is never written)

                return:
                    str
        """
        name = host.hostName

        if name == "":
            name = "unknown computer"

        return name

    def get_senna_addresses(self):
        """
            method used for get the addresses of the computers which execute the programs which use senna, with all their network cards

                return:
                    list of str
        """
        addresses = []
        now = time.monotonic()

        for key in self._discoveredHosts.keys():
            if key[0] == "sennaHost":
                for address in self._discoveredHosts[key]["addresses"].keys():
                    # an old address can be given to another computer by the internet box
                    if now - self._discoveredHosts[key]["addresses"][address] <= EXTERNAL_HOST_LOST_DELAY:
                        addresses.append(address)

        return addresses

    """host check methods"""
    def run_checks(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it does the checks until the stop

                return:
                    None
        """
        # the monitor was stopped before: the old bad checks do not follow the new ones
        with self._monitorLock:
            for watched in self._watchedHosts.values():
                watched["failureCount"] = 0
                watched["slowCount"] = 0

        Monitor.run_checks(self, stopRequest)

    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if there is no alert)
        """
        return self.check_hosts()

    def check_hosts(self):
        """
            method used for check all the watched computers
            (they are asked at the same time: a computer which is off does not delay the others)
            (an error on a computer does not prevent the check of the others)

                return:
                    bool (True if there is no alert)
        """
        success = True

        with self._monitorLock:
            answers = self.ask_hosts(self.get_host_names())

            for name in answers.keys():
                try:
                    # on_event can remove a computer during the check
                    if name in self.get_host_names() and self.check_host(name, answers[name]) == False:
                        success = False
                except Exception as error:
                    # the text of the error can contain a secret: only its name is given
                    self.emit_monitor_event("failedCheck", f"{name}: {type(error).__name__}")
                    success = False

        return success

    def check_host(self, name: str, answer: dict = None):
        """
            method used for check one watched computer
            (answer: given by ask_host, None for ask it now. It can also be the error met by ask_host)

                return:
                    bool (True if there is no alert, False if the computer is unreachable, slow, or not watched)
        """
        success = False

        with self._monitorLock:
            if name in self.get_host_names():
                if answer is None:
                    answer = self.ask_host(self.get_host(name))

                if self.check_attribute_type_conformity(answer, Exception):
                    raise answer

                # refused: the computer is on, only its program does not listen
                if answer["state"] in (NETWORK_CONNECTED, NETWORK_REFUSED):
                    self.handle_host_response(name, answer["state"], answer["responseTime"])
                else:
                    self.handle_host_silence(name, answer["state"])

                # on_event can remove the computer: there is no alert anymore
                success = self.get_host_state(name) not in (HOST_SLOW, HOST_UNREACHABLE)

        return success

    def ask_hosts(self, names: list):
        """
            method used for ask an answer to several computers at the same time, MAX_HOST_CHECKS at most

                return:
                    dict ({name of the computer: answer given by ask_host, or error met by ask_host})
        """
        answers = {}

        if names != []:
            # executor: it gives each computer to a thread, and waits for the end of all of them
            with ThreadPoolExecutor(max_workers=min(len(names), MAX_HOST_CHECKS)) as executor:
                works = {}

                for name in names:
                    works[name] = executor.submit(self.ask_host, self.get_host(name))

                for name in works.keys():
                    # exception: error met by ask_host, None if all is good
                    answers[name] = works[name].exception()

                    if answers[name] is None:
                        answers[name] = works[name].result()

        return answers

    def ask_host(self, host: Host):
        """
            method used for ask an answer to a computer: senna connects to its port, then closes the connection immediately
            (written again by a mod for check the computers in another way. It is executed in several threads at the same time)

                return:
                    dict ({"state": str (see get_host_state of NetworkTool), "responseTime": float (in seconds, UNKNOWN_RESPONSE_TIME: unknown)})
        """
        return NetworkTool.get_host_response(host.hostAddress, host.hostPort, self.hostTimeout)

    def handle_host_response(self, name: str, connectionState: str, responseTime: float = UNKNOWN_RESPONSE_TIME):
        """
            method used when a computer has answered: its alert ends if it was unreachable, then its speed is checked

                return:
                    None
        """
        watched = self._watchedHosts[name]
        host = watched["host"]
        watched["failureCount"] = 0
        lastResponseTime = host.hostResponseTime
        host.set_response(connectionState, responseTime)

        if watched["state"] == HOST_UNREACHABLE:
            oldState = self.change_host_state(name, HOST_REACHABLE)
            self.emit_host_event(HostReachable, name, host, oldState=oldState, newState=HOST_REACHABLE)

        elif watched["state"] == HOST_UNKNOWN:
            # first answer: all is normal, there is no event
            self.change_host_state(name, HOST_REACHABLE)

        # on_event can remove the computer
        if name in self.get_host_names():
            self.check_host_speed(name, responseTime, lastResponseTime)

    def handle_host_silence(self, name: str, connectionState: str):
        """
            method used when a computer has not answered: the alert starts after hostFailureLimit checks without answer
            (the reason is in the extraData of the event: {"hostConnectionState": "timeout"})

                return:
                    None
        """
        watched = self._watchedHosts[name]
        host = watched["host"]
        watched["failureCount"] += 1
        watched["slowCount"] = 0
        host.set_no_response(connectionState)

        if watched["state"] != HOST_UNREACHABLE and watched["failureCount"] >= self.hostFailureLimit:
            oldState = self.change_host_state(name, HOST_UNREACHABLE)
            self.emit_host_event(HostUnreachable, name, host, oldState=oldState, newState=HOST_UNREACHABLE, extraData={"hostConnectionState": connectionState})

    def check_host_speed(self, name: str, responseTime: float, lastResponseTime: float = UNKNOWN_RESPONSE_TIME):
        """
            method used for know if a computer which answers is slow: the alert starts after hostFailureLimit slow answers
            (an unknown response time is ignored: it starts nothing and ends nothing)

                return:
                    None
        """
        watched = self._watchedHosts[name]
        states = {"oldState": "", "newState": str(round(responseTime, 3))}

        if lastResponseTime >= 0:
            states["oldState"] = str(round(lastResponseTime, 3))

        if responseTime >= 0:
            if watched["state"] == HOST_SLOW:
                if responseTime < min(self.hostSlowLimit, self.hostSlowNormalLimit):
                    watched["slowCount"] = 0
                    self.change_host_state(name, HOST_REACHABLE)
                    self.emit_host_event(HostResponseNormalized, name, watched["host"], **states)

            elif responseTime > self.hostSlowLimit:
                watched["slowCount"] += 1

                if watched["slowCount"] >= self.hostFailureLimit:
                    self.change_host_state(name, HOST_SLOW)
                    self.emit_host_event(HostSlow, name, watched["host"], **states)

            else:
                watched["slowCount"] = 0

    def change_host_state(self, name: str, state: str):
        """
            method used for change the state of a watched computer, before its event: on_event already sees the new state

                return:
                    str (previous state)
        """
        watched = self._watchedHosts[name]
        oldState = watched["state"]
        watched["state"] = state

        # a host locked after add_host does not change: the monitor keeps its own state
        if watched["host"].readOnly == False:
            watched["host"].hostState = state

        return oldState

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class NetworkMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStarted import NetworkMonitorStarted
        from classes.events.monitorEvents.networkMonitorEvents.networkMonitorOperationEvents.networkMonitorStopped import NetworkMonitorStopped
        from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStartNetworkMonitor import FailedStartNetworkMonitor
        from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedStopNetworkMonitor import FailedStopNetworkMonitor
        from classes.events.errors.monitorErrors.networkMonitorErrors.networkMonitorOperationErrors.failedCheckHosts import FailedCheckHosts

        return {
            "started": NetworkMonitorStarted,
            "stopped": NetworkMonitorStopped,
            "failedStart": FailedStartNetworkMonitor,
            "failedStop": FailedStopNetworkMonitor,
            "failedCheck": FailedCheckHosts
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the response time or the reason of the silence
            (the address of the computer is never written)

                return:
                    str (example: "host unreachable: nas (timeout)")
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, (HostSlow, HostResponseNormalized)):
            text = f"{text} ({event.newState} s)"
        elif self.check_attribute_type_conformity(event, HostUnreachable) and "hostConnectionState" in event.extraData.keys():
            text = f"{text} ({event.extraData['hostConnectionState']})"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = Monitor.get_event_log_level(self, event)

        if self.check_attribute_type_conformity(event, (HostUnreachable, HostSlow)):
            level = "WARNING"

        return level

    def emit_host_event(self, eventClass, name: str, host: Host, **attributes):
        """
            method used for create an event about a watched computer and emit it
                - the name chosen for the computer is in the subEvent
                - **attributes: other attributes of the event, example: newState="unreachable"

                return:
                    bool
        """
        event = eventClass(subEvent=name, sourceName=self.sourceName, readOnly=False, **attributes)
        event.set_target_from_host(host)

        return self.emit_event(event)

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used from the next check, without stopping the monitor)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "hostFailureLimit":
                        self.hostFailureLimit = updateData[key]
                        success = True

                    elif key == "hostTimeout":
                        self.hostTimeout = updateData[key]
                        success = True

                    elif key == "hostSlowLimit":
                        self.hostSlowLimit = updateData[key]
                        success = True

                    elif key == "hostSlowNormalLimit":
                        self.hostSlowNormalLimit = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Monitor.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the watched computers are not given: give them again with add_host at each start of your program)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = Monitor.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'hostFailureLimit': self.hostFailureLimit,
                    'hostTimeout': self.hostTimeout,
                    'hostSlowLimit': self.hostSlowLimit,
                    'hostSlowNormalLimit': self.hostSlowNormalLimit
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
                    self.hostFailureLimit = data['hostFailureLimit']
                    self.hostTimeout = data['hostTimeout']
                    self.hostSlowLimit = data['hostSlowLimit']
                    self.hostSlowNormalLimit = data['hostSlowNormalLimit']

                    if Monitor.from_dict(self, data):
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
            return (f"{Monitor.__str__(self)}\
                hostFailureLimit: {self.hostFailureLimit}\n\
                hostTimeout: {self.hostTimeout}\n\
                hostSlowLimit: {self.hostSlowLimit}\n\
                hostSlowNormalLimit: {self.hostSlowNormalLimit}\n\
                monitorHostCount: {self.monitorHostCount}\n\
                monitorReachableHostCount: {self.monitorReachableHostCount}\n")
        else:
            return NOT_CONFORM_TEXT
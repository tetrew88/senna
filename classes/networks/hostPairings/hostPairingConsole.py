"""extra import"""
import os
import socket

"""core imports"""
from globalValues import HOST_PAIRING_CODE_REFUSED
from globalValues import HOST_PAIRING_CONSOLE_TEXTS
from globalValues import HOST_PAIRING_DURATION
from globalValues import HOST_PAIRING_FAILURE_TEXTS
from globalValues import HOST_PAIRING_YES_ANSWERS
from globalValues import MAX_PAIRING_CODE_TRIES
from globalValues import SECONDS_PER_MINUTE
from classes.mainClass import *
from classes.networks.hostPairings.hostPairingReceiver import HostPairingReceiver
from classes.networks.hostPairings.hostPairingSender import HostPairingSender
from classes.tools.networkTools.hostPairingTool import HostPairingTool
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

"""basic values"""
BASIC_DESCRIPTION = "instance of host pairing console"
BASIC_CLASS_DESCRIPTION = "class which adds a new computer to senna in a terminal"

class HostPairingConsole(MainClass):
    """
        class which adds a new computer to senna in a terminal: the secret key is sent to it, nothing is copied by hand

            used by pairingLauncher.py

                python pairingLauncher.py wait    on the new Raspberry Pi: shows a code and waits
                python pairingLauncher.py add     on the central computer: finds the Raspberry Pi and asks its code

            the code is asked by the program, it is never written in the command: the commands stay in the history of the terminal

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HostPairingConsole)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HostPairingConsole)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HostPairingConsole)

                actions methods:
                    run: method used by pairingLauncher.py for execute a command (return: int (exit code of the program, 0: success))
                    wait_secret_key: method used on the new computer for show the code and wait for the secret key (return: bool)
                    add_host: method used on the central computer for send the secret key to a new computer (return: bool)
                    prepare_secret_key: method used by add_host for check the secret key of the central computer, or create the first one (return: bool)
                    choose_host: method used by add_host for choose the new computer (return: dict (None if the user stops))
                    try_codes: method used by add_host for ask the code and send the secret key (return: bool)

                name methods:
                    get_computer_name: method used for get the name of this computer (return: str)

                terminal methods:
                    ask: method used for ask a text to the user (return: str)
                    write: method used for write a text in the terminal (return: None)
                    write_failure: method used for explain a failure to the user (return: None)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "HostPairingConsole", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HostPairingConsole", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
        except Exception as error:
            raise error

    ###methods###
    """actions methods"""
    def run(self, arguments: list, secretKeyFilePath: str = ""):
        """
            method used by pairingLauncher.py for execute a command
            (secretKeyFilePath: "" for the usual place)

                return:
                    int (exit code of the program, 0: success)
        """
        success = False

        try:
            if arguments == ["wait"]:
                success = self.wait_secret_key(HostPairingReceiver(hostPairingName=self.get_computer_name(), secretKeyFilePath=secretKeyFilePath, readOnly=False))
            elif arguments == ["add"]:
                success = self.add_host(HostPairingSender(hostPairingName=self.get_computer_name(), secretKeyFilePath=secretKeyFilePath, readOnly=False))
            else:
                self.write("help")
        except (KeyboardInterrupt, EOFError):
            # Ctrl + C, or a terminal which is closed
            self.write("stopped")

        return int(success == False)

    def wait_secret_key(self, receiver: HostPairingReceiver):
        """
            method used on the new computer for show the code and wait for the secret key

                return:
                    bool
        """
        success = False

        if receiver.start():
            try:
                addresses = [network["address"] for network in NetworkDiscoveryTool.get_local_networks()]
                self.write("waiting", receiver.hostPairingName, ", ".join(addresses))
                self.write("waitingCode", receiver.hostPairingCode, HOST_PAIRING_DURATION // SECONDS_PER_MINUTE)
                receiver.wait()
            finally:
                # Ctrl + C: the code must not work anymore
                receiver.stop()

            success = receiver.pairedHostName != ""

        if success:
            self.write("paired", receiver.pairedHostName)
            self.write("fingerprint", receiver.get_secret_key_fingerprint())
        else:
            self.write_failure(receiver.hostPairingFailure)

        return success

    def add_host(self, sender: HostPairingSender):
        """
            method used on the central computer for send the secret key to a new computer

                return:
                    bool
        """
        success = False

        if self.prepare_secret_key(sender):
            host = self.choose_host(sender)

            if host is None:
                self.write("stopped")
            else:
                success = self.try_codes(sender, host)

        if success:
            self.write("paired", sender.pairedHostName)
            self.write("fingerprint", sender.get_secret_key_fingerprint())

        return success

    def prepare_secret_key(self, sender: HostPairingSender):
        """
            method used by add_host for check the secret key of the central computer, or create the first one if the user accepts

                return:
                    bool (True if there is a secret key to send)
        """
        filePath = sender.get_used_secret_key_file_path()
        keyIsReady = SecretKeyTool.read_secret_key(filePath) != ""

        if keyIsReady == False:
            if os.path.lexists(filePath):
                self.write("unreadableKey")

            elif self.ask("createKey").strip().lower() in HOST_PAIRING_YES_ANSWERS:
                keyIsReady = SecretKeyTool.save_secret_key(SecretKeyTool.create_secret_key(), filePath)

                if keyIsReady == False:
                    self.write("unreadableKey")
            else:
                self.write("stopped")

        return keyIsReady

    def choose_host(self, sender: HostPairingSender):
        """
            method used by add_host for choose the new computer: the only one found, or the one chosen in the list
            (if nothing is found, the user can type the address shown by the new computer)

                return:
                    dict ({"name": str, "address": str, "port": int (None: usual port)}, None if the user stops)
        """
        host = None
        self.write("searching")
        hosts = [{"name": host.hostName, "address": host.hostAddress, "port": host.hostPort} for host in sender.find_waiting_hosts()]

        for position, foundHost in enumerate(hosts, 1):
            self.write("host", position, foundHost["name"], foundHost["address"])

        if len(hosts) == 1:
            host = hosts[0]

        elif hosts == []:
            self.write("noHost")
            address = self.ask("address").strip()

            if address != "":
                host = {"name": address, "address": address, "port": None}
        else:
            choices = {str(position): foundHost for position, foundHost in enumerate(hosts, 1)}
            host = choices.get(self.ask("choice").strip())

        return host

    def try_codes(self, sender: HostPairingSender, host: dict):
        """
            method used by add_host for ask the code and send the secret key: the user has a few tries
            (only a bad code is asked again: another failure would come back)

                return:
                    bool
        """
        success = False
        remainingTries = MAX_PAIRING_CODE_TRIES

        while success == False and remainingTries > 0:
            code = self.ask("code", host["name"])
            remainingTries -= 1

            if code.strip() == "":
                remainingTries = 0
                self.write("stopped")

            elif HostPairingTool.check_pairing_code_conformity(code) == False:
                self.write("badCode")

            else:
                success = sender.pair_host(host["address"], code, host["port"])

                if success == False:
                    self.write_failure(sender.hostPairingFailure)

                    if sender.hostPairingFailure != HOST_PAIRING_CODE_REFUSED:
                        remainingTries = 0

        return success

    """name methods"""
    def get_computer_name(self):
        """
            method used for get the name of this computer, shown on the other one

                return:
                    str ("senna" if the name of the computer can not be used)
        """
        name = socket.gethostname()

        if HostPairingReceiver.check_name_conformity(name) == False:
            name = "senna"

        return name

    """terminal methods"""
    def ask(self, name: str, *values):
        """
            method used for ask a text to the user

                return:
                    str
        """
        return input(HOST_PAIRING_CONSOLE_TEXTS[name].format(*values))

    def write(self, name: str, *values):
        """
            method used for write a text in the terminal

                return:
                    None
        """
        print(HOST_PAIRING_CONSOLE_TEXTS[name].format(*values))

    def write_failure(self, failure: str):
        """
            method used for explain a failure to the user
            (failure: see the HOST_PAIRING values)

                return:
                    None
        """
        self.write("failed", HOST_PAIRING_FAILURE_TEXTS.get(failure, failure))

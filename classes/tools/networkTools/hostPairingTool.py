"""extra import"""
import json
import secrets
import socket
import threading
import time
from datetime import datetime, timezone

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

"""core imports"""
from globalValues import ALL_NETWORK_ADDRESSES
from globalValues import BYTES_ENCODING
from globalValues import HOST_PAIRING_ANNOUNCEMENT_MARK
from globalValues import HOST_PAIRING_HELLO_MARK
from globalValues import HOST_REACHABLE
from globalValues import MAX_NETWORK_ANNOUNCEMENT_SIZE
from globalValues import MAX_WAITING_HOSTS
from globalValues import NETWORK_ANNOUNCEMENT_INTERVAL
from globalValues import NETWORK_DISCOVERY_DURATION
from globalValues import NETWORK_DISCOVERY_PORT
from globalValues import NETWORK_SEARCH_PAUSE
from globalValues import PAIRING_CODE_BLOCK_SIZE
from globalValues import PAIRING_CODE_CHARACTERS
from globalValues import PAIRING_CODE_COST
from globalValues import PAIRING_CODE_GROUP
from globalValues import PAIRING_CODE_LENGTH
from globalValues import PAIRING_CODE_PARALLELISM
from globalValues import PAIRING_KEY_LENGTH
from globalValues import PAIRING_KEY_PURPOSE
from globalValues import PAIRING_PUBLIC_KEY_LENGTH
from globalValues import SENNA_HOST_WAITING
from classes.networks.hosts.sennaHost import SennaHost
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.networkTools.networkTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of host pairing tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functionality of a host pairing tool"

class HostPairingTool(NetworkTool):
    """
        class contained all basic information/functionality of a host pairing tool: it protects the sending of the secret key to a new computer

            the new computer does not have the secret key: the usual messages of senna can not be used
            it shows a code, and the user types it on the central computer: this code never travels on the network

                example:
                    code = HostPairingTool.create_pairing_code() -> "K7QF-M2XA-9TRW"

            protection, each pairing has its own key, mix of two things:
                1. a key created by the two computers from public keys (X25519): somebody who only listens can not find it, even if he knows the code later
                2. the code (Scrypt): somebody who takes the place of one of the computers does not know it, his key is then different

            heritage:
                MainClass
                Tool
                NetworkTool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: hostPairingTool)
                    toolName: name of the tool (str: HostPairingTool)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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

            (the announcements of the new computers are not encrypted: their names are not sure, only the code proves who they are)
            (the codes and the keys are never kept by the tool, and they are never in an event, in an error or in a log)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                        check_pairing_code_conformity: method used for check if a text can be a pairing code (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HostPairingTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HostPairingTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HostPairingTool)

                    code methods:
                        create_pairing_code: method used for create the code shown by a new computer (return: str)
                        clean_pairing_code: method used for remove the spaces and the dashes of a code typed by the user (return: str)

                    key methods:
                        create_private_key: method used for create the private key of a computer, for only one pairing (return: X25519PrivateKey (None if it is not created))
                        get_public_key: method used for get the public key given to the other computer (return: bytes (b"" if the private key is not conform))
                        create_pairing_key: method used for create the key which encrypts a pairing, the same one on the two computers (return: str ("" if a value is not conform))

                    data methods:
                        create_hello: method used for write the first data of a computer, with its public key (return: bytes (b"" if the public key is not conform))
                        read_hello: method used for read the first data of the other computer (return: bytes (its public key, b"" if the data is refused))
                        create_step: method used for write an encrypted data of a pairing (return: bytes (b"" if a value is not conform))
                        read_step: method used for read an encrypted data of a pairing (return: dict (None if it is refused))

                    announcement methods:
                        send_waiting_announcement: method used for announce a new computer to the local network (return: bool (True if it is sent on a network or more))
                        repeat_waiting_announcements: method executed in the background by HostPairingReceiver, it announces the new computer until its stop (return: None)
                        find_waiting_hosts: method used for find the new computers of the local network (return: list of SennaHost)
                        create_waiting_announcement: method used by send_waiting_announcement for write an announcement (return: bytes (b"" if a value is not conform))
                        read_waiting_announcement: method used by find_waiting_hosts for read an announcement (return: SennaHost (None if it is refused))
    """

    def __init__(self, toolId: int = 1, toolType: str = "hostPairingTool", toolName: str = "HostPairingTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "HostPairingTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HostPairingTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            NetworkTool.__init__(self,
                                 toolId=toolId,
                                 toolType=toolType,
                                 toolName=toolName,
                                 toolVersion=toolVersion,
                                 toolConfig=toolConfig,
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
    """check methods"""
    @staticmethod
    def check_pairing_code_conformity(code: str):
        """
            method used for check if a text can be a pairing code: the spaces, the dashes and the lowercase letters are accepted

                return:
                    bool
        """
        cleanCode = HostPairingTool.clean_pairing_code(code)

        return len(cleanCode) == PAIRING_CODE_LENGTH and all(character in PAIRING_CODE_CHARACTERS for character in cleanCode)

    """code methods"""
    @staticmethod
    def create_pairing_code():
        """
            method used for create the code shown by a new computer, it must be used for only one pairing

                example:
                    HostPairingTool.create_pairing_code() -> "K7QF-M2XA-9TRW"

                return:
                    str
        """
        # secrets: random values which can not be guessed, random is not made for that
        code = "".join(secrets.choice(PAIRING_CODE_CHARACTERS) for position in range(PAIRING_CODE_LENGTH))

        # groups of 4 characters: easier to type
        return "-".join(code[position:position + PAIRING_CODE_GROUP] for position in range(0, PAIRING_CODE_LENGTH, PAIRING_CODE_GROUP))

    @staticmethod
    def clean_pairing_code(code: str):
        """
            method used for remove the spaces and the dashes of a code typed by the user, and write it in capital letters

                example:
                    HostPairingTool.clean_pairing_code("k7qf m2xa 9trw") -> "K7QFM2XA9TRW"

                return:
                    str ("" if the value is not a text)
        """
        cleanCode = ""

        if HostPairingTool.check_attribute_type_conformity(code, str):
            cleanCode = "".join(code.split()).replace("-", "").upper()

        return cleanCode

    """key methods"""
    @staticmethod
    def create_private_key():
        """
            method used for create the private key of a computer: a new one for each pairing, it never leaves the memory

                return:
                    X25519PrivateKey (None if it is not created)
        """
        privateKey = None

        try:
            privateKey = X25519PrivateKey.generate()
        except Exception as error:
            privateKey = None

        return privateKey

    @staticmethod
    def get_public_key(privateKey: X25519PrivateKey):
        """
            method used for get the public key given to the other computer: everybody can see it

                return:
                    bytes (b"" if the private key is not conform)
        """
        publicKey = b""

        if HostPairingTool.check_attribute_type_conformity(privateKey, X25519PrivateKey):
            publicKey = privateKey.public_key().public_bytes_raw()

        return publicKey

    @staticmethod
    def create_pairing_key(privateKey: X25519PrivateKey, newHostPublicKey: bytes, centralPublicKey: bytes, code: str):
        """
            method used for create the key which encrypts a pairing: the two computers find the same one, only if they have the same code
                - privateKey: private key of this computer, given by create_private_key
                - newHostPublicKey, centralPublicKey: public keys of the two computers, one of them is the one of this computer
                - the method lasts a fraction of second, on purpose: a program which tries codes is very slow

                return:
                    str (key used by EncryptionTool, "" if a value is not conform)
        """
        pairingKey = ""

        if HostPairingTool.check_pairing_code_conformity(code):
            try:
                ownPublicKey = HostPairingTool.get_public_key(privateKey)
                otherPublicKey = b""

                if ownPublicKey == newHostPublicKey:
                    otherPublicKey = centralPublicKey

                elif ownPublicKey == centralPublicKey:
                    otherPublicKey = newHostPublicKey

                # the library refuses the false public keys, which would give a key known by everybody
                sharedKey = privateKey.exchange(X25519PublicKey.from_public_bytes(otherPublicKey))

                # the public keys are mixed with the code: a work done for a pairing is useless for another one
                publicKeys = newHostPublicKey + centralPublicKey
                codeCreator = Scrypt(salt=publicKeys, length=PAIRING_KEY_LENGTH, n=PAIRING_CODE_COST, r=PAIRING_CODE_BLOCK_SIZE, p=PAIRING_CODE_PARALLELISM)
                codeKey = codeCreator.derive(HostPairingTool.clean_pairing_code(code).encode(BYTES_ENCODING))

                keyCreator = HKDF(algorithm=hashes.SHA256(), length=PAIRING_KEY_LENGTH, salt=None, info=PAIRING_KEY_PURPOSE + publicKeys)
                pairingKey = keyCreator.derive(sharedKey + codeKey).hex()
            except Exception as error:
                pairingKey = ""

        return pairingKey

    """data methods"""
    @staticmethod
    def create_hello(publicKey: bytes):
        """
            method used for write the first data of a computer, with its public key: it is not encrypted

                return:
                    bytes (b"" if the public key is not conform)
        """
        hello = b""

        if HostPairingTool.check_attribute_type_conformity(publicKey, bytes) and len(publicKey) == PAIRING_PUBLIC_KEY_LENGTH:
            hello = json.dumps({"type": HOST_PAIRING_HELLO_MARK, "publicKey": publicKey.hex()}).encode(BYTES_ENCODING)

        return hello

    @staticmethod
    def read_hello(data: bytes):
        """
            method used for read the first data of the other computer

                return:
                    bytes (its public key, b"" if the data is refused)
        """
        publicKey = b""

        try:
            hello = json.loads(data.decode(BYTES_ENCODING))

            if hello["type"] == HOST_PAIRING_HELLO_MARK:
                publicKey = bytes.fromhex(hello["publicKey"])

                if len(publicKey) != PAIRING_PUBLIC_KEY_LENGTH:
                    publicKey = b""
        except Exception as error:
            publicKey = b""

        return publicKey

    @staticmethod
    def create_step(step: str, pairingKey: str, content: dict = None):
        """
            method used for write an encrypted data of a pairing
                - step: see the HOST_PAIRING_STEP values, the other computer awaits a precise step
                - content: informations of the step, they must be accepted by json

                return:
                    bytes (b"" if a value is not conform)
        """
        data = b""

        try:
            data = EncryptionTool.encrypt_data(json.dumps({"step": step, "content": content or {}}).encode(BYTES_ENCODING), pairingKey)
        except Exception as error:
            data = b""

        return data

    @staticmethod
    def read_step(data: bytes, step: str, pairingKey: str):
        """
            method used for read an encrypted data of a pairing
            (refused: other code, other pairing, data modified, or other step than the awaited one)

                return:
                    dict (content of the step, None if the data is refused)
        """
        content = None
        decryptedData = EncryptionTool.decrypt_data(data, pairingKey)

        if decryptedData is not None:
            try:
                values = json.loads(decryptedData.decode(BYTES_ENCODING))

                if values["step"] == step and HostPairingTool.check_attribute_type_conformity(values["content"], dict):
                    content = values["content"]
            except Exception as error:
                content = None

        return content

    """announcement methods"""
    @staticmethod
    def send_waiting_announcement(name: str, port: int, address: str = ALL_NETWORK_ADDRESSES):
        """
            method used for announce a new computer to all the computers of the local network, one time
                - name: name of the new computer
                - port: port on which it waits for the central computer
                - address: address of this computer used by the pairing, "0.0.0.0" for announce it on all its networks
            (the code is never in the announcement)

                return:
                    bool (True if the announcement is sent on a network or more, it does not mean that somebody has received it)
        """
        success = False
        data = HostPairingTool.create_waiting_announcement(name, port)

        if data != b"":
            for network in NetworkDiscoveryTool.get_local_networks():
                if address in (ALL_NETWORK_ADDRESSES, network["address"]):
                    sender = None

                    try:
                        sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                        # broadcast: the last address of a network, all its computers receive what is sent to it
                        sender.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
                        sender.bind((network["address"], 0))
                        sender.sendto(data, (str(network["network"].broadcast_address), NETWORK_DISCOVERY_PORT))
                        success = True
                    except Exception as error:
                        # this network is cut: the new computer is announced on the other ones
                        pass

                    HostPairingTool.close_connection(sender)

        return success

    @staticmethod
    def repeat_waiting_announcements(name: str, port: int, address: str, stopRequest: threading.Event):
        """
            method executed in the background by HostPairingReceiver: it announces the new computer every few seconds until its stop

                return:
                    None
        """
        while stopRequest.is_set() == False:
            HostPairingTool.send_waiting_announcement(name, port, address)
            stopRequest.wait(NETWORK_ANNOUNCEMENT_INTERVAL)

    @staticmethod
    def find_waiting_hosts(duration: float = NETWORK_DISCOVERY_DURATION):
        """
            method used for find the new computers which wait for the secret key: it listens to their announcements during all the duration
            (a computer connected with a cable and with the wifi can be in the list two times, with two addresses: the two are good)

                return:
                    list of SennaHost (in alphabetical order, [] if nothing is found or if the duration is not conform)
        """
        hosts = {}

        if HostPairingTool.check_timeout_conformity(duration):
            listener = NetworkDiscoveryTool.start_listening_announcements()

            if listener is not None:
                limit = time.monotonic() + duration
                remainingTime = duration

                while remainingTime > 0 and len(hosts) < MAX_WAITING_HOSTS:
                    try:
                        listener.settimeout(remainingTime)
                        # one byte more than the maximum: a data which is too big is noticed
                        data, sender = listener.recvfrom(MAX_NETWORK_ANNOUNCEMENT_SIZE + 1)
                        host = HostPairingTool.read_waiting_announcement(data, sender[0])

                        if host is not None:
                            hosts[host.hostAddress] = host
                    except TimeoutError:
                        pass
                    except Exception as error:
                        # without pause, an error which comes back again and again would overload the processor
                        time.sleep(NETWORK_SEARCH_PAUSE)

                    remainingTime = limit - time.monotonic()

                HostPairingTool.close_connection(listener)

        return sorted(hosts.values(), key=lambda host: (host.hostName, host.hostAddress))

    @staticmethod
    def create_waiting_announcement(name: str, port: int):
        """
            method used by send_waiting_announcement for write an announcement: it can not be encrypted, the new computer has no key

                return:
                    bytes (b"" if a value is not conform)
        """
        announcement = b""

        if HostPairingTool.check_port_conformity(port) and SennaHost.check_name_conformity(name):
            data = json.dumps({"type": HOST_PAIRING_ANNOUNCEMENT_MARK, "name": name, "port": port}).encode(BYTES_ENCODING)

            if len(data) <= MAX_NETWORK_ANNOUNCEMENT_SIZE:
                announcement = data

        return announcement

    @staticmethod
    def read_waiting_announcement(data: bytes, address: str):
        """
            method used by find_waiting_hosts for read an announcement
            (address: address from which the data was received. The encrypted announcements of the other programs are ignored)

                return:
                    SennaHost (None if the announcement is refused)
        """
        host = None

        try:
            if len(data) <= MAX_NETWORK_ANNOUNCEMENT_SIZE:
                announcement = json.loads(data.decode(BYTES_ENCODING))

                if (announcement["type"] == HOST_PAIRING_ANNOUNCEMENT_MARK
                        and SennaHost.check_name_conformity(announcement["name"])
                        and HostPairingTool.check_port_conformity(announcement["port"])):
                    host = SennaHost(
                        sennaHostRole=SENNA_HOST_WAITING,
                        hostName=announcement["name"],
                        hostAddress=address,
                        hostPort=announcement["port"],
                        hostState=HOST_REACHABLE,
                        hostLastResponseDatetime=datetime.now(timezone.utc),
                        readOnly=False
                    )
        except Exception as error:
            host = None

        return host

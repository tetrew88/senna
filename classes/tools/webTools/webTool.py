"""extra import"""
import hashlib
import hmac
import ipaddress
import json
import logging
import os
import re
import secrets
import socket
import struct
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

"""web import"""
# websockets speaks to the browsers: a computer which shows nothing in a browser can use senna without it
try:
    from websockets.datastructures import Headers
    from websockets.http11 import Response
    from websockets.sync.server import serve
    WEB_IS_INSTALLED = True
except ImportError:
    WEB_IS_INSTALLED = False

"""core imports"""
from globalValues import ARROWS
from globalValues import BYTES_ENCODING
from globalValues import LAUNCHERS_FOLDER_NAME
from globalValues import MAX_WEB_MESSAGE_SIZE
from globalValues import MAX_WEB_REVISION
from globalValues import MAX_WEB_WINDOW_MESSAGE_SIZE
from globalValues import SENNA_PROCESS_MARK
from globalValues import TOUCH_CANCEL
from globalValues import TOUCH_DRAG
from globalValues import TOUCH_PRESS
from globalValues import TOUCH_RELEASE
from globalValues import WEB_CERTIFICATE_DURATION
from globalValues import WEB_CERTIFICATE_MINIMUM_DURATION
from globalValues import WEB_ENVIRONMENT_VARIABLE
from globalValues import WEB_FILE_PERMISSIONS
from globalValues import WEB_HOME_MARK
from globalValues import WEB_INTERFACE_MARK
from globalValues import WEB_LOCAL_ADDRESS
from globalValues import WEB_MAXIMUM_HEIGHT
from globalValues import WEB_MAXIMUM_PIXEL_RATIO
from globalValues import WEB_MAXIMUM_WHEEL_MOVEMENT
from globalValues import WEB_MAXIMUM_WIDTH
from globalValues import WEB_MINIMUM_SIZE
from globalValues import WEB_PASSWORD_BLOCK_SIZE
from globalValues import WEB_PASSWORD_COST
from globalValues import WEB_PASSWORD_GROUPS
from globalValues import WEB_PASSWORD_GROUP_SIZE
from globalValues import WEB_PASSWORD_MAXIMUM_LENGTH
from globalValues import WEB_PASSWORD_MINIMUM_LENGTH
from globalValues import WEB_PASSWORD_SALT_SIZE
from globalValues import WEB_QT_VARIABLES
from globalValues import WEB_WINDOW_LAUNCHER_FILE_NAME
from classes.tools.fileTools.fileTool import FileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.processTools.processTool import ProcessTool
from classes.tools.tool import *
from classes.tools.touchTools.touchTool import TouchTool

"""basic values"""
BASIC_DESCRIPTION = "instance of web tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a web tool"

class WebTool(Tool):
    """
        class contained all basic information/functionality of a web tool: the only class of senna which speaks to websockets, the library which speaks to the browsers:

            example of use:
                password = WebTool.create_password()
                record = WebTool.create_password_record(password) -> only this record is kept in a file
                WebTool.check_password(password, record) -> True

            websockets is optional: python -m pip install websockets (without it, create_server returns None and senna continues)
            all what comes from a browser is read here: read_message, read_visitor_size and read_window_message only keep the awaited values

            heritage:
                MainClass
                Tool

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
                    toolType: category/type of the tool (str: webTool)
                    toolName: name of the tool (str: WebTool)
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

            attributes shared by all the instances:
                authorizationsPath: path of the file which keeps the authorizations, see set_authorizations_path (str ("": file in the folder of the user))
                authorizationsLock: lock of this file, for the threads of the program (threading.RLock)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WebTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WebTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WebTool)

                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                        check_password_conformity: method used for check if a text can be a password: long enough, and not too long for the computer (return: bool)
                        check_password: method used for check if a password is the one of a record, see create_password_record (return: bool (False too if a value is not conform))
                        is_house_address: method used for know if a visitor is in the house: an address of internet is refused, even if the box of the house lets it enter (return: bool)
                        is_web_installed: method used for know if the library which speaks to the browsers (websockets) is installed on the computer (return: bool)
                        is_certificate_usable: method used for know if a certificate can still be used by the computer (return: bool (False if the file is not a certificate, if it ends soon, or if the address of the computer changed))

                    get methods:
                        get_house_address: method used for get the address of the computer in the house (return: str (WEB_LOCAL_ADDRESS if there is no network))
                        get_window_command: method used for get the command which shows an authorized application to a visitor, in its own program (return: list of str ([] if the application is not conform or not authorized))
                        get_home_command: method used for get the command which shows the home page of senna to a visitor, in its own program (return: list of str ([] if the folder of the home page does not exist))
                        get_window_environment: method used for get the environment of the program which shows a window to a visitor: no screen, and letters as precise as the screen of the visitor (return: dict)
                        restore_environment: method used by the program of a visitor when its window is created: the programs that it starts receive the first environment, see get_window_environment (return: bool (False if there is nothing to restore))

                    password methods:
                        create_password: method used for create a password by chance, easy to write on a phone (example: 3f2a-91bc-04d7-e85c) (return: str)
                        create_password_record: method used for get what must be kept in a file for recognize a password: the password itself is never written (return: dict ({} if the password is not conform))
                        calculate_fingerprint: method used by the tool for calculate the fingerprint of a password (return: bytes)

                    file methods:
                        write_private_file: method used for write a file that only the user can read (return: bool)
                        create_certificate: method used for create the certificate of the https, with its key, in a file that only the user can read (return: bool)

                    message methods:
                        read_message: method used for read a message of a browser: a dict in json (return: dict ({} if the message is not conform))
                        check_color_conformity: method used for check if a value is a color like #1b2a4d: nothing else can be written in the style of the page (return: bool)
                        read_number: method used for read a number given by a browser, always kept between two limits (return: float (minimum if the value is not a number))
                        read_visitor_size: method used for read the size of the screen of a visitor: a false value can not fill the memory of the computer (return: dict (width and height: int, pixelRatio: float))
                        read_window_message: method used for read a message that a browser sends to its window: only the awaited messages and values are kept (return: dict ({} if the message is not conform))
                        send_to_program: method used for send a message to the other program: its size, then its content (return: bool (False if the other program is ended))
                        receive_from_program: method used for read a message of the other program: it waits the message (return: bytes (None if the other program is ended, or if the message is not conform))

                    server methods:
                        create_server: method used for wait the browsers on a port of the computer (return: Server of websockets, its method serve_forever waits the browsers (None if websockets is not installed, or if the computer refuses))
                        create_page_answer: method used for give the page to the browser: another web site can not show it in its own page, nor add a code in it (return: Response of websockets (None if websockets is not installed))
    """

    def __init__(self, toolId: int = 1, toolType: str = "webTool", toolName: str = "WebTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "WebTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WebTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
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
    """init methods"""
    """check methods"""
    @staticmethod
    def check_password_conformity(password: str):
        """
            method used for check if a text can be a password: long enough, and not too long for the computer

                return:
                    bool
        """
        passwordIsConform = False

        if WebTool.check_attribute_type_conformity(password, str):
            passwordIsConform = WEB_PASSWORD_MINIMUM_LENGTH <= len(password) <= WEB_PASSWORD_MAXIMUM_LENGTH

        return passwordIsConform

    @staticmethod
    def check_password(password: str, record: dict):
        """
            method used for check if a password is the one of a record, see create_password_record
            (slow on purpose: a program can not try a lot of passwords)

                return:
                    bool (False too if a value is not conform)
        """
        passwordIsGood = False

        if WebTool.check_password_conformity(password) and WebTool.check_attribute_type_conformity(record, dict):
            salt, fingerprint = record.get("salt"), record.get("fingerprint")

            if all(WebTool.check_attribute_type_conformity(value, str) for value in (salt, fingerprint)) and salt != "":
                try:
                    passwordIsGood = hmac.compare_digest(WebTool.calculate_fingerprint(password, bytes.fromhex(salt)), bytes.fromhex(fingerprint))
                except ValueError:
                    # the file was modified by hand
                    passwordIsGood = False

        return passwordIsGood

    @staticmethod
    def is_house_address(address: str):
        """
            method used for know if a visitor is in the house: an address of internet is refused, even if the box of the house lets it enter

                return:
                    bool
        """
        addressIsInTheHouse = False

        if WebTool.check_attribute_type_conformity(address, str):
            try:
                value = ipaddress.ip_address(address.split("%")[0])
                # an IPv4 address can be written in an IPv6 one
                value = getattr(value, "ipv4_mapped", None) or value
                addressIsInTheHouse = value.is_private or value.is_loopback or value.is_link_local
            except ValueError:
                addressIsInTheHouse = False

        return addressIsInTheHouse

    @staticmethod
    def is_web_installed():
        """
            method used for know if the library which speaks to the browsers (websockets) is installed on the computer

                return:
                    bool
        """
        return WEB_IS_INSTALLED

    @staticmethod
    def is_certificate_usable(filePath: str, address: str):
        """
            method used for know if a certificate can still be used by the computer

                return:
                    bool (False if the file is not a certificate, if it ends soon, or if the address of the computer changed)
        """
        certificateIsUsable = False

        try:
            from cryptography import x509

            # str: python would open and close a number as a file already opened by the program
            with open(str(filePath), "rb") as certificateFile:
                certificate = x509.load_pem_x509_certificate(certificateFile.read())

            names = certificate.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
            remainingLife = certificate.not_valid_after_utc - datetime.now(timezone.utc)
            certificateIsUsable = ipaddress.ip_address(address) in names.get_values_for_type(x509.IPAddress) and remainingLife > timedelta(days=WEB_CERTIFICATE_MINIMUM_DURATION)
        except Exception:
            # no file, bad file, or cryptography is not installed
            certificateIsUsable = False

        return certificateIsUsable

    """get methods"""
    @staticmethod
    def get_house_address():
        """
            method used for get the address of the computer in the house
            (nothing is sent: the computer only chooses its network card)

                return:
                    str (WEB_LOCAL_ADDRESS if there is no network)
        """
        address = WEB_LOCAL_ADDRESS

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as link:
                link.connect(("192.168.255.255", 9))
                address = link.getsockname()[0]
        except OSError:
            address = WEB_LOCAL_ADDRESS

        return address

    @staticmethod
    def get_window_command(applicationDirectory: str):
        """
            method used for get the command which shows an authorized application to a visitor, in its own program
            (the authorized checksum is in the command: the program refuses files changed after the authorization)

                return:
                    list of str ([] if the application is not conform or not authorized)
        """
        command = []

        if ApplicationTool.is_application_conform(applicationDirectory) and ApplicationTool.is_application_authorized(applicationDirectory):
            # this file is in classes/tools/webTools
            launcherPath = str(Path(__file__).resolve().parents[3] / LAUNCHERS_FOLDER_NAME / WEB_WINDOW_LAUNCHER_FILE_NAME)
            command = [ProcessTool.get_python_path(), launcherPath, os.path.abspath(applicationDirectory), ApplicationTool.get_authorized_checksum(applicationDirectory)]

        return command

    @staticmethod
    def get_home_command(homeDirectory: str, interfacePath: str = ""):
        """
            method used for get the command which shows the home page of senna to a visitor, in its own program
            (interfacePath: file which opens the graphic interface of a system, its window takes the place of the home page of senna)

                return:
                    list of str ([] if the folder of the home page or the launcher does not exist)
        """
        command = []

        if FolderTool.folder_exists(homeDirectory) and (interfacePath == "" or FileTool.file_exists(interfacePath)):
            launcherPath = str(Path(__file__).resolve().parents[3] / LAUNCHERS_FOLDER_NAME / WEB_WINDOW_LAUNCHER_FILE_NAME)
            command = [ProcessTool.get_python_path(), launcherPath, os.path.abspath(homeDirectory), WEB_HOME_MARK]

            if interfacePath != "":
                command[-1:] = [WEB_INTERFACE_MARK, os.path.abspath(interfacePath)]

        return command

    @staticmethod
    def get_window_environment(pixelRatio: float):
        """
            method used for get the environment of the program which shows a window to a visitor: no screen, and letters as precise as the screen of the visitor
            (the first values are kept in WEB_ENVIRONMENT_VARIABLE: an application started from this window must appear on the real screen, see restore_environment)

                return:
                    dict
        """
        firstValues = {name: os.environ.get(name) for name in WEB_QT_VARIABLES}

        # linux without screen, or senna started by ssh: the applications work without showing their window, their widget is visible
        if sys.platform.startswith("linux") and firstValues["QT_QPA_PLATFORM"] is None and "DISPLAY" not in os.environ and "WAYLAND_DISPLAY" not in os.environ:
            firstValues["QT_QPA_PLATFORM"] = "offscreen"

        environment = os.environ | {
            SENNA_PROCESS_MARK: ProcessTool.create_senna_process_mark(),
            WEB_ENVIRONMENT_VARIABLE: json.dumps(firstValues),
            # read by Qt when it starts
            "QT_QPA_PLATFORM": "offscreen",
            "QT_SCALE_FACTOR": str(pixelRatio)
        }

        # windows: without screen, Qt does not find the fonts by itself and the texts would be invisible
        # (Qt reads this variable at its first text, after restore_environment: it is not in WEB_QT_VARIABLES, it must stay)
        if sys.platform == "win32" and "QT_QPA_FONTDIR" not in os.environ:
            environment["QT_QPA_FONTDIR"] = os.path.join(os.environ.get("WINDIR", "C:\\Windows"), "Fonts")

        return environment

    @staticmethod
    def restore_environment():
        """
            method used by the program of a visitor when its window is created: the programs that it starts receive the first environment, see get_window_environment

                return:
                    bool (False if there is nothing to restore)
        """
        success = False
        firstValues = os.environ.pop(WEB_ENVIRONMENT_VARIABLE, "")

        if firstValues != "":
            for name, value in json.loads(firstValues).items():
                if value is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = value

            success = True

        return success

    """password methods"""
    @staticmethod
    def create_password():
        """
            method used for create a password by chance, easy to write on a phone (example: 3f2a-91bc-04d7-e85c)

                return:
                    str
        """
        return "-".join(secrets.token_hex(WEB_PASSWORD_GROUP_SIZE) for number in range(WEB_PASSWORD_GROUPS))

    @staticmethod
    def create_password_record(password: str):
        """
            method used for get what must be kept in a file for recognize a password: the password itself is never written

                return:
                    dict ({} if the password is not conform)
        """
        record = {}

        if WebTool.check_password_conformity(password):
            salt = secrets.token_bytes(WEB_PASSWORD_SALT_SIZE)
            record = {"salt": salt.hex(), "fingerprint": WebTool.calculate_fingerprint(password, salt).hex()}

        return record

    @staticmethod
    def calculate_fingerprint(password: str, salt: bytes):
        """
            method used by the tool for calculate the fingerprint of a password

                return:
                    bytes
        """
        # surrogatepass: a text received from a browser can contain half characters
        return hashlib.scrypt(password.encode(BYTES_ENCODING, "surrogatepass"), salt=salt, n=WEB_PASSWORD_COST, r=WEB_PASSWORD_BLOCK_SIZE, p=1)

    """file methods"""
    @staticmethod
    def write_private_file(filePath: str, content: bytes):
        """
            method used for write a file that only the user can read

                return:
                    bool
        """
        success = False

        if WebTool.check_attribute_type_conformity(filePath, str) and WebTool.check_attribute_type_conformity(content, bytes):
            try:
                # deleted before: an old file could have other permissions
                FileTool.delete_file(filePath)

                with os.fdopen(os.open(filePath, os.O_WRONLY | os.O_CREAT | os.O_EXCL, WEB_FILE_PERMISSIONS), "wb") as privateFile:
                    privateFile.write(content)

                success = True
            except (OSError, ValueError):
                success = False

        return success

    @staticmethod
    def create_certificate(filePath: str, address: str):
        """
            method used for create the certificate of the https, with its key, in a file that only the user can read
            (the browser warns the first time: nobody else guarantees this certificate)

                return:
                    bool
        """
        success = False

        try:
            from cryptography import x509
            from cryptography.hazmat.primitives import hashes, serialization
            from cryptography.hazmat.primitives.asymmetric import ec
            from cryptography.x509.oid import NameOID

            key = ec.generate_private_key(ec.SECP256R1())
            name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "senna")])
            date = datetime.now(timezone.utc)
            names = [x509.DNSName("localhost")] + [x509.IPAddress(ipaddress.ip_address(value)) for value in sorted({address, WEB_LOCAL_ADDRESS})]

            certificate = x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
            # one day before: the clock of a phone can be a little late
            certificate = certificate.serial_number(x509.random_serial_number()).not_valid_before(date - timedelta(days=1)).not_valid_after(date + timedelta(days=WEB_CERTIFICATE_DURATION))
            certificate = certificate.add_extension(x509.SubjectAlternativeName(names), critical=False)
            # it can not be used for create other certificates
            certificate = certificate.add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
            certificate = certificate.add_extension(x509.ExtendedKeyUsage([x509.oid.ExtendedKeyUsageOID.SERVER_AUTH]), critical=False).sign(key, hashes.SHA256())

            keyContent = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
            success = WebTool.write_private_file(filePath, keyContent + certificate.public_bytes(serialization.Encoding.PEM))
        except Exception:
            # bad address, or cryptography is not installed
            success = False

        return success

    """message methods"""
    @staticmethod
    def read_message(text):
        """
            method used for read a message of a browser: a dict in json

                return:
                    dict ({} if the message is not conform)
        """
        message = {}

        if WebTool.check_attribute_type_conformity(text, str) and len(text) <= MAX_WEB_MESSAGE_SIZE:
            try:
                data = json.loads(text)

                if WebTool.check_attribute_type_conformity(data, dict):
                    message = data
            except (ValueError, RecursionError):
                message = {}

        return message

    @staticmethod
    def check_color_conformity(color: str):
        """
            method used for check if a value is a color like #1b2a4d: nothing else can be written in the style of the page

                return:
                    bool
        """
        return WebTool.check_attribute_type_conformity(color, str) and re.fullmatch("#[0-9a-fA-F]{6}", color) is not None

    @staticmethod
    def read_number(value, minimum, maximum):
        """
            method used for read a number given by a browser, always kept between two limits

                return:
                    float (minimum if the value is not a number)
        """
        number = minimum

        if WebTool.check_attribute_type_conformity(value, (int, float)) and WebTool.check_attribute_type_conformity(value, bool) == False:
            # "not a number" is not equal to itself: it is refused, infinite takes the limit
            if value == value:
                number = max(minimum, min(value, maximum))

        return number

    @staticmethod
    def read_visitor_size(message: dict):
        """
            method used for read the size of the screen of a visitor: a false value can not fill the memory of the computer

                return:
                    dict (width and height: int, pixelRatio: float)
        """
        return {
            "width": round(WebTool.read_number(message.get("width"), WEB_MINIMUM_SIZE, WEB_MAXIMUM_WIDTH)),
            "height": round(WebTool.read_number(message.get("height"), WEB_MINIMUM_SIZE, WEB_MAXIMUM_HEIGHT)),
            "pixelRatio": float(WebTool.read_number(message.get("pixelRatio"), 1.0, WEB_MAXIMUM_PIXEL_RATIO))
        }

    @staticmethod
    def read_window_message(message: dict):
        """
            method used for read a message that a browser sends to its window: only the awaited messages and values are kept
                - seen: the browser showed a picture
                - size: the size of the screen changed
                - touch: a finger touches the window
                - wheel: the mouse scrolls the window
                - text: the user writes in a field
                - arrow: the user presses an arrow of the keyboard, out of a field
                - return: the user presses the key Enter in a field
                - back: the user closes the application and comes back to the home page

                return:
                    dict ({} if the message is not conform)
        """
        result = {}
        kind = message.get("kind")

        if kind in ("seen", "back"):
            result = {"kind": kind}
        elif kind == "size":
            result = {"kind": kind} | WebTool.read_visitor_size(message)
        elif kind == "touch":
            point = [message.get("x"), message.get("y")]

            if message.get("gesture") in (TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE, TOUCH_CANCEL) and TouchTool.check_point_conformity(point):
                result = {"kind": kind, "gesture": message["gesture"], "point": point}
        elif kind == "wheel":
            point = [message.get("x"), message.get("y")]
            movement = WebTool.read_number(message.get("movement"), -WEB_MAXIMUM_WHEEL_MOVEMENT, WEB_MAXIMUM_WHEEL_MOVEMENT)

            if TouchTool.check_point_conformity(point) and WebTool.check_attribute_type_conformity(message.get("movement"), (int, float)):
                result = {"kind": kind, "movement": movement, "point": point}
        elif kind == "arrow":
            if message.get("arrow") in ARROWS:
                result = {"kind": kind, "arrow": message["arrow"]}
        elif kind == "return":
            number = message.get("field")

            if WebTool.check_attribute_type_conformity(number, int) and number >= 0:
                result = {"kind": kind, "field": number}
        elif kind == "text":
            number, text = message.get("field"), message.get("text")

            if WebTool.check_attribute_type_conformity(number, int) and WebTool.check_attribute_type_conformity(text, str) and number >= 0:
                # revision: number of the text, given back to the browser with what the field then contains
                result = {"kind": kind, "field": number, "text": text, "revision": round(WebTool.read_number(message.get("revision"), 0, MAX_WEB_REVISION))}

        return result

    @staticmethod
    def send_to_program(outputFile, content: bytes):
        """
            method used for send a message to the other program: its size, then its content

                return:
                    bool (False if the other program is ended)
        """
        success = False

        try:
            outputFile.write(struct.pack(">I", len(content)) + content)
            outputFile.flush()
            success = True
        except (OSError, ValueError):
            # ValueError: the file is already closed
            success = False

        return success

    @staticmethod
    def receive_from_program(inputFile):
        """
            method used for read a message of the other program: it waits the message

                return:
                    bytes (None if the other program is ended, or if the message is not conform)
        """
        content = None

        try:
            header = inputFile.read(4)

            if len(header) == 4:
                size = struct.unpack(">I", header)[0]

                if size <= MAX_WEB_WINDOW_MESSAGE_SIZE:
                    data = inputFile.read(size)

                    if len(data) == size:
                        content = data
        except (OSError, ValueError):
            content = None

        return content

    """server methods"""
    @staticmethod
    def create_server(visitorMethod, requestMethod, address: str, port: int, certificatePath: str = ""):
        """
            method used for wait the browsers on a port of the computer
                - visitorMethod: method which receives the link of each visitor, in its own thread
                - requestMethod: method which answers before the opening of the link (example: gives the page)
                - certificatePath: certificate of the https ("" for http: only for the computer itself)

                return:
                    Server of websockets, its method serve_forever waits the browsers (None if websockets is not installed, or if the computer refuses)
        """
        server = None

        if WEB_IS_INSTALLED and callable(visitorMethod) and callable(requestMethod) and (port == 0 or NetworkTool.check_port_conformity(port)):
            # the errors of the visitors (example: a scanner of the network) must not fill the terminal
            logger = logging.getLogger("senna.web")
            logger.setLevel(logging.CRITICAL + 1)

            try:
                context = None

                if certificatePath != "":
                    import ssl
                    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
                    context.minimum_version = ssl.TLSVersion.TLSv1_2
                    context.load_cert_chain(certificatePath)

                # without compression: the pictures are already compressed
                server = serve(visitorMethod, address, port, ssl=context, process_request=requestMethod, compression=None, max_size=MAX_WEB_MESSAGE_SIZE, logger=logger, server_header=None)
            except (OSError, ValueError, TypeError):
                server = None

        return server

    @staticmethod
    def create_page_answer(content: bytes):
        """
            method used for give the page to the browser: another web site can not show it in its own page, nor add a code in it

                return:
                    Response of websockets (None if websockets is not installed)
        """
        answer = None

        if WEB_IS_INSTALLED:
            headers = Headers()
            headers["Content-Type"] = "text/html; charset=utf-8"
            headers["Content-Length"] = str(len(content))
            headers["Cache-Control"] = "no-store"
            headers["Content-Security-Policy"] = "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src blob:; connect-src 'self' ws: wss:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'"
            headers["X-Content-Type-Options"] = "nosniff"
            headers["Referrer-Policy"] = "no-referrer"
            headers["Connection"] = "close"
            answer = Response(200, "OK", headers, content)

        return answer

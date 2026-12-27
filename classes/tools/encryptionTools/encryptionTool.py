"""extra import"""
import secrets

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

"""core imports"""
from globalValues import ENCRYPTION_MARK
from globalValues import ENCRYPTION_NONCE_LENGTH
from globalValues import ENCRYPTION_TAG_LENGTH
from globalValues import ENCRYPTION_KEY_LENGTH
from globalValues import ENCRYPTION_KEY_PURPOSE
from globalValues import MIN_SECRET_KEY_LENGTH
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of encryption tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a encryption tool"

class EncryptionTool(Tool):
    """
        class contained all basic information/functionality of a encryption tool:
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
                    toolType: category/type of the tool (str: encryptionTool)
                    toolName: name of the tool (str: EncryptionTool)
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

            (the data are encrypted with ChaCha20-Poly1305: it hides them, and it shows if something was changed)
            (the same secret key is needed for encrypt and for decrypt: without it, the data can not be read)
            (the secret key is never kept by the tool: it is given to each method)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptionTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptionTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptionTool)

                    check methods:
                        check_secret_key_conformity: method used for check if a value can be a secret key (return: bool)
                        check_encrypted_data_conformity: method used for check if a value looks like a data encrypted by senna (return: bool)

                    encryption methods:
                        create_encryption_key: method used for create the key which encrypts, from the secret key (return: bytes (b"" if the secret key is not conform))
                        encrypt_data: method used for hide a data (return: bytes (b"" if the data is not encrypted))
                        decrypt_data: method used for find again a data hidden by encrypt_data (return: bytes (None if the data is refused))
    """

    def __init__(self, toolId: int = 1, toolType: str = "encryptionTool", toolName: str = "EncryptionTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "EncryptionTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptionTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """check methods"""
    @staticmethod
    def check_secret_key_conformity(secretKey: str):
        """
            method used for check if a value can be a secret key: a text of 32 characters or more

                return:
                    bool
        """
        secretKeyIsConform = False

        if EncryptionTool.check_attribute_type_conformity(secretKey, str) and len(secretKey) >= MIN_SECRET_KEY_LENGTH:
            try:
                # the encryption and the signature need bytes: some damaged texts can not be converted
                secretKey.encode(BYTES_ENCODING)
                secretKeyIsConform = True
            except Exception as error:
                secretKeyIsConform = False

        return secretKeyIsConform

    @staticmethod
    def check_encrypted_data_conformity(encryptedData: bytes):
        """
            method used for check if a value looks like a data encrypted by senna: good first bytes and sufficient size
            (it does not say if the data can be read: decrypt_data does it)

                return:
                    bool
        """
        encryptedDataIsConform = False

        if EncryptionTool.check_attribute_type_conformity(encryptedData, bytes):
            if len(encryptedData) >= len(ENCRYPTION_MARK) + ENCRYPTION_NONCE_LENGTH + ENCRYPTION_TAG_LENGTH:
                encryptedDataIsConform = encryptedData.startswith(ENCRYPTION_MARK)

        return encryptedDataIsConform

    """encryption methods"""
    @staticmethod
    def create_encryption_key(secretKey: str):
        """
            method used for create the key which encrypts, from the secret key: the same secret key always gives the same key
            (the secret key also signs the messages: a key must have only one use, so another one is created for the encryption)

                return:
                    bytes (b"" if the secret key is not conform)
        """
        encryptionKey = b""

        if EncryptionTool.check_secret_key_conformity(secretKey):
            try:
                creator = HKDF(algorithm=hashes.SHA256(), length=ENCRYPTION_KEY_LENGTH, salt=None, info=ENCRYPTION_KEY_PURPOSE)
                encryptionKey = creator.derive(secretKey.encode(BYTES_ENCODING))
            except Exception as error:
                encryptionKey = b""

        return encryptionKey

    @staticmethod
    def encrypt_data(data: bytes, secretKey: str):
        """
            method used for hide a data: only somebody who knows the secret key can read it
                - the result contains: the mark of senna, a random number, the hidden data, and a proof that nothing was changed
                - the same data encrypted two times gives two different results: somebody who listens can not compare them
                - the size of the data is not hidden

                example:
                    EncryptionTool.encrypt_data(b"light on", secretKey) -> b"SEN1..."

                return:
                    bytes (b"" if the data is not encrypted: value not conform)
        """
        encryptedData = b""

        if EncryptionTool.check_attribute_type_conformity(data, bytes):
            encryptionKey = EncryptionTool.create_encryption_key(secretKey)

            if encryptionKey != b"":
                try:
                    # a new random number each time: the same number used two times would weaken the encryption
                    nonce = secrets.token_bytes(ENCRYPTION_NONCE_LENGTH)
                    hiddenData = ChaCha20Poly1305(encryptionKey).encrypt(nonce, data, ENCRYPTION_MARK)
                    encryptedData = ENCRYPTION_MARK + nonce + hiddenData
                except Exception as error:
                    encryptedData = b""

        return encryptedData

    @staticmethod
    def decrypt_data(encryptedData: bytes, secretKey: str):
        """
            method used for find again a data hidden by encrypt_data
            (a data is refused if it is not encrypted, if it was encrypted with another secret key, or if something was changed)

                return:
                    bytes (None if the data is refused)
        """
        data = None

        if EncryptionTool.check_encrypted_data_conformity(encryptedData):
            encryptionKey = EncryptionTool.create_encryption_key(secretKey)

            if encryptionKey != b"":
                nonceEnd = len(ENCRYPTION_MARK) + ENCRYPTION_NONCE_LENGTH
                nonce = encryptedData[len(ENCRYPTION_MARK):nonceEnd]
                hiddenData = encryptedData[nonceEnd:]

                try:
                    data = ChaCha20Poly1305(encryptionKey).decrypt(nonce, hiddenData, ENCRYPTION_MARK)
                except Exception as error:
                    # bad secret key or modified data: the library does not say which one
                    data = None

        return data

"""core imports"""
from classes.utils.files.file import *
from classes.utils.secretKeys.secretKey import SecretKey
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

"""basic values"""
BASIC_DESCRIPTION = "instance of secret key file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of the file which contains a secret key, without the key itself"

class SecretKeyFile(File):
    """
        class contained all informations of the file which contains a secret key, searched with the FileTool and the SecretKeyTool:

            (the secret key is never kept by the class: read_secret_key gives it in a SecretKey)

            example, start of a program:
                secretKeyFile = SecretKeyFile(filePath=SecretKeyTool.get_secret_key_file_path(), readOnly=False)

                if secretKeyFile.fileExists == False:
                    secretKeyFile.create_secret_key()

                if secretKeyFile.secretKeyFileIsProtected == False:
                    secretKeyFile.protect()

                secretKey = secretKeyFile.read_secret_key()

            heritage:
                MainClass
                File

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

                filePath: str
                includeChecksum: bool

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

                file informations (snapshot of the file at the last search):
                    includeChecksum: not used by this class, see fileChecksum (bool)
                    filePath: absolute path of the file, the link itself if the file is a symbolic link (str)
                    fileRealPath: real path of the file, target of the link if the file is a symbolic link (str) (readonly)
                    fileDirectory: path of the parent directory of the file (str) (readonly)
                    fileName: name of the file with the extension (str) (readonly)
                    fileBaseName: name of the file without the extension (str) (readonly)
                    fileExtension: extension of the file (str) (readonly)
                    fileSize: size of the file in bytes, -1 if the file is not found (int) (readonly)
                    filePermissions: octal permissions of the file, "" if the file is not found (str) (readonly)
                    fileChecksum: always "", a fingerprint of the content is not needed: see secretKeyFingerprint (str) (readonly)
                    fileExists: allow to know if the file was found on the disk (bool) (readonly)
                    fileIsReadable: allow to know if the file is readable (bool) (readonly)
                    fileIsWritable: allow to know if the file is writable (bool) (readonly)
                    fileIsExecutable: allow to know if the file is executable (bool) (readonly)
                    fileIsSymlink: allow to know if the file is a symbolic link (bool) (readonly)
                    fileCreationDatetime: creation datetime of the file (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) (readonly)
                    fileCreationDatetimeIsoFormat (str) (readonly)
                    fileModificationDatetime: datetime of the last modification of the file, in UTC (datetime or None) (readonly)
                    fileModificationDatetimeIsoFormat (str) (readonly)
                    fileAccessDatetime: datetime of the last access of the file, in UTC (datetime or None) (readonly)
                    fileAccessDatetimeIsoFormat (str) (readonly)

                secret key informations (the secret key itself is never kept):
                    secretKeyIsValid: allow to know if the file contains a conform secret key (bool) (readonly)
                    secretKeyFingerprint: short code which allows to recognize the secret key without show it, "" if there is no conform secret key (str) (readonly)
                    secretKeyFileIsProtected: allow to know if only the user (and the administrators of the computer) can read the file (bool) (readonly)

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

            (a locked class can read the secret key, but it can not write or protect the file: see readOnly)

            methods:
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk, written in MainClass (return: SecretKeyFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk, written in MainClass (return: SecretKeyFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk, written in MainClass (return: SecretKeyFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_secret_key_informations: method used for search the informations of the secret key of a file (return: dict)
                    search_file_informations: method used for search all the informations of a secret key file on the disk (return: dict)

                check methods:
                    check_secretKeyIsValid_conformity: method used for check the conformity of the secretKeyIsValid attribute (return: bool)
                    check_secretKeyFingerprint_conformity: method used for check the conformity of the secretKeyFingerprint attribute (return: bool)
                    check_secretKeyFileIsProtected_conformity: method used for check the conformity of the secretKeyFileIsProtected attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of its secret key from a dict (return: bool)

                key methods:
                    read_secret_key: method used for read the secret key of the file (return: SecretKey (False if there is no conform secret key))
                    write_secret_key: method used for write a secret key in the file, an existing file is only replaced if it is asked (return: bool)
                    create_secret_key: method used for write a new secret key in the file, an existing file is only replaced if it is asked (return: bool)
                    protect: method used for forbid the file to the other users (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "SecretKeyFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SecretKeyFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            File.__init__(self,
                          filePath=filePath,
                          includeChecksum=includeChecksum,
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
    @staticmethod
    def search_secret_key_informations(filePath: str):
        """
            method used for search the informations of the secret key of a file: the secret key is read, then forgotten

                return:
                    dict
        """
        secretKey = SecretKeyTool.read_secret_key(filePath)

        return {
            'secretKeyIsValid': secretKey != "",
            'secretKeyFingerprint': SecretKeyTool.get_secret_key_fingerprint(secretKey),
            'secretKeyFileIsProtected': SecretKeyTool.is_secret_key_file_protected(filePath)
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a secret key file on the disk with the FileTool and the SecretKeyTool
            (the checksum of the content is never computed: it would help somebody to guess a simple key)

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, False)
        informations.update(SecretKeyFile.search_secret_key_informations(informations["filePath"]))

        return informations

    ###Properties###
    @property
    def secretKeyIsValid(self):
        return self._secretKeyIsValid

    @secretKeyIsValid.setter
    def secretKeyIsValid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def secretKeyFingerprint(self):
        return self._secretKeyFingerprint

    @secretKeyFingerprint.setter
    def secretKeyFingerprint(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def secretKeyFileIsProtected(self):
        return self._secretKeyFileIsProtected

    @secretKeyFileIsProtected.setter
    def secretKeyFileIsProtected(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_secretKeyIsValid_conformity(self):
        """
            method used for check the secretKeyIsValid attribute conformity

                return:
                    bool
        """
        secretKeyIsValidIsConform = False

        if self.check_attribute_type_conformity(self.secretKeyIsValid, bool):
            secretKeyIsValidIsConform = True

        return secretKeyIsValidIsConform

    def check_secretKeyFingerprint_conformity(self):
        """
            method used for check the secretKeyFingerprint attribute conformity

                return:
                    bool
        """
        secretKeyFingerprintIsConform = False

        if self.check_attribute_type_conformity(self.secretKeyFingerprint, str):
            secretKeyFingerprintIsConform = True

        return secretKeyFingerprintIsConform

    def check_secretKeyFileIsProtected_conformity(self):
        """
            method used for check the secretKeyFileIsProtected attribute conformity

                return:
                    bool
        """
        secretKeyFileIsProtectedIsConform = False

        if self.check_attribute_type_conformity(self.secretKeyFileIsProtected, bool):
            secretKeyFileIsProtectedIsConform = True

        return secretKeyFileIsProtectedIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if File.check_attributes_conformity(self):
            if (self.check_secretKeyIsValid_conformity() and self.check_secretKeyFingerprint_conformity()
                    and self.check_secretKeyFileIsProtected_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file and of its secret key from a dict, without search on the disk

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data["secretKeyIsValid"], bool) == False:
            raise TypeError("secretKeyIsValid must be bool")

        if self.check_attribute_type_conformity(data["secretKeyFingerprint"], str) == False:
            raise TypeError("secretKeyFingerprint must be str")

        if self.check_attribute_type_conformity(data["secretKeyFileIsProtected"], bool) == False:
            raise TypeError("secretKeyFileIsProtected must be bool")

        if File.restore_file_informations(self, data):
            self._secretKeyIsValid = data["secretKeyIsValid"]
            self._secretKeyFingerprint = data["secretKeyFingerprint"]
            self._secretKeyFileIsProtected = data["secretKeyFileIsProtected"]
            success = True

        return success

    """key methods"""
    def read_secret_key(self):
        """
            method used for read the secret key of the file, the secret key is not kept by the class

                return:
                    SecretKey (False if the file is not found, or if it does not contain a conform secret key)
        """
        secretKey = False
        value = SecretKeyTool.read_secret_key(self.filePath)

        if value != "":
            secretKey = SecretKey(secretKeyValue=value)

        return secretKey

    def write_secret_key(self, secretKey: SecretKey, overwrite: bool = False):
        """
            method used for write a secret key in the file, then the informations of the class are searched again
            (overwrite: True for replace an existing file, without the old secret key the files encrypted with it can not be read anymore)

                return:
                    bool (False if the class is locked, if the file exists and overwrite is False, or if the writing failed)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(secretKey, SecretKey):
                if SecretKeyTool.save_secret_key(secretKey.secretKeyValue, self.filePath, overwrite):
                    self.refresh()
                    success = True

        return success

    def create_secret_key(self, overwrite: bool = False):
        """
            method used for write a new secret key in the file: to do on only one computer, then the file is copied on the others
            (overwrite: True for replace an existing file, without the old secret key the files encrypted with it can not be read anymore)

                return:
                    bool (False if the class is locked, if the file exists and overwrite is False, or if the writing failed)
        """
        return self.write_secret_key(SecretKey(secretKeyValue=SecretKeyTool.create_secret_key()), overwrite)

    def protect(self):
        """
            method used for forbid the file to the other users, then the informations of the class are searched again

                return:
                    bool (True if the file is protected)
        """
        success = False

        if self.readOnly == False:
            if SecretKeyTool.protect_secret_key_file(self.filePath):
                self.refresh()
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
            superData = File.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'secretKeyIsValid': self.secretKeyIsValid,
                    'secretKeyFingerprint': self.secretKeyFingerprint,
                    'secretKeyFileIsProtected': self.secretKeyFileIsProtected
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{File.__str__(self)}\
                secretKeyIsValid: {self.secretKeyIsValid}\n\
                secretKeyFingerprint: {self.secretKeyFingerprint}\n\
                secretKeyFileIsProtected: {self.secretKeyFileIsProtected}\n")
        else:
            return NOT_CONFORM_TEXT
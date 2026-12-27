"""core imports"""
from globalValues import ENCRYPTION_MARK
from classes.utils.files.file import *
from classes.utils.files.bytesFile import BytesFile
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.fileTools.encryptedFileTool import EncryptedFileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of an encrypted file of the disk"

class EncryptedFile(File):
    """
        class contained all informations of an encrypted file of the disk, searched with the FileTool and the EncryptedFileTool:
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
                    includeChecksum: allow to know if the content of the file is read for compute fileChecksum at the next search (bool)
                    filePath: absolute path of the file, the link itself if the file is a symbolic link (str)
                    fileRealPath: real path of the file, target of the link if the file is a symbolic link (str) (readonly)
                    fileDirectory: path of the parent directory of the file (str) (readonly)
                    fileName: name of the file with the extension (str) (readonly)
                    fileBaseName: name of the file without the extension (str) (readonly)
                    fileExtension: extension of the file (str) (readonly)
                    fileSize: size of the file in bytes, -1 if the file is not found (int) (readonly)
                    filePermissions: octal permissions of the file, "" if the file is not found (str) (readonly)
                    fileChecksum: SHA-256 checksum of the content of the file, "" if not computed (str) (readonly)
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

                encrypted informations (the content of the file and the secret key are never kept):
                    encryptedIsAnalyzed: allow to know if the content was decrypted with the good secret key at the last search, see analyze (bool) (readonly)
                    encryptedFormat: method of encryption recognized with the first bytes (SEN1: see ENCRYPTION_MARK), "" if the file is not encrypted by senna (str) (readonly)
                    encryptedIsValid: allow to know if the file looks like a complete encrypted file, it does not say if the content can be decrypted (bool) (readonly)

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

            (without the secret key, only the outside of the file is known: analyze reads the content with the secret key)
            (the secret key is never kept by the class: it is given to each method, and it is never in to_dict)
            (a locked class can read the content, but it can not write it: see readOnly)

            methods:
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk, written in MainClass (return: EncryptedFile)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk, written in MainClass (return: EncryptedFile)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk, written in MainClass (return: EncryptedFile)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_encrypted_format: method used for recognize the method of encryption with the first bytes of a file (return: str)
                    search_encrypted_informations: method used for search the informations known without the secret key (return: dict)
                    search_content_informations: method used for search the informations known only with the secret key (return: dict)
                    search_file_informations: method used for search all the informations of an encrypted file on the disk (return: dict)

                check methods:
                    check_encryptedIsAnalyzed_conformity: method used for check the conformity of the encryptedIsAnalyzed attribute (return: bool)
                    check_encryptedFormat_conformity: method used for check the conformity of the encryptedFormat attribute (return: bool)
                    check_encryptedIsValid_conformity: method used for check the conformity of the encryptedIsValid attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file and of its content from a dict (return: bool)

                content methods:
                    analyze: method used for search again the informations of the file, with the ones of its content (return: bool, False if the content is not decrypted)
                    read_content: method used for read and decrypt the content of the file (return: bytes, defaultValue if the reading failed)
                    write_content: method used for encrypt a content and write it to the file (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "EncryptedFile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedFile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    def search_encrypted_format(sample: bytes):
        """
            method used for recognize the method of encryption with the first bytes of a file

                return:
                    str ("" if the file is not encrypted by senna)
        """
        encryptedFormat = ""

        if EncryptedFile.check_attribute_type_conformity(sample, bytes) and sample.startswith(ENCRYPTION_MARK):
            encryptedFormat = ENCRYPTION_MARK.decode(BYTES_ENCODING)

        return encryptedFormat

    @staticmethod
    def search_encrypted_informations(filePath: str):
        """
            method used for search the informations known without the secret key, with only the beginning of the file

                return:
                    dict
        """
        sample = BytesFile.read_bytes_sample(filePath)

        return {
            'encryptedIsAnalyzed': False,
            'encryptedFormat': EncryptedFile.search_encrypted_format(sample),
            'encryptedIsValid': EncryptionTool.check_encrypted_data_conformity(sample)
        }

    @staticmethod
    def search_content_informations(filePath: str, secretKey: str):
        """
            method used for search the informations known only with the secret key

                return:
                    dict
        """
        content = EncryptedFileTool.read_encrypted_file(filePath, secretKey)

        return {
            # b"" is an empty content: only False is a failure
            'encryptedIsAnalyzed': EncryptedFile.check_attribute_type_conformity(content, bytes)
        }

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of an encrypted file on the disk with the FileTool and the EncryptedFileTool

                return:
                    dict
        """
        informations = File.search_file_informations(filePath, includeChecksum)
        informations.update(EncryptedFile.search_encrypted_informations(informations["filePath"]))

        return informations

    ###Properties###
    @property
    def encryptedIsAnalyzed(self):
        return self._encryptedIsAnalyzed

    @encryptedIsAnalyzed.setter
    def encryptedIsAnalyzed(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def encryptedFormat(self):
        return self._encryptedFormat

    @encryptedFormat.setter
    def encryptedFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def encryptedIsValid(self):
        return self._encryptedIsValid

    @encryptedIsValid.setter
    def encryptedIsValid(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_encryptedIsAnalyzed_conformity(self):
        """
            method used for check the encryptedIsAnalyzed attribute conformity

                return:
                    bool
        """
        encryptedIsAnalyzedIsConform = False

        if self.check_attribute_type_conformity(self.encryptedIsAnalyzed, bool):
            encryptedIsAnalyzedIsConform = True

        return encryptedIsAnalyzedIsConform

    def check_encryptedFormat_conformity(self):
        """
            method used for check the encryptedFormat attribute conformity

                return:
                    bool
        """
        encryptedFormatIsConform = False

        if self.check_attribute_type_conformity(self.encryptedFormat, str):
            encryptedFormatIsConform = True

        return encryptedFormatIsConform

    def check_encryptedIsValid_conformity(self):
        """
            method used for check the encryptedIsValid attribute conformity

                return:
                    bool
        """
        encryptedIsValidIsConform = False

        if self.check_attribute_type_conformity(self.encryptedIsValid, bool):
            encryptedIsValidIsConform = True

        return encryptedIsValidIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if File.check_attributes_conformity(self):
            if (self.check_encryptedIsAnalyzed_conformity() and self.check_encryptedFormat_conformity()
                    and self.check_encryptedIsValid_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file and of its content from a dict, without search on the disk

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data["encryptedIsAnalyzed"], bool) == False:
            raise TypeError("encryptedIsAnalyzed must be bool")

        if self.check_attribute_type_conformity(data["encryptedFormat"], str) == False:
            raise TypeError("encryptedFormat must be str")

        if self.check_attribute_type_conformity(data["encryptedIsValid"], bool) == False:
            raise TypeError("encryptedIsValid must be bool")

        if File.restore_file_informations(self, data):
            self._encryptedIsAnalyzed = data["encryptedIsAnalyzed"]
            self._encryptedFormat = data["encryptedFormat"]
            self._encryptedIsValid = data["encryptedIsValid"]
            success = True

        return success

    """content methods"""
    def analyze(self, secretKey: str):
        """
            method used for search again the informations of the file on the disk, with the ones of its content
            (if the content is not decrypted, the informations known without the secret key are updated)

                return:
                    bool (True if the content was decrypted: good secret key and file not modified by somebody else)
        """
        success = False

        if self.readOnly == False and self.filePath != "":
            informations = self.search_file_informations(self.filePath, self.includeChecksum)
            informations.update(self.search_content_informations(informations["filePath"], secretKey))

            self.restore_file_informations(informations)
            self.update_update_informations()
            success = self.encryptedIsAnalyzed

        return success

    def read_content(self, secretKey: str, defaultValue=False):
        """
            method used for read and decrypt the content of the file, the content is not kept by the class
            (an empty content return b"": compare with defaultValue for recognize a failure)

                return:
                    bytes (defaultValue if the reading failed)
        """
        return EncryptedFileTool.read_encrypted_file(self.filePath, secretKey, defaultValue=defaultValue)

    def write_content(self, content: bytes, secretKey: str):
        """
            method used for encrypt a content and write it to the file, then the informations of the class are searched again
            (the previous content is replaced, the file is created if it does not exist, but not its directory)

                return:
                    bool (False if the class is locked or if the writing failed)
        """
        success = False

        if self.readOnly == False:
            if EncryptedFileTool.write_encrypted_file(self.filePath, content, secretKey):
                self.analyze(secretKey)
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
                    'encryptedIsAnalyzed': self.encryptedIsAnalyzed,
                    'encryptedFormat': self.encryptedFormat,
                    'encryptedIsValid': self.encryptedIsValid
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
                encryptedIsAnalyzed: {self.encryptedIsAnalyzed}\n\
                encryptedFormat: {self.encryptedFormat}\n\
                encryptedIsValid: {self.encryptedIsValid}\n")
        else:
            return NOT_CONFORM_TEXT
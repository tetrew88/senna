"""extra import"""
import json
import os
import platform
import time

"""core imports"""
from globalValues import SENNA_USER_FOLDER_NAME
from globalValues import STORAGE_KEY_EXTENSION
from globalValues import STORAGE_LOCK_EXTENSION
from globalValues import STORAGE_LOCK_INTERVAL
from globalValues import STORAGE_LOCK_TIMEOUT
from globalValues import STORAGE_READ_DURATION
from classes.storages.elementStorage import *
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.fileTools.encryptedFileTool import EncryptedFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

"""basic values"""
BASIC_DESCRIPTION = "instance of encrypted element storage"
BASIC_CLASS_DESCRIPTION = "class which keeps elements (domiciles, devices...) in an encrypted file"

class EncryptedElementStorage(ElementStorage):
    """
        class which keeps elements (domiciles, devices...) in an encrypted file

            the file is encrypted with its own key, written beside it: the secret key of the network can be changed without lose the elements
            several programs of the same computer can use the same file: only one changes it at the same time

            example:
                storage = EncryptedElementStorage(storageName="domiciles", storagePath=EncryptedElementStorage.get_storage_path("domiciles", "domiciles.sen"))
                storage.open()
                storage.save_element({"uuid": "...", "name": "Maison"})

            heritage:
                MainClass
                ElementStorage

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

                storageName: str
                storagePath: str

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

                storage informations:
                    storageName: name of the storage, written in its events, example: "domiciles" (str)
                    storagePath: path of the encrypted file, never written in an event (str)
                    storageIsOpen: allow to know if the storage was opened with its key (bool) (readonly)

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
                    get_storage_path: method used for get the path of a file of elements, in the folder .senna of the user (return: str)
                    lock_file: method used for forbid a file to the other programs, until it is closed (return: bool (False if another program uses it))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: EncryptedElementStorage)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: EncryptedElementStorage)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: EncryptedElementStorage)

                check methods:
                    check_storagePath_conformity: method used for check the storagePath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                opening methods:
                    open: method used for give the key of the file, the first time the folder and the key are created (return: bool (False if the key is missing or if the file can not be read with it))
                    load_key: method used for read the key of the file, or create it if there is no file yet (return: str ("" if the key is missing))

                methods written again by the daughters:
                    is_ready: method used for know if the elements can be read and written now (return: bool)
                    read_data: method used for read all the elements (return: dict ({"elements": list(dict)}, None if they can not be read))
                    try_read_data: method used by read_data for read the file once (return: dict ({"elements": list(dict)}, None if they can not be read))
                    write_data: method used for write all the elements: the previous file stays if the writing fails (return: bool)
                    get_data_version: method used for know if the elements changed since the last reading (return: str (None if the elements must be read again))
                    change_data: method used for read the data, change it and write it, without another change at the same time, even by another program (return: bool (False if nothing is written))
                    lock_storage: method used for wait the end of the change of another program, then forbid the others (return: file (None if another program is too long))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, storagePath: str = "", storageName: str = "", id: int = 0, readOnly: bool = True, classType: str = "EncryptedElementStorage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "EncryptedElementStorage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementStorage.__init__(self,
                                    storageName=storageName,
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

            if self.check_attribute_type_conformity(storagePath, str):
                self._storagePath = storagePath
                # value which only exists in the current program, never saved
                self._storageKey = ""
            else:
                raise TypeError("storagePath must be str")

        except Exception as error:
            raise error

    ###static methods###
    """place methods"""
    @staticmethod
    def get_storage_path(folderName: str, fileName: str):
        """
            method used for get the path of a file of elements, in the folder .senna of the user

                example:
                    "/home/tetrew/.senna/domiciles/domiciles.sen"

                return:
                    str
        """
        return os.path.join(os.path.expanduser("~"), SENNA_USER_FOLDER_NAME, folderName, fileName)

    """lock methods"""
    @staticmethod
    def lock_file(openedFile):
        """
            method used for forbid a file to the other programs, until it is closed

                return:
                    bool (False if another program uses it)
        """
        success = False

        try:
            if platform.system() == "Windows":
                import msvcrt

                openedFile.seek(0)
                msvcrt.locking(openedFile.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl

                fcntl.flock(openedFile, fcntl.LOCK_EX | fcntl.LOCK_NB)

            success = True
        except Exception as error:
            success = False

        return success

    ###Properties###
    @property
    def storagePath(self):
        return self._storagePath

    @storagePath.setter
    def storagePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._storagePath = value
                self.update_update_informations()
            else:
                raise TypeError("storagePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def storageIsOpen(self):
        return self._storageKey != ""

    @storageIsOpen.setter
    def storageIsOpen(self, value):
        raise PermissionError("readOnly attribute, see open")

    ###methods###
    """check methods"""
    def check_storagePath_conformity(self):
        """
            method used for check the storagePath attribute conformity

                return:
                    bool
        """
        storagePathIsConform = False

        if self.check_attribute_type_conformity(self.storagePath, str):
            storagePathIsConform = True

        return storagePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ElementStorage.check_attributes_conformity(self):
            if self.check_storagePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """opening methods"""
    def open(self, secretKey: str = None):
        """
            method used for give the key of the file, the first time the folder and the key are created
            (secretKey: None for the key written beside the file)

                return:
                    bool (False if the key is missing or if the file can not be read with it)
        """
        success = False
        self._storageKey = ""

        if self.storagePath != "":
            directory = os.path.dirname(self.storagePath)

            if directory != "" and FolderTool.folder_exists(directory) == False:
                FolderTool.create_folder(directory, createParents=True)

            if secretKey is None:
                secretKey = self.load_key()

            if EncryptionTool.check_secret_key_conformity(secretKey):
                self._storageKey = secretKey
                success = self.is_ready()

            if success == False:
                self._storageKey = ""

        return success

    def load_key(self):
        """
            method used for read the key of the file, or create it if there is no file yet

                return:
                    str ("" if the key is missing)
        """
        keyPath = os.path.splitext(self.storagePath)[0] + STORAGE_KEY_EXTENSION
        lockFile = self.lock_storage()

        # two programs started at the same time do not create two keys
        if lockFile is not None:
            try:
                # never a new key for elements which exist: they would look lost
                if FolderTool.path_exists(keyPath) == False and FolderTool.path_exists(self.storagePath) == False:
                    SecretKeyTool.save_secret_key(SecretKeyTool.create_secret_key(), keyPath)
            finally:
                lockFile.close()

        return SecretKeyTool.read_secret_key(keyPath)

    """methods written again by the daughters"""
    def is_ready(self):
        """
            method used for know if the elements can be read and written now

                return:
                    bool
        """
        return self.read_data() is not None

    def read_data(self):
        """
            method used for read all the elements

                return:
                    dict ({"elements": list(dict)}, None if they can not be read)
        """
        data = None

        if self._storageKey != "":
            # several tries: Windows refuses to read a file during its replacement by another program
            limit = time.monotonic() + STORAGE_READ_DURATION

            while data is None and time.monotonic() < limit:
                data = self.try_read_data()

                if data is None:
                    time.sleep(STORAGE_LOCK_INTERVAL)

        return data

    def try_read_data(self):
        """
            method used by read_data for read the file once

                return:
                    dict ({"elements": list(dict)}, None if they can not be read)
        """
        data = None

        if FolderTool.path_exists(self.storagePath) == False:
            data = {"elements": []}
        else:
            try:
                content = EncryptedFileTool.read_encrypted_file(self.storagePath, self._storageKey)
                readData = json.loads(content.decode(BYTES_ENCODING))

                if isinstance(readData["elements"], list) and all(self.check_element_conformity(element) for element in readData["elements"]):
                    data = readData
            except Exception as error:
                data = None

        return data

    def write_data(self, data: dict):
        """
            method used for write all the elements: the previous file stays if the writing fails

                return:
                    bool
        """
        success = False

        if self._storageKey != "":
            content = None

            try:
                content = json.dumps(data).encode(BYTES_ENCODING)
            except Exception as error:
                content = None

            if content is not None:
                # several tries: Windows refuses to replace a file during its reading by another program
                limit = time.monotonic() + STORAGE_READ_DURATION

                while success == False and time.monotonic() < limit:
                    success = EncryptedFileTool.write_encrypted_file(self.storagePath, content, self._storageKey)

                    if success == False:
                        time.sleep(STORAGE_LOCK_INTERVAL)

            if success:
                # the content is already encrypted: a system without permissions does not prevent the use of the elements
                SecretKeyTool.protect_secret_key_file(self.storagePath)

        return success

    def get_data_version(self):
        """
            method used for know if the elements changed since the last reading, without reading them again
            (each change, even by another program, replaces the file: its informations change)

                return:
                    str (None if the file does not exist or can not be looked at: the elements must be read again)
        """
        version = None

        try:
            informations = os.stat(self.storagePath)
            version = f"{informations.st_mtime_ns}-{informations.st_size}-{informations.st_ino}"
        except OSError as error:
            version = None

        return version

    def change_data(self, method, *values):
        """
            method used for read the data, change it and write it, without another change at the same time, even by another program
            (method: it receives the data then the values, and returns True if the data must be written)

                return:
                    bool (False if nothing is written)
        """
        success = False

        with self._storageLock:
            lockFile = self.lock_storage()

            if lockFile is not None:
                try:
                    success = ElementStorage.change_data(self, method, *values)
                finally:
                    # the system forgets the lock with its file, also if the program crashes
                    lockFile.close()

        return success

    def lock_storage(self):
        """
            method used for wait the end of the change of another program, then forbid the others

                return:
                    file (None if another program is too long)
        """
        lockFile = None
        limit = time.monotonic() + STORAGE_LOCK_TIMEOUT

        try:
            openedFile = open(self.storagePath + STORAGE_LOCK_EXTENSION, "a+b")

            while lockFile is None and time.monotonic() < limit:
                if EncryptedElementStorage.lock_file(openedFile):
                    lockFile = openedFile
                else:
                    time.sleep(STORAGE_LOCK_INTERVAL)

            if lockFile is None:
                openedFile.close()
        except Exception as error:
            lockFile = None

        return lockFile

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
                for key in updateData.keys():
                    if key == "storagePath":
                        self.storagePath = updateData[key]
                        success = True

                # the mother updates its own attributes
                if ElementStorage.update(self, updateData):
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
            superData = ElementStorage.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'storagePath': self.storagePath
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
                    self.storagePath = data['storagePath']

                    if ElementStorage.from_dict(self, data):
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
            return (f"{ElementStorage.__str__(self)}\
                storagePath: {self.storagePath}\n")
        else:
            return NOT_CONFORM_TEXT
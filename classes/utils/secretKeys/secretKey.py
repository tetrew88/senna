"""core imports"""
from classes.mainClass import *
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

"""basic values"""
BASIC_DESCRIPTION = "instance of secret key"
BASIC_CLASS_DESCRIPTION = "class which keeps in memory the secret key shared by the programs, and describes it without show it"

class SecretKey(MainClass):
    """
        class which keeps in memory the secret key shared by the programs, and describes it without show it

            the value of the key is only given by secretKeyValue:
                it is never in to_dict, to_json, to_bytes, in the text of the class, in an event or in an error
                so a class saved then loaded again knows its fingerprint, but not its value: secretKeyIsLoaded is False

            difference with SecretKeyFile and SecretKeyTool:
                SecretKey: the key itself, in the memory of the program
                SecretKeyFile: the file of the disk which contains the key
                SecretKeyTool: the actions (create, read, save, protect...), it keeps nothing

            example:
                secretKey = SecretKeyFile(filePath=SecretKeyTool.get_secret_key_file_path()).read_secret_key()

                if secretKey is not False:
                    server.start(secretKey.secretKeyValue)
                    print(secretKey.secretKeyFingerprint)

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

                secretKeyValue: str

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

                secret key informations:
                    secretKeyValue: value of the key, "" if it is not known by this instance, never write it in a log or in an event (str)
                    secretKeyFingerprint: short code which allows to recognize the key without show it, "" if the key is not conform (str) (readonly)
                    secretKeyIsValid: allow to know if the value can be used for encrypt and sign: 32 characters or more (bool) (readonly)
                    secretKeyIsLoaded: allow to know if the value is known by this instance, it is not in to_dict (bool) (readonly)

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
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, without the value of the key, written in MainClass (return: SecretKey)
                    __init_from_json__: method used for initialize the class from json value, without the value of the key, written in MainClass (return: SecretKey)
                    __init_from_bytes__: method used for initialize the class from bytes value, without the value of the key, written in MainClass (return: SecretKey)

                check methods:
                    check_secretKeyValue_conformity: method used for check the conformity of the secretKeyValue attribute (return: bool)
                    check_secretKeyFingerprint_conformity: method used for check the conformity of the secretKeyFingerprint attribute (return: bool)
                    check_secretKeyIsValid_conformity: method used for check the conformity of the secretKeyIsValid attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                key methods:
                    set_secret_key_value: method used for set the value of the key, its fingerprint and its validity
                    create_secret_key: method used for replace the value by a new secret key (return: bool (False if the class is locked))
                    is_same_secret_key: method used for know if two instances describe the same key, even if their values are not loaded (return: bool)

                restore methods:
                    restore_informations: method used for restore the fingerprint and the validity of the key, called by __init_from_dict__ (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict, without the value of the key (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class, without the value of the key (return: str (NOT_CONFORM_TEXT if the class is not conform))
                    clone: method used for clone the class, with the value of the key (return: class instance (False if the class is not conform))
    """

    def __init__(self, secretKeyValue: str = "", id: int = 0, readOnly: bool = True, classType: str = "SecretKey", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SecretKey", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(secretKeyValue, str):
                self.set_secret_key_value(secretKeyValue)
            else:
                raise TypeError("secretKeyValue must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the value of the key is never saved: restore_informations sets the fingerprint and the validity saved)

                return:
                    list(str)
        """
        return ["secretKeyValue"]

    ###Properties###
    @property
    def secretKeyValue(self):
        return self._secretKeyValue

    @secretKeyValue.setter
    def secretKeyValue(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self.set_secret_key_value(value)
                self.update_update_informations()
            else:
                raise TypeError("secretKeyValue must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def secretKeyFingerprint(self):
        return self._secretKeyFingerprint

    @secretKeyFingerprint.setter
    def secretKeyFingerprint(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def secretKeyIsValid(self):
        return self._secretKeyIsValid

    @secretKeyIsValid.setter
    def secretKeyIsValid(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def secretKeyIsLoaded(self):
        return self.secretKeyValue != ""

    @secretKeyIsLoaded.setter
    def secretKeyIsLoaded(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_secretKeyValue_conformity(self):
        """
            method used for check the secretKeyValue attribute conformity

                return:
                    bool
        """
        secretKeyValueIsConform = False

        if self.check_attribute_type_conformity(self.secretKeyValue, str):
            secretKeyValueIsConform = True

        return secretKeyValueIsConform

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

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_secretKeyValue_conformity() and self.check_secretKeyFingerprint_conformity()
                    and self.check_secretKeyIsValid_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """key methods"""
    def set_secret_key_value(self, value: str):
        """
            method used for set the value of the key, and the informations which come from it
            (used by the class: from outside, use secretKeyValue, which respects readOnly)
        """
        self._secretKeyValue = value
        self._secretKeyFingerprint = SecretKeyTool.get_secret_key_fingerprint(value)
        self._secretKeyIsValid = SecretKeyTool.check_secret_key_conformity(value)

    def create_secret_key(self):
        """
            method used for replace the value by a new secret key, it is only in memory: see write_secret_key of SecretKeyFile
            (the data encrypted with the old key can not be read with the new one)

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.secretKeyValue = SecretKeyTool.create_secret_key()
            success = True

        return success

    def is_same_secret_key(self, other):
        """
            method used for know if two instances describe the same key, with their fingerprints
            (the values are not needed: a program can compare its key with the one of another computer, received without its value)

                example:
                    secretKey.is_same_secret_key(SecretKey.__init_from_dict__(receivedData))

                return:
                    bool (False if one of the keys is not valid)
        """
        isSame = False

        if self.check_attribute_type_conformity(other, SecretKey):
            if self.secretKeyFingerprint != "" and self.secretKeyFingerprint == other.secretKeyFingerprint:
                isSame = True

        return isSame

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the fingerprint and the validity of the key, called by __init_from_dict__ after the creation of the class
            (the value of the instance is only kept if it is the key described by the data)

                return:
                    bool
        """
        if self.check_attribute_type_conformity(data["secretKeyFingerprint"], str) == False:
            raise TypeError("secretKeyFingerprint must be str")

        if self.check_attribute_type_conformity(data["secretKeyIsValid"], bool) == False:
            raise TypeError("secretKeyIsValid must be bool")

        # another key: the value does not match the new informations anymore
        if data["secretKeyFingerprint"] == "" or data["secretKeyFingerprint"] != self.secretKeyFingerprint:
            self._secretKeyValue = ""

        self._secretKeyFingerprint = data["secretKeyFingerprint"]
        self._secretKeyIsValid = data["secretKeyIsValid"]

        return True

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
                if "secretKeyValue" in updateData.keys():
                    self.secretKeyValue = updateData["secretKeyValue"]
                    success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the value of the key is never given: a dict is often written in a file, in a log or sent on the network)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'secretKeyFingerprint': self.secretKeyFingerprint,
                    'secretKeyIsValid': self.secretKeyIsValid
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad
            (the value of the key is not in the data: it is only kept if the data describe the same key)

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.restore_informations(data)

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
            (the value of the key is never written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                secretKeyFingerprint: {self.secretKeyFingerprint}\n\
                secretKeyIsValid: {self.secretKeyIsValid}\n\
                secretKeyIsLoaded: {self.secretKeyIsLoaded}\n")
        else:
            return NOT_CONFORM_TEXT

    def clone(self, readOnly: bool = None):
        """
            method used for clone the class: same content, new uuid and new datetimes
            (the value of the key is not in to_dict: it is copied here)

                return:
                    class instance (False if the class is not conform)
        """
        clone = MainClass.clone(self, readOnly)

        if self.check_attribute_type_conformity(clone, SecretKey):
            clone._secretKeyValue = self.secretKeyValue

        return clone

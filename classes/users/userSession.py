"""extra import"""
import hashlib
import secrets

"""core imports"""
from globalValues import MAX_USER_ADDRESS_LENGTH
from globalValues import MAX_USER_TOKEN_LENGTH
from globalValues import USER_SESSION_TOKEN_SIZE
from classes.users.user import User
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user session"
BASIC_CLASS_DESCRIPTION = "class which describes the connection of a user to a program, from its login to its logout"

class UserSession(MainClass):
    """
        class which describes the connection of a user to a program, from its login to its logout

            the session has a token: a long random text given only to the program of the user, it replaces the password after the login
                it is never in to_dict, to_json, to_bytes, in the text of the class, in an event or in an error
                only its fingerprint is saved: somebody who reads the saved sessions can not use them

            the end of the session is given by timeToLive (see isExpired)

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

                userSessionToken: str
                userName: str
                userCategories: list
                userAddress: str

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

                user session informations:
                    userSessionToken: secret text of the session, "" if it is not known by this instance (str)
                    userName: name of the connected user (str)
                    userCategories: category of the user at the last check, then its mothers: the user has the rights of all of them (list)
                    userAddress: where the user is connected, "" for the screen of this computer (str)
                    userSessionFingerprint: fingerprint of the token, it allows to recognize the session without show the token (str) (readonly)
                    userCategory: category of the user, "" if it is not known (str) (readonly)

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
                    check_token_conformity: method used for check if a text can be a token (an empty token is allowed: it is not known) (return: bool)
                    check_address_conformity: method used for check if a text can be the address of a user (return: bool)
                    check_categories_conformity: method used for check the categories of a user (None: not known) (return: bool)
                    create_session_token: method used for create a new token (return: str)
                    get_token_fingerprint: method used for get the fingerprint of a token (return: str ("" if the token is empty or not conform))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserSession)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserSession)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserSession)

                check methods:
                    check_userSessionToken_conformity: method used for check the conformity of the userSessionToken attribute (return: bool)
                    check_userName_conformity: method used for check the conformity of the userName attribute (return: bool)
                    check_userCategories_conformity: method used for check the conformity of the userCategories attribute (return: bool)
                    check_userAddress_conformity: method used for check the conformity of the userAddress attribute (return: bool)
                    check_userSessionFingerprint_conformity: method used for check the conformity of the userSessionFingerprint attribute (return: bool)
                    check_userCategory_conformity: method used for check the conformity of the userCategory attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                session methods:
                    set_session_token: method used for set the token and its fingerprint (return: None)
                    has_category: method used for know if the connected user has the rights of a category (return: bool (False if the session is expired))

                restore methods:
                    restore_informations: method used for restore the fingerprint of the token, called by __init_from_dict__ and from_dict (return: bool)

                clone methods:
                    clone: method used for clone the class, with the token (return: class instance (False if the class is not conform))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, userSessionToken: str = "", userName: str = "", userCategories: list = None, userAddress: str = "", id: int = 0, readOnly: bool = True, classType: str = "UserSession", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserSession", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if UserSession.check_token_conformity(userSessionToken):
                if User.check_name_conformity(userName):
                    if UserSession.check_categories_conformity(userCategories):
                        if UserSession.check_address_conformity(userAddress):
                            self.set_session_token(userSessionToken)
                            self._userName = userName
                            self._userCategories = list(userCategories or [])
                            self._userAddress = userAddress
                        else:
                            raise TypeError("userAddress must be a str of MAX_USER_ADDRESS_LENGTH characters or less")
                    else:
                        raise TypeError("userCategories must be list of str")
                else:
                    raise TypeError("userName must be a printable str of 1 to MAX_USER_NAME_LENGTH characters, or empty")
            else:
                raise TypeError("userSessionToken must be a str of MAX_USER_TOKEN_LENGTH characters or less")

        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_token_conformity(sessionToken: str):
        """
            method used for check if a text can be a token (an empty token is allowed: it is not known)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(sessionToken, str) and len(sessionToken) <= MAX_USER_TOKEN_LENGTH

    @staticmethod
    def check_address_conformity(address: str):
        """
            method used for check if a text can be the address of a user

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(address, str) and len(address) <= MAX_USER_ADDRESS_LENGTH

    @staticmethod
    def check_categories_conformity(categories: list):
        """
            method used for check the categories of a user (None: not known)

                return:
                    bool
        """
        return categories is None or (MainClass.check_attribute_type_conformity(categories, list) and all(MainClass.check_attribute_type_conformity(category, str) for category in categories))

    """token methods"""
    @staticmethod
    def create_session_token():
        """
            method used for create a new token

                return:
                    str
        """
        return secrets.token_urlsafe(USER_SESSION_TOKEN_SIZE)

    @staticmethod
    def get_token_fingerprint(sessionToken: str):
        """
            method used for get the fingerprint of a token
            (a token is long and random: this fingerprint does not need to be slow, unlike the one of a password)

                return:
                    str ("" if the token is empty or not conform)
        """
        fingerprint = ""

        if UserSession.check_token_conformity(sessionToken) and sessionToken != "":
            fingerprint = hashlib.sha256(sessionToken.encode(BYTES_ENCODING, "surrogatepass")).hexdigest()

        return fingerprint

    """init methods"""
    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the token is never saved)

                return:
                    list(str)
        """
        return ["userSessionToken"]

    ###Properties###
    @property
    def userSessionToken(self):
        return self._userSessionToken

    @userSessionToken.setter
    def userSessionToken(self, value):
        if self.readOnly == False:
            if UserSession.check_token_conformity(value):
                self.set_session_token(value)
                self.update_update_informations()
            else:
                raise TypeError("userSessionToken must be a str of MAX_USER_TOKEN_LENGTH characters or less")
        else:
            raise PermissionError("readOnly class")

    @property
    def userName(self):
        return self._userName

    @userName.setter
    def userName(self, value):
        if self.readOnly == False:
            if User.check_name_conformity(value):
                self._userName = value
                self.update_update_informations()
            else:
                raise TypeError("userName must be a printable str of 1 to MAX_USER_NAME_LENGTH characters, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def userCategories(self):
        return self._userCategories

    @userCategories.setter
    def userCategories(self, value):
        if self.readOnly == False:
            if UserSession.check_categories_conformity(value):
                self._userCategories = list(value)
                self.update_update_informations()
            else:
                raise TypeError("userCategories must be list of str")
        else:
            raise PermissionError("readOnly class")

    @property
    def userAddress(self):
        return self._userAddress

    @userAddress.setter
    def userAddress(self, value):
        if self.readOnly == False:
            if UserSession.check_address_conformity(value):
                self._userAddress = value
                self.update_update_informations()
            else:
                raise TypeError("userAddress must be a str of MAX_USER_ADDRESS_LENGTH characters or less")
        else:
            raise PermissionError("readOnly class")

    @property
    def userSessionFingerprint(self):
        return self._userSessionFingerprint

    @userSessionFingerprint.setter
    def userSessionFingerprint(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def userCategory(self):
        return (self.userCategories + [""])[0]

    @userCategory.setter
    def userCategory(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_userSessionToken_conformity(self):
        """
            method used for check the userSessionToken attribute conformity

                return:
                    bool
        """
        userSessionTokenIsConform = False

        if UserSession.check_token_conformity(self.userSessionToken):
            userSessionTokenIsConform = True

        return userSessionTokenIsConform

    def check_userName_conformity(self):
        """
            method used for check the userName attribute conformity

                return:
                    bool
        """
        userNameIsConform = False

        if User.check_name_conformity(self.userName):
            userNameIsConform = True

        return userNameIsConform

    def check_userCategories_conformity(self):
        """
            method used for check the userCategories attribute conformity

                return:
                    bool
        """
        userCategoriesIsConform = False

        if UserSession.check_categories_conformity(self.userCategories):
            userCategoriesIsConform = True

        return userCategoriesIsConform

    def check_userAddress_conformity(self):
        """
            method used for check the userAddress attribute conformity

                return:
                    bool
        """
        userAddressIsConform = False

        if UserSession.check_address_conformity(self.userAddress):
            userAddressIsConform = True

        return userAddressIsConform

    def check_userSessionFingerprint_conformity(self):
        """
            method used for check the userSessionFingerprint attribute conformity

                return:
                    bool
        """
        userSessionFingerprintIsConform = False

        if self.check_attribute_type_conformity(self.userSessionFingerprint, str):
            userSessionFingerprintIsConform = True

        return userSessionFingerprintIsConform

    def check_userCategory_conformity(self):
        """
            method used for check the userCategory attribute conformity

                return:
                    bool
        """
        userCategoryIsConform = False

        if self.check_attribute_type_conformity(self.userCategory, str):
            userCategoryIsConform = True

        return userCategoryIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_userSessionToken_conformity()
                    and self.check_userName_conformity()
                    and self.check_userCategories_conformity()
                    and self.check_userAddress_conformity()
                    and self.check_userSessionFingerprint_conformity()
                    and self.check_userCategory_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """session methods"""
    def set_session_token(self, value: str):
        """
            method used for set the token and its fingerprint
        """
        self._userSessionToken = value
        self._userSessionFingerprint = UserSession.get_token_fingerprint(value)

    def has_category(self, category: str):
        """
            method used for know if the connected user has the rights of a category

                return:
                    bool (False if the session is expired)
        """
        return self.isExpired == False and category in self.userCategories

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the fingerprint of the token, called by __init_from_dict__ and from_dict

                return:
                    bool
        """
        if self.check_attribute_type_conformity(data["userSessionFingerprint"], str) == False:
            raise TypeError("userSessionFingerprint must be str")

        # the token of another session must not be kept
        if data["userSessionFingerprint"] != self.userSessionFingerprint:
            self._userSessionToken = ""

        self._userSessionFingerprint = data["userSessionFingerprint"]

        return True

    """clone methods"""
    def clone(self, readOnly: bool = None):
        """
            method used for clone the class, with the token

                return:
                    class instance (False if the class is not conform)
        """
        clone = MainClass.clone(self, readOnly)

        if self.check_attribute_type_conformity(clone, UserSession):
            clone._userSessionToken = self.userSessionToken

        return clone

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                if "userSessionToken" in updateData.keys():
                    self.userSessionToken = updateData["userSessionToken"]
                    success = True

                if "userName" in updateData.keys():
                    self.userName = updateData["userName"]
                    success = True

                if "userCategories" in updateData.keys():
                    self.userCategories = updateData["userCategories"]
                    success = True

                if "userAddress" in updateData.keys():
                    self.userAddress = updateData["userAddress"]
                    success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'userName': self.userName,
                    'userCategories': self.userCategories,
                    'userAddress': self.userAddress,
                    'userSessionFingerprint': self.userSessionFingerprint
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.userName = data['userName']
                    self.userCategories = data['userCategories']
                    self.userAddress = data['userAddress']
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
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                userName: {self.userName}\n\
                userCategories: {self.userCategories}\n\
                userAddress: {self.userAddress}\n\
                userSessionFingerprint: {self.userSessionFingerprint}\n")
        else:
            return NOT_CONFORM_TEXT

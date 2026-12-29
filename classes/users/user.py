"""extra import"""
import unicodedata

"""core imports"""
from globalValues import MAX_USER_NAME_LENGTH
from classes.tools.passwordTools.passwordTool import PasswordTool
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user"
BASIC_CLASS_DESCRIPTION = "class which describes the account of a user, without its password"

class User(MainClass):
    """
        class which describes the account of a user, without its password

            the same account is used by all the programs of the project

            the password is never known: only its fingerprint is (see PasswordTool)
                it is never in to_dict, to_json, to_bytes, in the text of the class, in an event or in an error
                only get_saved_data gives it, for the class which saves the accounts (see UserStorage)

            the category of a user is its class, it has all the rights of its mothers:
                User: rights common to all the users: looks at the home page and uses the widgets
                    Invited(User): guest
                    SuperUser(User): person who lives in the house: starts and stops the applications, chooses the widgets
                        Admin(SuperUser): adds applications and mods, manages the accounts

            a mod can add its own category: a daughter of one of these classes, registered in the ClassRegistry

            an account with isActive False can not login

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

                userName: str
                userPasswordHash: str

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

                user informations:
                    userName: name of the account, "" if it is not chosen (str)
                    userCategory: category of the user: name of its class (str) (readonly)
                    userCategories: category of the user, then its mothers: the user has the rights of all of them (list(str)) (readonly)
                    userPasswordHash: fingerprint of the password, "" if it is not known by this instance (str)
                    userHasPassword: allow to know if the fingerprint of the password is known by this instance (bool) (readonly)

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
                    check_name_conformity: method used for check if a text can be the name of an account (an empty name is allowed: it is not chosen yet) (return: bool)
                    check_hash_conformity: method used for check if a text can be the fingerprint of the password of an account (return: bool)
                    get_name_key: method used for compare two names: "Tetrew" and "tetrew" are the same account (return: str ("" if the name is not conform))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: User)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: User)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: User)

                check methods:
                    check_userName_conformity: method used for check the conformity of the userName attribute (return: bool)
                    check_userCategory_conformity: method used for check the conformity of the userCategory attribute (return: bool)
                    check_userCategories_conformity: method used for check the conformity of the userCategories attribute (return: bool)
                    check_userPasswordHash_conformity: method used for check the conformity of the userPasswordHash attribute (return: bool)
                    check_userHasPassword_conformity: method used for check the conformity of the userHasPassword attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                rights methods:
                    has_category: method used for know if the user has the rights of a category (return: bool (False if the account is disabled))
                    change_category: method used for create the same account in another category: same name, same password (return: instance of userClass (False if it is not a class of user))

                password methods:
                    set_password: method used for choose the password of the user: only its fingerprint is kept (return: bool (False if the class is locked or if the password is not conform))
                    check_password: method used for check the password of the user (return: bool)

                save methods:
                    get_saved_data: method used by the class which saves the accounts: the data of to_dict, with the fingerprint of the password (return: dict ({} if the class is not conform))
                    set_saved_data: method used by the class which saves the accounts: take back the fingerprint of the password, after __init_from_dict__ (return: bool (False if the data is not conform))

                clone methods:
                    clone: method used for clone the class, with the fingerprint of the password (return: class instance (False if the class is not conform))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, userName: str = "", userPasswordHash: str = "", id: int = 0, readOnly: bool = True, classType: str = "User", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "User", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if User.check_name_conformity(userName):
                if User.check_hash_conformity(userPasswordHash):
                    self._userName = userName
                    self._userPasswordHash = userPasswordHash
                else:
                    raise TypeError("userPasswordHash must be a fingerprint of PasswordTool, or empty")
            else:
                raise TypeError("userName must be a printable str of 1 to MAX_USER_NAME_LENGTH characters, or empty")

        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_name_conformity(name: str):
        """
            method used for check if a text can be the name of an account (an empty name is allowed: it is not chosen yet)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str) and len(name) <= MAX_USER_NAME_LENGTH:
            nameIsConform = name == "" or (name.isprintable() and name.strip() == name)

        return nameIsConform

    @staticmethod
    def check_hash_conformity(passwordHash: str):
        """
            method used for check if a text can be the fingerprint of the password of an account

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(passwordHash, str) and (passwordHash == "" or PasswordTool.check_password_hash_conformity(passwordHash))

    """name methods"""
    @staticmethod
    def get_name_key(name: str):
        """
            method used for compare two names: "Tetrew" and "tetrew" are the same account

                return:
                    str ("" if the name is not conform)
        """
        key = ""

        if User.check_name_conformity(name):
            key = unicodedata.normalize("NFKC", unicodedata.normalize("NFKC", name).casefold())

        return key

    """init methods"""
    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the fingerprint of the password is never in to_dict)

                return:
                    list(str)
        """
        return ["userPasswordHash"]

    ###Properties###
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
    def userPasswordHash(self):
        return self._userPasswordHash

    @userPasswordHash.setter
    def userPasswordHash(self, value):
        if self.readOnly == False:
            if User.check_hash_conformity(value):
                self._userPasswordHash = value
                self.update_update_informations()
            else:
                raise TypeError("userPasswordHash must be a fingerprint of PasswordTool, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def userCategory(self):
        return self.userCategories[0]

    @userCategory.setter
    def userCategory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def userCategories(self):
        return [userClass.__name__ for userClass in type(self).__mro__ if issubclass(userClass, User)]

    @userCategories.setter
    def userCategories(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def userHasPassword(self):
        return self.userPasswordHash != ""

    @userHasPassword.setter
    def userHasPassword(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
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

    def check_userPasswordHash_conformity(self):
        """
            method used for check the userPasswordHash attribute conformity

                return:
                    bool
        """
        userPasswordHashIsConform = False

        if User.check_hash_conformity(self.userPasswordHash):
            userPasswordHashIsConform = True

        return userPasswordHashIsConform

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

    def check_userCategories_conformity(self):
        """
            method used for check the userCategories attribute conformity

                return:
                    bool
        """
        userCategoriesIsConform = False

        if self.check_attribute_type_conformity(self.userCategories, list):
            userCategoriesIsConform = True

        return userCategoriesIsConform

    def check_userHasPassword_conformity(self):
        """
            method used for check the userHasPassword attribute conformity

                return:
                    bool
        """
        userHasPasswordIsConform = False

        if self.check_attribute_type_conformity(self.userHasPassword, bool):
            userHasPasswordIsConform = True

        return userHasPasswordIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_userName_conformity()
                    and self.check_userPasswordHash_conformity()
                    and self.check_userCategory_conformity()
                    and self.check_userCategories_conformity()
                    and self.check_userHasPassword_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """rights methods"""
    def has_category(self, category: str):
        """
            method used for know if the user has the rights of a category

                example:
                    user.has_category("SuperUser")   # True for a SuperUser and for an Admin

                return:
                    bool (False if the account is disabled)
        """
        return self.isActive and category in self.userCategories

    def change_category(self, userClass: type):
        """
            method used for create the same account in another category: same name, same password

                return:
                    instance of userClass (False if it is not a class of user)
        """
        newUser = False

        try:
            if issubclass(userClass, User):
                newUser = userClass(userName=self.userName, userPasswordHash=self.userPasswordHash, id=self.id, readOnly=self.readOnly, extraData=self.extraData, isActive=self.isActive, tags=self.tags, sourceName=self.sourceName, priority=self.priority)
        except Exception as error:
            newUser = False

        return newUser

    """password methods"""
    def set_password(self, password: str):
        """
            method used for choose the password of the user: only its fingerprint is kept

                return:
                    bool (False if the class is locked or if the password is not conform)
        """
        success = False

        if self.readOnly == False:
            passwordHash = PasswordTool.create_password_hash(password)

            if passwordHash != "":
                self.userPasswordHash = passwordHash
                success = True

        return success

    def check_password(self, password: str):
        """
            method used for check the password of the user

                return:
                    bool
        """
        return PasswordTool.check_password(password, self.userPasswordHash)

    """save methods"""
    def get_saved_data(self):
        """
            method used by the class which saves the accounts: the data of to_dict, with the fingerprint of the password

                return:
                    dict ({} if the class is not conform)
        """
        data = self.to_dict()

        if data != {}:
            data["userPasswordHash"] = self.userPasswordHash

        return data

    def set_saved_data(self, data: dict):
        """
            method used by the class which saves the accounts: take back the fingerprint of the password, after __init_from_dict__

                return:
                    bool (False if the data is not conform)
        """
        success = False

        if self.check_attribute_type_conformity(data, dict) and self.userName != "" and User.check_hash_conformity(data.get("userPasswordHash")):
            self._userPasswordHash = data["userPasswordHash"]
            success = True

        return success

    """clone methods"""
    def clone(self, readOnly: bool = None):
        """
            method used for clone the class, with the fingerprint of the password

                return:
                    class instance (False if the class is not conform)
        """
        clone = MainClass.clone(self, readOnly)

        if self.check_attribute_type_conformity(clone, User):
            clone._userPasswordHash = self.userPasswordHash

        return clone

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                if "userName" in updateData.keys():
                    self.userName = updateData["userName"]
                    success = True

                if "userPasswordHash" in updateData.keys():
                    self.userPasswordHash = updateData["userPasswordHash"]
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
                    'userCategory': self.userCategory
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
                userCategory: {self.userCategory}\n")
        else:
            return NOT_CONFORM_TEXT

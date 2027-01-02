"""core imports"""
from globalValues import UNKNOWN_AGE
from globalValues import USER_RIGHT_ALLOWED
from globalValues import USER_RIGHT_DEFAULT
from globalValues import USER_RIGHT_REFUSED
from classes.tools.passwordTools.passwordTool import PasswordTool
from classes.tools.userTools.userTool import UserTool
from classes.users.userRight import UserRight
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

            what a category can do by default is in USER_RIGHTS of globalValues, and an administrator can change a right for one person:
                userAllowedRights and userRefusedRights only keep these changes, UserRightManager gives the answer (see its check_right)

            a mod can add its own category: a daughter of one of these classes, registered in the ClassRegistry

            an account can be linked to a person with userPersonUuid: its age, its family and its preferences are there, see Person
                userAge is calculated by UserManager with this person: it is never saved with the account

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
                userPinHash: str
                userAllowedRights: list
                userRefusedRights: list
                userPersonUuid: str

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
                    userPinHash: fingerprint of the PIN code, "" if it is not known by this instance (str)
                    userAllowedRights: names of the rights given to this person, which its category does not have (list(str))
                    userRefusedRights: names of the rights taken from this person, which its category has (list(str))
                    userPersonUuid: uuid of the person who uses this account, "" if it is not linked (str)
                    userAge: age of this person, -1 if it is not known by this instance (int) (readonly)
                    userHasPassword: allow to know if the fingerprint of the password is known by this instance (bool) (readonly)
                    userHasPin: allow to know if the fingerprint of the PIN code is known by this instance (bool) (readonly)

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
                    check_hash_conformity: method used for check if a text can be the fingerprint of the password of an account (return: bool)
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: User)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: User)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: User)

                check methods:
                    check_userName_conformity: method used for check the conformity of the userName attribute (return: bool)
                    check_userCategory_conformity: method used for check the conformity of the userCategory attribute (return: bool)
                    check_userCategories_conformity: method used for check the conformity of the userCategories attribute (return: bool)
                    check_userPasswordHash_conformity: method used for check the conformity of the userPasswordHash attribute (return: bool)
                    check_userPinHash_conformity: method used for check the conformity of the userPinHash attribute (return: bool)
                    check_userAllowedRights_conformity: method used for check the conformity of the userAllowedRights attribute (return: bool)
                    check_userRefusedRights_conformity: method used for check the conformity of the userRefusedRights attribute (return: bool)
                    check_userPersonUuid_conformity: method used for check the conformity of the userPersonUuid attribute (return: bool)
                    check_userAge_conformity: method used for check the conformity of the userAge attribute (return: bool)
                    check_userHasPassword_conformity: method used for check the conformity of the userHasPassword attribute (return: bool)
                    check_userHasPin_conformity: method used for check the conformity of the userHasPin attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                rights methods:
                    has_category: method used for know if the user has the rights of a category (return: bool (False if the account is disabled))
                    set_right: method used for change a right for this person, or give back the one of its category (return: bool (False if the class is locked or if a value is not conform))
                    change_category: method used for create the same account in another category: same name, same password (return: instance of userClass (False if it is not a class of user))

                age methods:
                    set_user_age: method used by UserManager for write the age of the person linked to the account (return: bool)
                    is_old_enough: method used for know if the user has at least an age (return: bool (False if its age is not known, or if the account is disabled))

                password methods:
                    set_password: method used for choose the password of the user: only its fingerprint is kept (return: bool (False if the class is locked or if the password is not conform))
                    check_password: method used for check the password of the user (return: bool)

                pin methods:
                    set_pin: method used for choose the PIN code of the user, which gives back a locked session: only its fingerprint is kept (return: bool (False if the class is locked or if the PIN code is not conform))
                    check_pin: method used for check the PIN code of the user (return: bool)
                    remove_pin: method used for remove the PIN code of the user: only its password gives back a locked session (return: bool (False if the class is locked or if the user has no PIN code))

                save methods:
                    get_saved_data: method used by the class which saves the accounts: the data of to_dict, with the fingerprints of the password and of the PIN code (return: dict ({} if the class is not conform))
                    set_saved_data: method used by the class which saves the accounts: take back the fingerprints of the password and of the PIN code, after __init_from_dict__ (return: bool (False if the data is not conform))

                restore methods:
                    restore_informations: method used for restore the rights changed for this person and the link with the person, called by __init_from_dict__ (return: bool)

                clone methods:
                    clone: method used for clone the class, with the fingerprints of the password and of the PIN code (return: class instance (False if the class is not conform))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, userName: str = "", userPasswordHash: str = "", userPinHash: str = "", userAllowedRights: list = None, userRefusedRights: list = None, userPersonUuid: str = "", id: int = 0, readOnly: bool = True, classType: str = "User", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "User", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if UserTool.check_user_name_conformity(userName):
                if User.check_hash_conformity(userPasswordHash) and User.check_hash_conformity(userPinHash):
                    if userAllowedRights is None or UserRight.check_names_conformity(userAllowedRights):
                        if userRefusedRights is None or UserRight.check_names_conformity(userRefusedRights):
                            if UserTool.check_person_uuid_conformity(userPersonUuid):
                                self._userName = userName
                                self._userPasswordHash = userPasswordHash
                                self._userPinHash = userPinHash
                                self._userAllowedRights = list(userAllowedRights or [])
                                self._userRefusedRights = list(userRefusedRights or [])
                                self._userPersonUuid = userPersonUuid
                                # value only known by the current program, never saved
                                self._userAge = UNKNOWN_AGE
                            else:
                                raise TypeError("userPersonUuid must be the uuid of a person, or empty")
                        else:
                            raise TypeError("userRefusedRights must be a list of different names of rights")
                    else:
                        raise TypeError("userAllowedRights must be a list of different names of rights")
                else:
                    raise TypeError("userPasswordHash and userPinHash must be fingerprints of PasswordTool, or empty")
            else:
                raise TypeError("userName must be a printable str of 1 to MAX_USER_NAME_LENGTH characters, or empty")

        except Exception as error:
            raise error

    ###static methods###
    """check methods"""
    @staticmethod
    def check_hash_conformity(passwordHash: str):
        """
            method used for check if a text can be the fingerprint of the password of an account

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(passwordHash, str) and (passwordHash == "" or PasswordTool.check_password_hash_conformity(passwordHash))

    """init methods"""
    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the fingerprint of the password is never in to_dict, and an account saved before the rights does not have its two lists, before the persons it does not have its link: see restore_informations)

                return:
                    list(str)
        """
        return ["userPasswordHash", "userPinHash", "userAllowedRights", "userRefusedRights", "userPersonUuid"]

    ###Properties###
    @property
    def userName(self):
        return self._userName

    @userName.setter
    def userName(self, value):
        if self.readOnly == False:
            if UserTool.check_user_name_conformity(value):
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
    def userPinHash(self):
        return self._userPinHash

    @userPinHash.setter
    def userPinHash(self, value):
        if self.readOnly == False:
            if User.check_hash_conformity(value):
                self._userPinHash = value
                self.update_update_informations()
            else:
                raise TypeError("userPinHash must be a fingerprint of PasswordTool, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def userAllowedRights(self):
        # copy: only the setter and set_right change the list
        return self._userAllowedRights.copy()

    @userAllowedRights.setter
    def userAllowedRights(self, value):
        if self.readOnly == False:
            if UserRight.check_names_conformity(value):
                self._userAllowedRights = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("userAllowedRights must be a list of different names of rights")
        else:
            raise PermissionError("readOnly class")

    @property
    def userRefusedRights(self):
        # copy: only the setter and set_right change the list
        return self._userRefusedRights.copy()

    @userRefusedRights.setter
    def userRefusedRights(self, value):
        if self.readOnly == False:
            if UserRight.check_names_conformity(value):
                self._userRefusedRights = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("userRefusedRights must be a list of different names of rights")
        else:
            raise PermissionError("readOnly class")

    @property
    def userPersonUuid(self):
        return self._userPersonUuid

    @userPersonUuid.setter
    def userPersonUuid(self, value):
        if self.readOnly == False:
            if UserTool.check_person_uuid_conformity(value):
                self._userPersonUuid = value
                self.update_update_informations()
            else:
                raise TypeError("userPersonUuid must be the uuid of a person, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def userAge(self):
        return self._userAge

    @userAge.setter
    def userAge(self, value):
        raise PermissionError("readOnly attribute")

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

    @property
    def userHasPin(self):
        return self.userPinHash != ""

    @userHasPin.setter
    def userHasPin(self, value):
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

        if UserTool.check_user_name_conformity(self.userName):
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

    def check_userPinHash_conformity(self):
        """
            method used for check the userPinHash attribute conformity

                return:
                    bool
        """
        userPinHashIsConform = False

        if User.check_hash_conformity(self.userPinHash):
            userPinHashIsConform = True

        return userPinHashIsConform

    def check_userAllowedRights_conformity(self):
        """
            method used for check the userAllowedRights attribute conformity

                return:
                    bool
        """
        userAllowedRightsIsConform = False

        if UserRight.check_names_conformity(self._userAllowedRights):
            userAllowedRightsIsConform = True

        return userAllowedRightsIsConform

    def check_userRefusedRights_conformity(self):
        """
            method used for check the userRefusedRights attribute conformity

                return:
                    bool
        """
        userRefusedRightsIsConform = False

        if UserRight.check_names_conformity(self._userRefusedRights):
            userRefusedRightsIsConform = True

        return userRefusedRightsIsConform

    def check_userPersonUuid_conformity(self):
        """
            method used for check the userPersonUuid attribute conformity

                return:
                    bool
        """
        userPersonUuidIsConform = False

        if UserTool.check_person_uuid_conformity(self.userPersonUuid):
            userPersonUuidIsConform = True

        return userPersonUuidIsConform

    def check_userAge_conformity(self):
        """
            method used for check the userAge attribute conformity

                return:
                    bool
        """
        userAgeIsConform = False

        if UserTool.check_age_conformity(self.userAge):
            userAgeIsConform = True

        return userAgeIsConform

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

    def check_userHasPin_conformity(self):
        """
            method used for check the userHasPin attribute conformity

                return:
                    bool
        """
        userHasPinIsConform = False

        if self.check_attribute_type_conformity(self.userHasPin, bool):
            userHasPinIsConform = True

        return userHasPinIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_userName_conformity()
                    and self.check_userPasswordHash_conformity()
                    and self.check_userPinHash_conformity()
                    and self.check_userAllowedRights_conformity()
                    and self.check_userRefusedRights_conformity()
                    and self.check_userPersonUuid_conformity()
                    and self.check_userAge_conformity()
                    and self.check_userCategory_conformity()
                    and self.check_userCategories_conformity()
                    and self.check_userHasPassword_conformity()
                    and self.check_userHasPin_conformity()):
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

    def set_right(self, rightName: str, state: str):
        """
            method used for change a right for this person, or give back the one of its category
            (state: USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED or USER_RIGHT_DEFAULT)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and UserRight.check_name_conformity(rightName) and state in [USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED, USER_RIGHT_DEFAULT]:
            allowedRights = [name for name in self.userAllowedRights if name != rightName]
            refusedRights = [name for name in self.userRefusedRights if name != rightName]

            if state == USER_RIGHT_ALLOWED:
                allowedRights.append(rightName)
            elif state == USER_RIGHT_REFUSED:
                refusedRights.append(rightName)

            # too many changed rights: nothing changes
            if UserRight.check_names_conformity(allowedRights) and UserRight.check_names_conformity(refusedRights):
                self.userAllowedRights = allowedRights
                self.userRefusedRights = refusedRights
                success = True

        return success

    def change_category(self, userClass: type):
        """
            method used for create the same account in another category: same name, same password, same PIN code, same person, same rights changed for this person

                return:
                    instance of userClass (False if it is not a class of user)
        """
        newUser = False

        try:
            if issubclass(userClass, User):
                newUser = userClass(userName=self.userName, userPasswordHash=self.userPasswordHash, userPinHash=self.userPinHash, userAllowedRights=self.userAllowedRights, userRefusedRights=self.userRefusedRights, userPersonUuid=self.userPersonUuid, id=self.id, readOnly=self.readOnly, extraData=self.extraData, isActive=self.isActive, tags=self.tags, sourceName=self.sourceName, priority=self.priority)
                newUser._userAge = self.userAge
        except Exception as error:
            newUser = False

        return newUser

    """age methods"""
    def set_user_age(self, age: int):
        """
            method used by UserManager for write the age of the person linked to the account
            (the age is not an information of the account: it is never saved, and the account does not change)

                return:
                    bool
        """
        success = False

        if UserTool.check_age_conformity(age):
            self._userAge = age
            success = True

        return success

    def is_old_enough(self, minimumAge: int):
        """
            method used for know if the user has at least an age (example: a film)

                return:
                    bool (False if its age is not known, or if the account is disabled)
        """
        return self.isActive and self.userAge != UNKNOWN_AGE and self.userAge >= minimumAge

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

    """pin methods"""
    def set_pin(self, pin: str):
        """
            method used for choose the PIN code of the user, which gives back a locked session: only its fingerprint is kept

                return:
                    bool (False if the class is locked or if the PIN code is not conform)
        """
        success = False

        if self.readOnly == False:
            pinHash = PasswordTool.create_pin_hash(pin)

            if pinHash != "":
                self.userPinHash = pinHash
                success = True

        return success

    def check_pin(self, pin: str):
        """
            method used for check the PIN code of the user

                return:
                    bool
        """
        return PasswordTool.check_pin(pin, self.userPinHash)

    def remove_pin(self):
        """
            method used for remove the PIN code of the user: only its password gives back a locked session

                return:
                    bool (False if the class is locked or if the user has no PIN code)
        """
        success = False

        if self.readOnly == False and self.userHasPin:
            self.userPinHash = ""
            success = True

        return success

    """save methods"""
    def get_saved_data(self):
        """
            method used by the class which saves the accounts: the data of to_dict, with the fingerprints of the password and of the PIN code

                return:
                    dict ({} if the class is not conform)
        """
        data = self.to_dict()

        if data != {}:
            data["userPasswordHash"] = self.userPasswordHash
            data["userPinHash"] = self.userPinHash

        return data

    def set_saved_data(self, data: dict):
        """
            method used by the class which saves the accounts: take back the fingerprints of the password and of the PIN code, after __init_from_dict__

                return:
                    bool (False if the data is not conform)
        """
        success = False

        # saved before the PIN codes: the person has none
        if self.check_attribute_type_conformity(data, dict) and self.userName != "" and User.check_hash_conformity(data.get("userPasswordHash")) and User.check_hash_conformity(data.get("userPinHash", "")):
            self._userPasswordHash = data["userPasswordHash"]
            self._userPinHash = data.get("userPinHash", "")
            success = True

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the rights changed for this person and the link with the person, called by __init_from_dict__
            (saved before the rights: the person has the ones of its category)

                return:
                    bool
        """
        allowedRights = data.get("userAllowedRights", [])
        refusedRights = data.get("userRefusedRights", [])

        personUuid = data.get("userPersonUuid", "")

        if UserTool.check_person_uuid_conformity(personUuid) == False:
            raise TypeError("userPersonUuid must be the uuid of a person, or empty")

        if UserRight.check_names_conformity(allowedRights) == False or UserRight.check_names_conformity(refusedRights) == False:
            raise TypeError("userAllowedRights and userRefusedRights must be lists of different names of rights")

        self._userAllowedRights = allowedRights.copy()
        self._userRefusedRights = refusedRights.copy()
        self._userPersonUuid = personUuid

        return True

    """clone methods"""
    def clone(self, readOnly: bool = None):
        """
            method used for clone the class, with the fingerprints of the password and of the PIN code

                return:
                    class instance (False if the class is not conform)
        """
        clone = MainClass.clone(self, readOnly)

        if self.check_attribute_type_conformity(clone, User):
            clone._userPasswordHash = self.userPasswordHash
            clone._userPinHash = self.userPinHash
            clone._userAge = self.userAge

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

                if "userPinHash" in updateData.keys():
                    self.userPinHash = updateData["userPinHash"]
                    success = True

                if "userAllowedRights" in updateData.keys():
                    self.userAllowedRights = updateData["userAllowedRights"]
                    success = True

                if "userRefusedRights" in updateData.keys():
                    self.userRefusedRights = updateData["userRefusedRights"]
                    success = True

                if "userPersonUuid" in updateData.keys():
                    self.userPersonUuid = updateData["userPersonUuid"]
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
                    'userCategory': self.userCategory,
                    'userAllowedRights': self.userAllowedRights,
                    'userRefusedRights': self.userRefusedRights,
                    'userPersonUuid': self.userPersonUuid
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
                userCategory: {self.userCategory}\n\
                userAllowedRights: {self.userAllowedRights}\n\
                userRefusedRights: {self.userRefusedRights}\n\
                userPersonUuid: {self.userPersonUuid}\n")
        else:
            return NOT_CONFORM_TEXT

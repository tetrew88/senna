"""core imports"""
from globalValues import MAX_CHANGED_USER_RIGHTS
from globalValues import MAX_USER_RIGHT_NAME_LENGTH
from globalValues import MAX_USER_RIGHT_TEXT_LENGTH
from globalValues import MAX_USER_RIGHT_MINIMUM_AGE
from globalValues import USER_CATEGORY_ADMIN
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of user right"
BASIC_CLASS_DESCRIPTION = "class which describes something that a user can be allowed to do: control the lights, open the doors..."

class UserRight(MainClass):
    """
        class which describes something that a user can be allowed to do: control the lights, open the doors...

            who has the right, in this order:
                1. an administrator has all the rights
                2. nobody else has a right reserved to the administrators (userRightIsForAdmin)
                3. the administrator can refuse or allow a right to one person: userRefusedRights and userAllowedRights of its account
                4. else, the categories of userRightCategories have the right, with their daughters, if the person has the minimum age

            userRightMinimumAge is checked by UserRightManager, which also knows the ages chosen by the administrator: see set_right_minimum_age
                a person whose age is not known does not have a right with a minimum age, except if the administrator allows it to this person

            the rights of the core are in USER_RIGHTS of globalValues, UserRightManager knows them all and checks them

            a mod adds its own right: a daughter of this class, which only changes the basic values of its __init__, registered in the ClassRegistry
            it can also write again is_allowed_for, for example for a right which is only given during the day

            example:
                right = UserRight(userRightName="playMusic", userRightText="Ecouter la musique", userRightCategories=["Invited", "SuperUser"])
                right.is_allowed_for(session)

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

                userRightName: str
                userRightText: str
                userRightCategories: list
                userRightIsForAdmin: bool
                userRightMinimumAge: int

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

                right informations:
                    userRightName: name of the right, used by the programs and kept in the accounts (str)
                    userRightText: short text shown to the administrator, the name is shown if it is empty (str)
                    userRightCategories: categories of users which have the right by default, with their daughters (list(str))
                    userRightIsForAdmin: allow to know if the right is reserved to the administrators: it can not be given to one person (bool)
                    userRightMinimumAge: age needed for have the right, 0 for everybody: an administrator can choose another one (int)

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
                    check_name_conformity: method used for check if a value can be the name of a right (return: bool)
                    check_text_conformity: method used for check if a value can be the text of a right (return: bool)
                    check_names_conformity: method used for check if a value can be a list of names of rights or of categories (return: bool)
                    check_age_conformity: method used for check if a value can be a minimum age (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserRight)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserRight)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserRight)

                check methods:
                    check_userRightName_conformity: method used for check the conformity of the userRightName attribute (return: bool)
                    check_userRightText_conformity: method used for check the conformity of the userRightText attribute (return: bool)
                    check_userRightCategories_conformity: method used for check the conformity of the userRightCategories attribute (return: bool)
                    check_userRightIsForAdmin_conformity: method used for check the conformity of the userRightIsForAdmin attribute (return: bool)
                    check_userRightMinimumAge_conformity: method used for check the conformity of the userRightMinimumAge attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                right methods:
                    get_shown_text: method used for get the text shown to the administrator (return: str)
                    is_default_for: method used for know if the category of a user has the right, without the changes made for this person (return: bool)
                    is_allowed_for: method used for know if a user has the right, a mod can write it again (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, userRightName: str = "", userRightText: str = "", userRightCategories: list = None, userRightIsForAdmin: bool = False, userRightMinimumAge: int = 0, id: int = 0, readOnly: bool = True, classType: str = "UserRight", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserRight", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # None: a list written in the parameters would be shared by all the instances
            if userRightCategories is None:
                userRightCategories = []

            if userRightName == "" or self.check_name_conformity(userRightName):
                if self.check_text_conformity(userRightText):
                    if self.check_names_conformity(userRightCategories):
                        if self.check_attribute_type_conformity(userRightIsForAdmin, bool):
                            if self.check_age_conformity(userRightMinimumAge):
                                self._userRightName = userRightName
                                self._userRightText = userRightText
                                self._userRightCategories = userRightCategories.copy()
                                self._userRightIsForAdmin = userRightIsForAdmin
                                self._userRightMinimumAge = userRightMinimumAge
                            else:
                                raise TypeError("userRightMinimumAge must be a number of years")
                        else:
                            raise TypeError("userRightIsForAdmin must be bool")
                    else:
                        raise TypeError("userRightCategories must be a list of different names")
                else:
                    raise TypeError("userRightText must be a short text without invisible character")
            else:
                raise TypeError("userRightName must be a word of letters and numbers, or empty")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a right: letters and numbers, as the name of a class
            (these names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(name, str) and len(name) <= MAX_USER_RIGHT_NAME_LENGTH and name.isidentifier()

    @staticmethod
    def check_text_conformity(text):
        """
            method used for check if a value can be the text of a right: a short text without invisible character

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(text, str) and len(text) <= MAX_USER_RIGHT_TEXT_LENGTH and text.isprintable()

    @staticmethod
    def check_names_conformity(names):
        """
            method used for check if a value can be a list of names of rights or of categories, all different
            (the accounts use it for their own rights)

                return:
                    bool
        """
        namesAreConform = False

        if MainClass.check_attribute_type_conformity(names, list) and len(names) <= MAX_CHANGED_USER_RIGHTS:
            if all(UserRight.check_name_conformity(name) for name in names) and len(set(names)) == len(names):
                namesAreConform = True

        return namesAreConform

    @staticmethod
    def check_age_conformity(age):
        """
            method used for check if a value can be a minimum age: 0 for everybody
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(age, int) and MainClass.check_attribute_type_conformity(age, bool) == False and 0 <= age <= MAX_USER_RIGHT_MINIMUM_AGE

    ###Properties###
    @property
    def userRightName(self):
        return self._userRightName

    @userRightName.setter
    def userRightName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._userRightName = value
                self.update_update_informations()
            else:
                raise TypeError("userRightName must be a word of letters and numbers, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def userRightText(self):
        return self._userRightText

    @userRightText.setter
    def userRightText(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._userRightText = value
                self.update_update_informations()
            else:
                raise TypeError("userRightText must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def userRightCategories(self):
        # copy: only the setter changes the list
        return self._userRightCategories.copy()

    @userRightCategories.setter
    def userRightCategories(self, value):
        if self.readOnly == False:
            if self.check_names_conformity(value):
                self._userRightCategories = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("userRightCategories must be a list of different names")
        else:
            raise PermissionError("readOnly class")

    @property
    def userRightIsForAdmin(self):
        return self._userRightIsForAdmin

    @userRightIsForAdmin.setter
    def userRightIsForAdmin(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._userRightIsForAdmin = value
                self.update_update_informations()
            else:
                raise TypeError("userRightIsForAdmin must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def userRightMinimumAge(self):
        return self._userRightMinimumAge

    @userRightMinimumAge.setter
    def userRightMinimumAge(self, value):
        if self.readOnly == False:
            if self.check_age_conformity(value):
                self._userRightMinimumAge = value
                self.update_update_informations()
            else:
                raise TypeError("userRightMinimumAge must be a number of years")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_userRightName_conformity(self):
        """
            method used for check the userRightName attribute conformity

                return:
                    bool
        """
        userRightNameIsConform = False

        if self._userRightName == "" or self.check_name_conformity(self._userRightName):
            userRightNameIsConform = True

        return userRightNameIsConform

    def check_userRightText_conformity(self):
        """
            method used for check the userRightText attribute conformity

                return:
                    bool
        """
        userRightTextIsConform = False

        if self.check_text_conformity(self._userRightText):
            userRightTextIsConform = True

        return userRightTextIsConform

    def check_userRightCategories_conformity(self):
        """
            method used for check the userRightCategories attribute conformity

                return:
                    bool
        """
        userRightCategoriesIsConform = False

        if self.check_names_conformity(self._userRightCategories):
            userRightCategoriesIsConform = True

        return userRightCategoriesIsConform

    def check_userRightIsForAdmin_conformity(self):
        """
            method used for check the userRightIsForAdmin attribute conformity

                return:
                    bool
        """
        userRightIsForAdminIsConform = False

        if self.check_attribute_type_conformity(self._userRightIsForAdmin, bool):
            userRightIsForAdminIsConform = True

        return userRightIsForAdminIsConform

    def check_userRightMinimumAge_conformity(self):
        """
            method used for check the userRightMinimumAge attribute conformity

                return:
                    bool
        """
        userRightMinimumAgeIsConform = False

        if self.check_age_conformity(self._userRightMinimumAge):
            userRightMinimumAgeIsConform = True

        return userRightMinimumAgeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_userRightName_conformity()
                    and self.check_userRightText_conformity()
                    and self.check_userRightCategories_conformity()
                    and self.check_userRightIsForAdmin_conformity()
                    and self.check_userRightMinimumAge_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """right methods"""
    def get_shown_text(self):
        """
            method used for get the text shown to the administrator

                return:
                    str (the name of the right if it has no text)
        """
        return self.userRightText or self.userRightName

    def is_default_for(self, user):
        """
            method used for know if the category of a user has the right, without the changes made for this person
            (user: User or UserSession, a disabled account and an expired session have no right)

                return:
                    bool
        """
        isDefault = user.has_category(USER_CATEGORY_ADMIN)

        if isDefault == False and self.userRightIsForAdmin == False:
            isDefault = any(user.has_category(category) for category in self.userRightCategories)

        return isDefault

    def is_allowed_for(self, user):
        """
            method used for know if a user has the right, see the order at the beginning of the class
            (user: User or UserSession, a disabled account and an expired session have no right)

                return:
                    bool
        """
        isAllowed = self.is_default_for(user)

        # the changes made for one person never concern an administrator, or a right reserved to the administrators
        if user.has_category(USER_CATEGORY_ADMIN) == False and self.userRightIsForAdmin == False:
            if self.userRightName in user.userRefusedRights:
                isAllowed = False
            elif self.userRightName in user.userAllowedRights:
                # has_category: False if the account is disabled or if the session is expired
                isAllowed = user.has_category(user.userCategory)

        return isAllowed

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
                    if key == "userRightName":
                        self.userRightName = updateData[key]
                        success = True

                    elif key == "userRightText":
                        self.userRightText = updateData[key]
                        success = True

                    elif key == "userRightCategories":
                        self.userRightCategories = updateData[key]
                        success = True

                    elif key == "userRightIsForAdmin":
                        self.userRightIsForAdmin = updateData[key]
                        success = True

                    elif key == "userRightMinimumAge":
                        self.userRightMinimumAge = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'userRightName': self.userRightName,
                    'userRightText': self.userRightText,
                    'userRightCategories': self.userRightCategories,
                    'userRightIsForAdmin': self.userRightIsForAdmin,
                    'userRightMinimumAge': self.userRightMinimumAge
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
                    self.userRightName = data['userRightName']
                    self.userRightText = data['userRightText']
                    self.userRightCategories = data['userRightCategories']
                    self.userRightIsForAdmin = data['userRightIsForAdmin']
                    self.userRightMinimumAge = data['userRightMinimumAge']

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

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                userRightName: {self.userRightName}\n\
                userRightText: {self.userRightText}\n\
                userRightCategories: {self.userRightCategories}\n\
                userRightIsForAdmin: {self.userRightIsForAdmin}\n\
                userRightMinimumAge: {self.userRightMinimumAge}\n")
        else:
            return NOT_CONFORM_TEXT

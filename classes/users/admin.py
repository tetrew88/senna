"""core imports"""
from classes.users.superUser import *

"""basic values"""
BASIC_DESCRIPTION = "instance of admin"
BASIC_CLASS_DESCRIPTION = "class which describes the account of an administrator"

class Admin(SuperUser):
    """
        class which describes the account of an administrator

            the administrator has the rights of a SuperUser, adds applications and mods, changes the settings and manages the accounts

            the last administrator can not be removed (see UserManager)

            heritage:
                MainClass
                User
                SuperUser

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
                    userPasswordHash: fingerprint of the password, "" if it is not known by this instance (str)
                    userPinHash: fingerprint of the PIN code, "" if it is not known by this instance (str)
                    userCategory: category of the user: name of its class (str) (readonly)
                    userCategories: category of the user, then its mothers: the user has the rights of all of them (list(str)) (readonly)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Admin)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Admin)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Admin)
    """

    def __init__(self, userName: str = "", userPasswordHash: str = "", userPinHash: str = "", userAllowedRights: list = None, userRefusedRights: list = None, userPersonUuid: str = "", id: int = 0, readOnly: bool = True, classType: str = "Admin", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Admin", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SuperUser.__init__(self,
                               userName=userName,
                               userPasswordHash=userPasswordHash,
                               userPinHash=userPinHash,
                               userAllowedRights=userAllowedRights,
                               userRefusedRights=userRefusedRights,
                               userPersonUuid=userPersonUuid,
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

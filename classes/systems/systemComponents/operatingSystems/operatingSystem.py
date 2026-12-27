"""extra import"""
import json

"""core imports"""
from classes.systems.systemComponents.systemComponent import *

"""basic values"""
BASIC_DESCRIPTION = "instance of operating system"
BASIC_CLASS_DESCRIPTION = "class contained all informations of an operating system"

class OperatingSystem(SystemComponent):
    """
        class contained all informations of an operating system:
            heritage:
                MainClass
                SystemComponent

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

                componentName: str
                componentType: str
                systemId: int

                operatingSystemRelease: str
                operatingSystemVersion: str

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

                component informations:
                    componentName: name of the component (str)
                    componentType: type of the component, fixed at the creation (str) (readonly)
                    systemId: id of the system associated to the component (int)

                operating system informations:
                    operatingSystemRelease: release of the operating system (str)
                    operatingSystemVersion: complete version of the operating system (str)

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
                    __init_from_dict__: method used for initialize the class from a dict (return: OperatingSystem)
                    __init_from_json__: method used for initialize the class from json value (return: OperatingSystem)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: OperatingSystem)

                check methods:
                    check_operatingSystemRelease_conformity: method used for check the conformity of the operatingSystemRelease attribute (return: bool)
                    check_operatingSystemVersion_conformity: method used for check the conformity of the operatingSystemVersion attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_component_informations: method used for set the informations of the component from a dict (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, componentName: str = "", operatingSystemRelease: str = "", operatingSystemVersion: str = "", componentType: str = "operatingSystem", systemId: int = 0, id: int = 0, readOnly: bool = True, classType: str = "OperatingSystem", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "OperatingSystem", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            SystemComponent.__init__(self,
                                     componentName=componentName,
                                     componentType=componentType,
                                     systemId=systemId,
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

            OperatingSystem.restore_component_informations(self, {
                'componentName': componentName,
                'componentType': componentType,
                'systemId': systemId,
                'operatingSystemRelease': operatingSystemRelease,
                'operatingSystemVersion': operatingSystemVersion
            })

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    OperatingSystem
        """
        self = False

        try:
            if OperatingSystem.check_attribute_type_conformity(data, dict):
                try:
                    self = OperatingSystem(
                        componentName=data["componentName"],
                        operatingSystemRelease=data["operatingSystemRelease"],
                        operatingSystemVersion=data["operatingSystemVersion"],
                        systemId=data["systemId"],
                        id=data["id"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        description=data["description"],
                        extraData=data["extraData"],
                        classId=data["classId"],
                        classLevel=data["classLevel"],
                        classCode=data["classCode"],
                        className=data["className"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        classDescription=data["classDescription"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    OperatingSystem
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = OperatingSystem.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    OperatingSystem
        """
        self = dictData = False

        try:
            if OperatingSystem.check_attribute_type_conformity(data, bytes):
                self = OperatingSystem.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    ###Properties###
    @property
    def operatingSystemRelease(self):
        return self._operatingSystemRelease

    @operatingSystemRelease.setter
    def operatingSystemRelease(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._operatingSystemRelease = value
                self.update_update_informations()
            else:
                raise TypeError("operatingSystemRelease must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def operatingSystemVersion(self):
        return self._operatingSystemVersion

    @operatingSystemVersion.setter
    def operatingSystemVersion(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._operatingSystemVersion = value
                self.update_update_informations()
            else:
                raise TypeError("operatingSystemVersion must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_operatingSystemRelease_conformity(self):
        """
            method used for check the operatingSystemRelease attribute conformity

                return:
                    bool
        """
        operatingSystemReleaseIsConform = False

        if self.check_attribute_type_conformity(self.operatingSystemRelease, str):
            operatingSystemReleaseIsConform = True

        return operatingSystemReleaseIsConform

    def check_operatingSystemVersion_conformity(self):
        """
            method used for check the operatingSystemVersion attribute conformity

                return:
                    bool
        """
        operatingSystemVersionIsConform = False

        if self.check_attribute_type_conformity(self.operatingSystemVersion, str):
            operatingSystemVersionIsConform = True

        return operatingSystemVersionIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if SystemComponent.check_attributes_conformity(self):
            if (self.check_operatingSystemRelease_conformity()
                    and self.check_operatingSystemVersion_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_component_informations(self, data: dict):
        """
            method used for set the informations of the component from a dict

                return:
                    bool
        """
        if self.check_attribute_type_conformity(data["operatingSystemRelease"], str) == False:
            raise TypeError("operatingSystemRelease must be str")

        if self.check_attribute_type_conformity(data["operatingSystemVersion"], str) == False:
            raise TypeError("operatingSystemVersion must be str")

        SystemComponent.restore_component_informations(self, data)

        self._operatingSystemRelease = data["operatingSystemRelease"]
        self._operatingSystemVersion = data["operatingSystemVersion"]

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
                if "operatingSystemRelease" in updateData.keys():
                    self.operatingSystemRelease = updateData["operatingSystemRelease"]
                    success = True

                if "operatingSystemVersion" in updateData.keys():
                    self.operatingSystemVersion = updateData["operatingSystemVersion"]
                    success = True

                # the mother updates its own attributes
                if SystemComponent.update(self, updateData):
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
            superData = SystemComponent.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'operatingSystemRelease': self.operatingSystemRelease,
                    'operatingSystemVersion': self.operatingSystemVersion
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
            return (f"{SystemComponent.__str__(self)}\
                operatingSystemRelease: {self.operatingSystemRelease}\n\
                operatingSystemVersion: {self.operatingSystemVersion}\n")
        else:
            return NOT_CONFORM_TEXT

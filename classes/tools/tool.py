"""extra import"""
import copy
import json
from datetime import datetime

"""core imports"""
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of all tool of the core"
BASIC_TOOL_CONFIG = {}

class Tool(MainClass):
    """
        class contained all basic information/functinality of all tool of the core:
            heritage:
                MainClass

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int
                priority: int

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

            properties:
                readOnly: allow to know is the class was lock (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: uuid of the element (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: time validity of the element (int(0: immortal))
                    instantiationDatetime: datetime creation of the class (datetime) (readonly)
                    strInstantiationDatetime (str) (readonly)
                    instantiationDatetimeIsoFormat (str) (readonly)

                    update informations:
                        instanceVersion: instanceVersion of the class (int)
                        lastModificationDatetime: datetime of the last modification of the class (datetime)
                        strLastModificationDatetime (str) (readonly)
                        lastModificationDatetimeIsoFormat (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description element (str)
                    extraData: used for stock extra data of the element(dict)
                    tags: list of tag (list(str))
                    checksum: checksum of the class (str)
                    priority: priority of the element (int (0: default 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform (bool) (readOnly)
                    isExpired: allow to know if the class is expired (bool) (readOnly)

            methods:
                __init__: init of the class

                static methods:
                    check_attribute_type_conformity: method used for check the conformity of an attribute (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict (return: Tool)
                    __init_from_json__: method used for initialize the class from json value (return: Tool)
                    __init_from_bytes__: method used for initialize the class from bytes value (return: Tool)
                    merge_config: method used for merge a config into another, nested dict included (return: dict)

                check methods:
                    check_toolId_conformity: method used for check the conformity of the toolId attribute (return: bool)
                    check_toolType_conformity: method used for check the conformity of the toolType attribute (return: bool)
                    check_toolName_conformity: method used for check the conformity of the toolName attribute (return: bool)
                    check_toolVersion_conformity: method used for check the conformity of the toolVersion attribute (return: bool)
                    check_toolConfig_conformity: method used for check the conformity of the toolConfig attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                config methods:
                    configure: merge new configuration keys into toolConfig, nested dict included (return: bool)

                update methods:
                    update: used for update the class (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict)
                    from_dict: used for set the class from dict (return: bool)

                base methods:
                    __str__
    """

    def __init__(self, toolId: int = 0, toolType: str = "tool", toolName: str = "tool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "Tool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Tool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(toolId, int):
                if self.check_attribute_type_conformity(toolType, str):
                    if self.check_attribute_type_conformity(toolName, str):
                        if self.check_attribute_type_conformity(toolVersion, str):
                            if toolConfig is None or (self.check_attribute_type_conformity(toolConfig, dict) and all(self.check_attribute_type_conformity(k, str) for k in toolConfig.keys())):
                                self._toolId = toolId
                                self._toolType = toolType
                                self._toolName = toolName
                                self._toolVersion = toolVersion

                                if toolConfig is None:
                                    self._toolConfig = BASIC_TOOL_CONFIG.copy()
                                else:
                                    self._toolConfig = copy.deepcopy(BASIC_TOOL_CONFIG | toolConfig)
                            else:
                                raise TypeError("toolConfig must be dict with str keys")
                        else:
                            raise TypeError("toolVersion must be str")
                    else:
                        raise TypeError("toolName must be str")
                else:
                    raise TypeError("toolType must be str")
            else:
                raise TypeError("toolId must be int")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    Tool
        """
        self = False

        try:
            if Tool.check_attribute_type_conformity(data, dict):
                try:
                    self = Tool(
                        id=data["id"],
                        toolId=data["toolId"],
                        toolType=data["toolType"],
                        toolName=data["toolName"],
                        toolVersion=data["toolVersion"],
                        toolConfig=data["toolConfig"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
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
                    Tool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = Tool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    Tool
        """
        self = dictData = False

        try:
            if Tool.check_attribute_type_conformity(data, bytes):
                self = Tool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def merge_config(currentConfig: dict, newConfig: dict):
        """
            method used for merge newConfig into currentConfig, nested dict included

                return:
                    dict
        """
        for key in newConfig.keys():
            if (key in currentConfig.keys() and Tool.check_attribute_type_conformity(currentConfig[key], dict)
                    and Tool.check_attribute_type_conformity(newConfig[key], dict)):
                Tool.merge_config(currentConfig[key], newConfig[key])
            else:
                currentConfig[key] = newConfig[key]

        return currentConfig

    ###Properties###
    @property
    def toolId(self):
        return self._toolId

    @toolId.setter
    def toolId(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, int):
                self._toolId = value
                self.update_update_informations()
            else:
                raise TypeError("toolId must be int")
        else:
            raise PermissionError("readOnly class")

    @property
    def toolType(self):
        return self._toolType

    @toolType.setter
    def toolType(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._toolType = value
                self.update_update_informations()
            else:
                raise TypeError("toolType must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def toolName(self):
        return self._toolName

    @toolName.setter
    def toolName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._toolName = value
                self.update_update_informations()
            else:
                raise TypeError("toolName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def toolVersion(self):
        return self._toolVersion

    @toolVersion.setter
    def toolVersion(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._toolVersion = value
                self.update_update_informations()
            else:
                raise TypeError("toolVersion must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def toolConfig(self):
        if self.readOnly:
            return copy.deepcopy(self._toolConfig)
        return self._toolConfig

    @toolConfig.setter
    def toolConfig(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, dict) and all(self.check_attribute_type_conformity(k, str) for k in value.keys()):
                self._toolConfig = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("toolConfig must be dict with str keys")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_toolId_conformity(self):
        toolIdIsConform = False

        if self.check_attribute_type_conformity(self.toolId, int):
            toolIdIsConform = True

        return toolIdIsConform

    def check_toolType_conformity(self):
        toolTypeIsConform = False

        if self.check_attribute_type_conformity(self.toolType, str):
            toolTypeIsConform = True

        return toolTypeIsConform

    def check_toolName_conformity(self):
        toolNameIsConform = False

        if self.check_attribute_type_conformity(self.toolName, str):
            toolNameIsConform = True

        return toolNameIsConform

    def check_toolVersion_conformity(self):
        toolVersionIsConform = False

        if self.check_attribute_type_conformity(self.toolVersion, str):
            toolVersionIsConform = True

        return toolVersionIsConform

    def check_toolConfig_conformity(self):
        toolConfigIsConform = False

        if self.check_attribute_type_conformity(self.toolConfig, dict):
            if all(self.check_attribute_type_conformity(key, str) for key in self.toolConfig.keys()):
                toolConfigIsConform = True

        return toolConfigIsConform

    def check_attributes_conformity(self):
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_toolId_conformity() and self.check_toolType_conformity()
                    and self.check_toolName_conformity() and self.check_toolVersion_conformity()
                    and self.check_toolConfig_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """config methods"""
    def configure(self, configData: dict):
        """
            method used for merge new configuration keys into toolConfig, nested dict included

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(configData, dict) and all(self.check_attribute_type_conformity(k, str) for k in configData.keys()):
                self.merge_config(self._toolConfig, copy.deepcopy(configData))
                self.update_update_informations()
                success = True

        return success

    """update methods"""
    def update(self, updateData: dict):
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "toolId":
                        self.toolId = updateData[key]
                        success = True

                    elif key == "toolType":
                        self.toolType = updateData[key]
                        success = True

                    elif key == "toolName":
                        self.toolName = updateData[key]
                        success = True

                    elif key == "toolVersion":
                        self.toolVersion = updateData[key]
                        success = True

                    elif key == "toolConfig":
                        self.toolConfig = updateData[key]
                        success = True

                    else:
                        pass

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
                    'toolId': self.toolId,
                    'toolType': self.toolType,
                    'toolName': self.toolName,
                    'toolVersion': self.toolVersion,
                    'toolConfig': self.toolConfig
                }

                data.update(superData)

        return data

    def from_dict(self, data: dict):
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                backup = self.__dict__.copy()

                try:
                    self.toolId = data['toolId']
                    self.toolType = data['toolType']
                    self.toolName = data['toolName']
                    self.toolVersion = data['toolVersion']
                    self.toolConfig = data['toolConfig']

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
                toolId: {self.toolId}\n\
                toolType: {self.toolType}\n\
                toolName: {self.toolName}\n\
                toolVersion: {self.toolVersion}\n")
        else:
            return NOT_CONFORM_TEXT
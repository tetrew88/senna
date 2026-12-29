"""core imports"""
from globalValues import GRAPHIC_ALERT_LEVELS
from classes.graphics.elements.displays.banners.banner import *

"""basic values"""
BASIC_DESCRIPTION = "instance of alert banner"
BASIC_CLASS_DESCRIPTION = "banner which shows an alert"

class AlertBanner(Banner):
    """
        banner which shows an alert: its color depends on its level:

            example of use:
                AlertBanner(alertLevel="error", bannerTitle="Disk almost full", displayText="4 % free", readOnly=False)

            heritage:
                MainClass
                GraphicElement
                GraphicDisplay
                Banner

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

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                displayText: str
                bannerTitle: str
                bannerIcon: str
                bannerColor: str
                alertLevel: str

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

                alert banner informations:
                    alertLevel: level of the alert: good, warning or error (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    displayText: text shown by the element (str)
                    bannerTitle: title of the banner (str)
                    bannerIcon: character shown as an icon (str)
                    bannerColor: color of the icon and of the line on the left (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: AlertBanner)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: AlertBanner)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: AlertBanner)

                check methods:
                    check_alertLevel_conformity: method used for check the alertLevel attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    get_banner_color: method used for get the color of the level of the alert (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, alertLevel: str = "warning", bannerTitle: str = "", bannerIcon: str = "\u26a0", bannerColor: str = "accent", displayText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "AlertBanner", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "AlertBanner", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Banner.__init__(self,
                            bannerTitle=bannerTitle,
                            bannerIcon=bannerIcon,
                            bannerColor=bannerColor,
                            displayText=displayText,
                            elementName=elementName,
                            elementArea=elementArea,
                            elementColumns=elementColumns,
                            elementRows=elementRows,
                            elementIsVisible=elementIsVisible,
                            elementIsEnabled=elementIsEnabled,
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

            if alertLevel in GRAPHIC_ALERT_LEVELS:
                self._alertLevel = alertLevel
            else:
                raise TypeError("alertLevel must be good, warning or error")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def alertLevel(self):
        return self._alertLevel

    @alertLevel.setter
    def alertLevel(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_ALERT_LEVELS:
                self._alertLevel = value
                self.update_update_informations()
            else:
                raise TypeError("alertLevel must be good, warning or error")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_alertLevel_conformity(self):
        """
            method used for check the alertLevel attribute conformity

                return:
                    bool
        """
        alertLevelIsConform = False

        if self.alertLevel in GRAPHIC_ALERT_LEVELS:
            alertLevelIsConform = True

        return alertLevelIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Banner.check_attributes_conformity(self):
            if all([self.check_alertLevel_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def get_banner_color(self):
        """
            method used for get the color of the level of the alert

                return:
                    str
        """
        return self.alertLevel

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
                for key in ["alertLevel"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if Banner.update(self, updateData):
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
            superData = Banner.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'alertLevel': self.alertLevel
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
                    self.alertLevel = data['alertLevel']

                    if Banner.from_dict(self, data):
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
            return (f"{Banner.__str__(self)}\
                alertLevel: {self.alertLevel}\n")
        else:
            return NOT_CONFORM_TEXT

"""core imports"""
from globalValues import GRAPHIC_BANNER_HEIGHT
from globalValues import GRAPHIC_SHADOW_SIZE
from classes.graphics.elements.displays.graphicDisplay import *

"""basic values"""
BASIC_DESCRIPTION = "instance of banner"
BASIC_CLASS_DESCRIPTION = "banner with an icon, a title and a text"

class Banner(GraphicDisplay):
    """
        banner: an icon, a title, and a text under it:

            example of use:
                Banner(bannerIcon="\u2600", bannerTitle="Good morning", displayText="21 degrees outside", readOnly=False)

            heritage:
                MainClass
                GraphicElement
                GraphicDisplay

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

                banner informations:
                    bannerTitle: title of the banner (str)
                    bannerIcon: character shown as an icon (str)
                    bannerColor: color of the icon and of the line on the left (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    displayText: text shown by the element (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Banner)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Banner)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Banner)

                check methods:
                    check_bannerTitle_conformity: method used for check the bannerTitle attribute conformity (return: bool)
                    check_bannerIcon_conformity: method used for check the bannerIcon attribute conformity (return: bool)
                    check_bannerColor_conformity: method used for check the bannerColor attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the parts of the banner (return: None)
                    place_parts: method used for place the parts: the icon on the left, the title above the text (return: None)
                    get_banner_color: method used for get the color of the icon and of the line (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, bannerTitle: str = "", bannerIcon: str = "", bannerColor: str = "accent", displayText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Banner", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Banner", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicDisplay.__init__(self,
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

            if self.check_attribute_type_conformity(bannerTitle, str):
                if self.check_attribute_type_conformity(bannerIcon, str):
                    if GraphicElement.check_color_name_conformity(bannerColor):
                        self._bannerTitle = bannerTitle
                        self._bannerIcon = bannerIcon
                        self._bannerColor = bannerColor
                    else:
                        raise TypeError("bannerColor must be the name of a color of the theme or #rrggbb")
                else:
                    raise TypeError("bannerIcon must be str")
            else:
                raise TypeError("bannerTitle must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def bannerTitle(self):
        return self._bannerTitle

    @bannerTitle.setter
    def bannerTitle(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._bannerTitle = value
                self.update_update_informations()
            else:
                raise TypeError("bannerTitle must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def bannerIcon(self):
        return self._bannerIcon

    @bannerIcon.setter
    def bannerIcon(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._bannerIcon = value
                self.update_update_informations()
            else:
                raise TypeError("bannerIcon must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def bannerColor(self):
        return self._bannerColor

    @bannerColor.setter
    def bannerColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._bannerColor = value
                self.update_update_informations()
            else:
                raise TypeError("bannerColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_bannerTitle_conformity(self):
        """
            method used for check the bannerTitle attribute conformity

                return:
                    bool
        """
        bannerTitleIsConform = False

        if self.check_attribute_type_conformity(self.bannerTitle, str):
            bannerTitleIsConform = True

        return bannerTitleIsConform

    def check_bannerIcon_conformity(self):
        """
            method used for check the bannerIcon attribute conformity

                return:
                    bool
        """
        bannerIconIsConform = False

        if self.check_attribute_type_conformity(self.bannerIcon, str):
            bannerIconIsConform = True

        return bannerIconIsConform

    def check_bannerColor_conformity(self):
        """
            method used for check the bannerColor attribute conformity

                return:
                    bool
        """
        bannerColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.bannerColor):
            bannerColorIsConform = True

        return bannerColorIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicDisplay.check_attributes_conformity(self):
            if all([self.check_bannerTitle_conformity(),
                    self.check_bannerIcon_conformity(),
                    self.check_bannerColor_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the parts of the banner

                return:
                    None
        """
        self.add_part("shadow", "ShadowPart")
        self.add_part("background", "BackgroundPart", partSecondColor="secondCard")
        self.add_part("border", "BorderPart")
        self.add_part("line", "BackgroundPart", partRadius=2)
        self.add_part("icon", "IconPart")
        self.add_part("title", "TextPart", partSize="title", partFont="title", partIsBold=True)
        self.add_part("text", "TextPart", partColor="quietText")

    def place_parts(self, width, height):
        """
            method used for place the parts: the icon on the left, the title above the text

                return:
                    None
        """
        margin = GraphicElement.get_theme_size("margin")
        color = self.get_banner_color()
        area = [GraphicElement.scale(GRAPHIC_SHADOW_SIZE), GraphicElement.scale(GRAPHIC_SHADOW_SIZE), max(0, width - 2 * GraphicElement.scale(GRAPHIC_SHADOW_SIZE)), max(0, height - 2 * GraphicElement.scale(GRAPHIC_SHADOW_SIZE))]

        # in a high banner, the icon and the texts keep their size and stay in the middle
        contentHeight = min(area[3], GraphicElement.scale(GRAPHIC_BANNER_HEIGHT))
        top = area[1] + (area[3] - contentHeight) / 2
        textLeft = area[0] + margin
        titleHeight = contentHeight

        if self.bannerIcon != "":
            textLeft += contentHeight

        if self.displayText != "":
            titleHeight = contentHeight / 2

        textWidth = max(0, area[0] + area[2] - textLeft - margin)

        for name in ["shadow", "background", "border"]:
            self.get_part(name).update({"elementArea": area})

        self.get_part("line").update({"elementArea": [area[0] + GraphicElement.scale(6), top + contentHeight * 0.2, GraphicElement.scale(4), contentHeight * 0.6], "partColor": color})
        self.get_part("icon").update({"elementArea": [area[0] + margin, top + contentHeight * 0.15, contentHeight * 0.7, contentHeight * 0.7], "partText": self.bannerIcon, "partColor": color})
        self.get_part("title").update({"elementArea": [textLeft, top, textWidth, titleHeight], "partText": self.bannerTitle})
        self.get_part("text").update({"elementArea": [textLeft, top + contentHeight / 2, textWidth, contentHeight * 0.4], "partText": self.displayText})

    def get_banner_color(self):
        """
            method used for get the color of the icon and of the line

                return:
                    str
        """
        return self.bannerColor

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
                for key in ["bannerTitle", "bannerIcon", "bannerColor"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicDisplay.update(self, updateData):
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
            superData = GraphicDisplay.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'bannerTitle': self.bannerTitle,
                    'bannerIcon': self.bannerIcon,
                    'bannerColor': self.bannerColor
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
                    self.bannerTitle = data['bannerTitle']
                    self.bannerIcon = data['bannerIcon']
                    self.bannerColor = data['bannerColor']

                    if GraphicDisplay.from_dict(self, data):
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
            return (f"{GraphicDisplay.__str__(self)}\
                bannerTitle: {self.bannerTitle}\n\
                bannerIcon: {self.bannerIcon}\n\
                bannerColor: {self.bannerColor}\n")
        else:
            return NOT_CONFORM_TEXT

"""core imports"""
from globalValues import GRAPHIC_LINE_HEIGHT
from globalValues import GRAPHIC_SHADOW_SIZE
from classes.graphics.elements.containers.graphicContainer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of card"
BASIC_CLASS_DESCRIPTION = "rounded card which contains other elements"

class Card(GraphicContainer):
    """
        rounded card with a title, which contains other elements:

            example of use:
                card = Card(elementName="light", cardTitle="Light", containerColumns=1, readOnly=False)
                card.add_element(RoundGauge(elementName="intensity", gaugeValue=80, readOnly=False))

            the theme chooses the shadow, the light and the border, see GraphicTheme

            heritage:
                MainClass
                GraphicElement
                GraphicContainer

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
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int
                cardTitle: str
                cardLightColor: str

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

                card informations:
                    cardTitle: title of the card (str)
                    cardLightColor: color of the light in the card (empty: no light) (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Card)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Card)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Card)

                check methods:
                    check_cardTitle_conformity: method used for check the cardTitle attribute conformity (return: bool)
                    check_cardLightColor_conformity: method used for check the cardLightColor attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the parts of the card (return: None)
                    place_parts: method used for place the parts: a margin is kept around the card for its shadow (return: None)

                place methods:
                    get_content_area: method used for get the area of the elements, under the title (return: tuple)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, cardTitle: str = "", cardLightColor: str = "", containerColumns: int = 0, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Card", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Card", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicContainer.__init__(self,
                                      containerColumns=containerColumns,
                                      containerSpacing=containerSpacing,
                                      containerColumnWidth=containerColumnWidth,
                                      containerRowHeight=containerRowHeight,
                                      containerMaximumRowHeight=containerMaximumRowHeight,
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

            if self.check_attribute_type_conformity(cardTitle, str):
                if GraphicElement.check_color_name_conformity(cardLightColor):
                    self._cardTitle = cardTitle
                    self._cardLightColor = cardLightColor
                else:
                    raise TypeError("cardLightColor must be the name of a color of the theme or #rrggbb")
            else:
                raise TypeError("cardTitle must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def cardTitle(self):
        return self._cardTitle

    @cardTitle.setter
    def cardTitle(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._cardTitle = value
                self.update_update_informations()
            else:
                raise TypeError("cardTitle must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def cardLightColor(self):
        return self._cardLightColor

    @cardLightColor.setter
    def cardLightColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._cardLightColor = value
                self.update_update_informations()
            else:
                raise TypeError("cardLightColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_cardTitle_conformity(self):
        """
            method used for check the cardTitle attribute conformity

                return:
                    bool
        """
        cardTitleIsConform = False

        if self.check_attribute_type_conformity(self.cardTitle, str):
            cardTitleIsConform = True

        return cardTitleIsConform

    def check_cardLightColor_conformity(self):
        """
            method used for check the cardLightColor attribute conformity

                return:
                    bool
        """
        cardLightColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.cardLightColor):
            cardLightColorIsConform = True

        return cardLightColorIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicContainer.check_attributes_conformity(self):
            if all([self.check_cardTitle_conformity(),
                    self.check_cardLightColor_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the parts of the card

                return:
                    None
        """
        self.add_part("shadow", "ShadowPart")
        self.add_part("background", "BackgroundPart", partSecondColor="secondCard")
        self.add_part("light", "LightPart")
        self.add_part("border", "BorderPart")
        self.add_part("title", "TextPart", partFont="title", partIsBold=True)

    def place_parts(self, width, height):
        """
            method used for place the parts: a margin is kept around the card for its shadow

                return:
                    None
        """
        theme = GraphicElement.get_graphic_theme()
        margin = GraphicElement.get_theme_size("margin")
        area = [GraphicElement.scale(GRAPHIC_SHADOW_SIZE), GraphicElement.scale(GRAPHIC_SHADOW_SIZE), max(0, width - 2 * GraphicElement.scale(GRAPHIC_SHADOW_SIZE)), max(0, height - 2 * GraphicElement.scale(GRAPHIC_SHADOW_SIZE))]
        title = self.cardTitle

        if theme.is_option_enabled("upperTitle"):
            title = title.upper()

        for name in ["shadow", "background", "light", "border"]:
            self.get_part(name).update({"elementArea": area})

        self.get_part("light").update({"partColor": self.cardLightColor, "elementIsVisible": self.cardLightColor != ""})
        self.get_part("title").update({"elementArea": [area[0] + margin, area[1] + margin / 2, max(0, area[2] - 2 * margin), GraphicElement.scale(GRAPHIC_LINE_HEIGHT)], "partText": title})

    """place methods"""
    def get_content_area(self, width, height):
        """
            method used for get the area of the elements, under the title

                return:
                    tuple
        """
        margin = GraphicElement.get_theme_size("margin") + GraphicElement.scale(GRAPHIC_SHADOW_SIZE)
        top = margin

        if self.cardTitle != "":
            top += GraphicElement.scale(GRAPHIC_LINE_HEIGHT)

        return (margin, top, max(0, width - 2 * margin), max(0, height - top - margin))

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
                for key in ["cardTitle", "cardLightColor"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicContainer.update(self, updateData):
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
            superData = GraphicContainer.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'cardTitle': self.cardTitle,
                    'cardLightColor': self.cardLightColor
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
                    self.cardTitle = data['cardTitle']
                    self.cardLightColor = data['cardLightColor']

                    if GraphicContainer.from_dict(self, data):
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
            return (f"{GraphicContainer.__str__(self)}\
                cardTitle: {self.cardTitle}\n\
                cardLightColor: {self.cardLightColor}\n")
        else:
            return NOT_CONFORM_TEXT

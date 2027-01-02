"""core imports"""
from globalValues import GRAPHIC_WINDOW_CARD_CLOSING_PART
from globalValues import GRAPHIC_WINDOW_CARD_DURATION
from globalValues import GRAPHIC_WINDOW_CARD_MARGIN
from globalValues import GRAPHIC_WINDOW_CARD_TITLE_HEIGHT
from globalValues import WINDOW_CARD_CLOSE
from globalValues import WINDOW_CARD_OPEN
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of window card"
BASIC_CLASS_DESCRIPTION = "card of an opened window, as on a phone: a touch comes back to it, a push to the top closes it"

class WindowCard(GraphicInput):
    """
        card of an opened window, as on a phone: a touch comes back to it, a push to the top closes it:

            inputText is the name of the window, set_picture and set_icon give what it shows
            the changeMethod receives WINDOW_CARD_OPEN after a touch, WINDOW_CARD_CLOSE when the card is pushed up or when its cross is touched

            heritage:
                MainClass
                GraphicElement
                GraphicInput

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
                inputText: str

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

                window card informations:
                    inputText: text which explains the element to the user (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WindowCard)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WindowCard)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WindowCard)

                picture methods:
                    set_picture: method used for show what the window contains (picture: see read_picture of QtTool, None: only the icon) (return: None)
                    set_icon: method used for choose the icon of the application, next to its name (return: None)

                parts methods:
                    create_parts: method used for create the background, the name, the icon and the cross (return: None)
                    place_parts: method used for place the parts: the name at the top, the picture under it (return: None)
                    get_picture_area: method used for get the place of the picture, under the name (return: tuple (left, top, width, height))
                    draw_parts: method used for draw the parts, then the picture: it keeps the shape of the window (return: None)

                movement methods:
                    get_offset: method used for know how much the card is pushed up (return: float (in pixels, 0: the card is at its place))
                    set_offset: method used for push the card above its place (never under it) (return: None)
                    move_to: method used for move the card softly from its place (endMethod: called at the end) (return: None)
                    close_card: method used for make the card leave by the top, then ask to close the window (return: None)

                touch methods:
                    on_press: method called when the finger arrives (return: None)
                    on_drag: method called at each movement: the card follows the finger which goes up (return: None)
                    on_release: method called when the finger leaves: the window is closed if the card was pushed enough, else it comes back (return: None)
                    on_tap: method called after a short touch: the cross closes the window, the rest of the card comes back to it (return: None)

                widget methods:
                    remove_widget: method used for remove the card from the window: its movement stops (return: bool (False if the card has no widget))
    """

    # the page does not scroll when the finger pushes the card
    keepsTouch = True

    # what the window shows, and movement in progress, never saved
    _windowPicture = None
    _iconPath = ""
    _offset = 0
    _firstTop = 0
    _isClosing = False
    _animation = None
    _startPoint = None

    def __init__(self, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "WindowCard", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WindowCard", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            GraphicInput.__init__(self,
                                  inputText=inputText,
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
        except Exception as error:
            raise error

    ###methods###
    """picture methods"""
    def set_picture(self, picture):
        """
            method used for show what the window contains (picture: see read_picture of QtTool, None: only the icon)

                return:
                    None
        """
        self._windowPicture = picture
        self.redraw()

    def set_icon(self, iconPath: str):
        """
            method used for choose the icon of the application, next to its name

                return:
                    None
        """
        self._iconPath = iconPath
        self.redraw()

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background, the name, the icon and the cross

                return:
                    None
        """
        self.add_part("background", "BackgroundPart", partColor="card", partSecondColor="secondCard")
        self.add_part("border", "BorderPart", partIsForced=True)
        self.add_part("icon", "IconPart", partColor="accent")
        self.add_part("text", "TextPart", partIsBold=True)
        self.add_part("closeBackground", "CirclePart", partColor="track")
        self.add_part("close", "IconPart", partPicturePath=GraphicElement.get_icon_path("x"))
        self.add_part("emptyIcon", "IconPart", partColor="quietText")

    def place_parts(self, width, height):
        """
            method used for place the parts: the name at the top, the picture under it

                return:
                    None
        """
        margin = GraphicElement.scale(GRAPHIC_WINDOW_CARD_MARGIN)
        titleHeight = GraphicElement.scale(GRAPHIC_WINDOW_CARD_TITLE_HEIGHT)
        radius = GraphicElement.get_theme_size("radius")
        iconSize = titleHeight * 0.46
        closeSize = titleHeight * 0.62
        closeLeft = width - margin - closeSize
        textLeft = margin * 1.7 + iconSize
        left, top, pictureWidth, pictureHeight = self.get_picture_area(width, height)
        emptySize = min(pictureWidth, pictureHeight) * 0.4

        self.get_part("background").update({"elementArea": [0, 0, width, height], "partRadius": radius})
        self.get_part("border").update({"elementArea": [0, 0, width, height], "partRadius": radius})
        self.get_part("icon").update({"elementArea": [margin, (titleHeight - iconSize) / 2, iconSize, iconSize], "partPicturePath": self._iconPath})
        self.get_part("text").update({"elementArea": [textLeft, 0, max(0, closeLeft - textLeft - margin / 2), titleHeight], "partText": self.inputText})
        self.get_part("closeBackground").update({"elementArea": [closeLeft, (titleHeight - closeSize) / 2, closeSize, closeSize]})
        self.get_part("close").update({"elementArea": [closeLeft + closeSize * 0.25, (titleHeight - closeSize * 0.5) / 2, closeSize * 0.5, closeSize * 0.5]})
        self.get_part("emptyIcon").update({"elementArea": [left + (pictureWidth - emptySize) / 2, top + (pictureHeight - emptySize) / 2, emptySize, emptySize], "partPicturePath": self._iconPath, "elementIsVisible": self._windowPicture is None})

    def get_picture_area(self, width, height):
        """
            method used for get the place of the picture, under the name

                return:
                    tuple (left, top, width, height)
        """
        margin = GraphicElement.scale(GRAPHIC_WINDOW_CARD_MARGIN)
        top = GraphicElement.scale(GRAPHIC_WINDOW_CARD_TITLE_HEIGHT)

        return (margin, top, max(0, width - margin * 2), max(0, height - top - margin))

    def draw_parts(self, painter, width, height):
        """
            method used for draw the parts, then the picture: it keeps the shape of the window

                return:
                    None
        """
        GraphicInput.draw_parts(self, painter, width, height)

        if self._windowPicture is not None:
            left, top, areaWidth, areaHeight = self.get_picture_area(width, height)
            pictureWidth, pictureHeight = self._windowPicture.size().toTuple()
            scale = min(areaWidth / pictureWidth, areaHeight / pictureHeight)
            QtTool.draw_picture(painter, (left + (areaWidth - pictureWidth * scale) / 2, top + (areaHeight - pictureHeight * scale) / 2, pictureWidth * scale, pictureHeight * scale), self._windowPicture)

    """movement methods"""
    def get_offset(self):
        """
            method used for know how much the card is pushed up

                return:
                    float (in pixels, 0: the card is at its place)
        """
        return self._offset

    def set_offset(self, offset):
        """
            method used for push the card above its place (never under it)

                return:
                    None
        """
        offset = max(0, offset)

        if self.get_widget() is not None:
            left, top, width, height = QtTool.get_widget_area(self.get_widget())

            # kept at the start of the movement: Qt rounds each place, the card would not come back exactly
            if self._offset == 0:
                self._firstTop = top

            QtTool.place_widget(self.get_widget(), (left, self._firstTop - offset, width, height))

        self._offset = offset

    def move_to(self, offset, endMethod=None):
        """
            method used for move the card softly from its place (endMethod: called at the end)

                return:
                    None
        """
        QtTool.stop_animation(self._animation)
        self._animation = QtTool.start_animation(self.set_offset, self._offset, offset, GRAPHIC_WINDOW_CARD_DURATION, endMethod)

    def close_card(self):
        """
            method used for make the card leave by the top, then ask to close the window

                return:
                    None
        """
        if self._isClosing == False:
            self._isClosing = True
            self.move_to(QtTool.get_widget_size(self.get_widget())[1], lambda: self.give_change(WINDOW_CARD_CLOSE))

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives

                return:
                    None
        """
        if self._isClosing == False:
            QtTool.stop_animation(self._animation)
            self._startPoint = point

    def on_drag(self, point: tuple):
        """
            method called at each movement: the card follows the finger which goes up

                return:
                    None
        """
        if self._startPoint is not None:
            # the point is counted from the card, which moved since the last time
            self.set_offset(self._offset + self._startPoint[1] - point[1])

    def on_release(self, point: tuple):
        """
            method called when the finger leaves: the window is closed if the card was pushed enough, else it comes back

                return:
                    None
        """
        if self._startPoint is not None and self._offset > 0:
            if self._offset >= QtTool.get_widget_size(self.get_widget())[1] * GRAPHIC_WINDOW_CARD_CLOSING_PART:
                self.close_card()
            else:
                self.move_to(0)

        self._startPoint = None

    def on_tap(self, point: tuple):
        """
            method called after a short touch: the cross closes the window, the rest of the card comes back to it

                return:
                    None
        """
        width, height = QtTool.get_widget_size(self.get_widget())
        titleHeight = GraphicElement.scale(GRAPHIC_WINDOW_CARD_TITLE_HEIGHT)

        if point[0] >= width - titleHeight and point[1] <= titleHeight:
            self.close_card()
        elif self._isClosing == False:
            self.give_change(WINDOW_CARD_OPEN)

    """widget methods"""
    def remove_widget(self):
        """
            method used for remove the card from the window: its movement stops

                return:
                    bool (False if the card has no widget)
        """
        QtTool.stop_animation(self._animation)
        self._animation = None
        self._offset = 0
        self._isClosing = False

        return GraphicInput.remove_widget(self)

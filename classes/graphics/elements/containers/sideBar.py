"""core imports"""
from globalValues import GRAPHIC_MENU_ICON
from globalValues import GRAPHIC_MENU_NAME
from globalValues import TOUCH_SWIPES
from classes.graphics.elements.containers.graphicContainer import *

"""basic values"""
BASIC_DESCRIPTION = "instance of side bar"
BASIC_CLASS_DESCRIPTION = "thin bar of icons on the side of a window"

class SideBar(GraphicContainer):
    """
        thin bar of icons on the side of a window, one icon for each page:

            the bar is created and placed by PagedWindow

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

                side bar informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SideBar)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SideBar)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SideBar)

                pages methods:
                    set_pages: method used for create the button which hides the bar, and one button for each page which has an icon (return: None)
                    set_current_page: method used for light the button of the page shown (return: None)
                    set_page_text: method used for write a short text under the icon of a page (return: bool (False if the page has no button))

                place methods:
                    place_elements: method used for place the buttons from the top: they are square, and smaller if the bar is too short (return: None)
    """

    def __init__(self, containerColumns: int = 0, containerSpacing: int = 8, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "SideBar", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SideBar", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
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
        except Exception as error:
            raise error

    ###methods###
    """pages methods"""
    def set_pages(self, pages: list, currentPage: str, changeMethod):
        """
            method used for create the button which hides the bar, and one button for each page which has an icon
            (changeMethod: receives the name of the touched page, "" for the button which hides the bar)

                return:
                    None
        """
        for name in self.get_elements():
            self.remove_element(name)

        for page in [{"name": GRAPHIC_MENU_NAME, "icon": GRAPHIC_MENU_ICON}] + pages:
            if page["icon"] != "":
                button = GraphicElement.get_element_class("IconButton")(elementName=page["name"], buttonIcon=page["icon"], buttonIsMain=page["name"] == currentPage, readOnly=False)
                button.set_change_method(changeMethod)
                # a quick movement to the left hides the bar too
                button.set_gesture_method(TOUCH_SWIPES["left"], lambda element: QtTool.execute_method(changeMethod, GRAPHIC_MENU_NAME))
                self.add_element(button)

    def set_current_page(self, currentPage: str):
        """
            method used for light the button of the page shown

                return:
                    None
        """
        for name, button in self.get_elements().items():
            if button.buttonIsMain != (name == currentPage):
                button.buttonIsMain = name == currentPage

    def set_page_text(self, name: str, text: str):
        """
            method used for write a short text under the icon of a page, for example a number of messages ("" for remove it)

                return:
                    bool (False if the page has no button)
        """
        success = False
        button = self.get_elements().get(name)

        if button is not None and self.check_attribute_type_conformity(text, str):
            # drawn again only if it changed
            if button.inputText != text:
                button.inputText = text

            success = True

        return success

    """place methods"""
    def place_elements(self):
        """
            method used for place the buttons from the top: they are square, and smaller if the bar is too short

                return:
                    None
        """
        width, height = QtTool.get_widget_size(self.get_widget())
        elements = self.get_elements()
        spacing = GraphicElement.scale(self.containerSpacing)

        if elements != {}:
            size = max(0, min(width, (height + spacing) / len(elements) - spacing))

            for index, element in enumerate(elements.values()):
                element.move_widget(((width - size) / 2, index * (size + spacing), size, size))

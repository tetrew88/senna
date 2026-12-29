"""extra import"""
import time

"""core imports"""
from globalValues import GRAPHIC_WIDGET_MAX_DEPTH
from globalValues import GRAPHIC_WIDGET_NAME
from globalValues import GRAPHIC_WIDGET_TOUCH_PAUSE
from classes.graphics.elements.inputs.graphicInput import GraphicInput
from classes.graphics.elements.containers.card import *

"""basic values"""
BASIC_DESCRIPTION = "instance of application widget"
BASIC_CLASS_DESCRIPTION = "card which shows the widget of an application"

class ApplicationWidget(Card):
    """
        card which shows the widget of an application: the application stays in its own program:

            example of use:
                client = WidgetClient(applicationDirectory="applications/music", readOnly=False)
                client.start()
                card = ApplicationWidget(elementName="music", cardTitle="Music", waitingText="Music is stopped", readOnly=False)
                card.set_widget_client(client)

                # to call regularly, for example with the repeat method of GraphicApplication
                card.refresh()

            the application gives the description of its widget, the card creates the same elements
            when the user touches one of them, the application receives the change, see receive_change of GraphicInput

            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                Card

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
                waitingText: str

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

                application widget informations:
                    waitingText: text shown when the application is stopped, or when it has no widget (str)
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
                    cardTitle: title of the card (str)
                    cardLightColor: color of the light in the card (empty: no light) (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ApplicationWidget)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ApplicationWidget)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ApplicationWidget)
                    check_widget_conformity: method used for check if a received value can be the description of an element: the names of the elements, and those that it contains (return: bool)
                    is_same_structure: method used for know if two descriptions have the same elements: same names, same classes, same order (return: bool)
                    unlock_description: method used for get a description whose elements can be changed by the card (return: dict)

                check methods:
                    check_waitingText_conformity: method used for check the waitingText attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                client methods:
                    set_widget_client: method used for choose the program whose widget is shown (return: None)
                    get_widget_client: method used for get the link with the application (return: WidgetClient (None if set_widget_client was not called))
                    set_waiting_method: method used for choose the method called when the user touches waitingText, it receives the card (example: start the application) (return: bool (False if the value is not a method))
                    refresh: method used for show the last description given by the application, in the main thread of the program (return: bool (True if the card changed))
                    show_description: method used for show the elements described by the application (return: bool (False if the class is locked, or if the description is not conform: waitingText is then shown))
                    replace_content: method used for replace all the elements of the card (return: bool (False if the description is not conform))
                    create_waiting_element: method used for create the element shown when there is no widget: a text, or a button if the program can do something (return: GraphicElement)
                    listen_elements: method used for give the touches of the user to the application (return: None)
                    send_change: method called when the user touches an element of the widget (return: None)
                    change_elements: method used for give to an element, and to those that it contains, their changed values (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # link with the application and last description shown, never saved
    _widgetClient = None
    _receivedDescription = {}
    _shownDescription = {}
    _shownText = ""
    _waitingMethod = None
    _isRefreshed = False
    _touchedElement = None
    _touchTime = 0

    def __init__(self, waitingText: str = "", cardTitle: str = "", cardLightColor: str = "", containerColumns: int = 1, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ApplicationWidget", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ApplicationWidget", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Card.__init__(self,
                          cardTitle=cardTitle,
                          cardLightColor=cardLightColor,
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

            if self.check_attribute_type_conformity(waitingText, str):
                self._waitingText = waitingText
            else:
                raise TypeError("waitingText must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_widget_conformity(description: dict, depth: int = GRAPHIC_WIDGET_MAX_DEPTH):
        """
            method used for check if a received value can be the description of an element: the names of the elements, and those that it contains
            (depth: number of containers which can be one in the other)

                return:
                    bool
        """
        descriptionIsConform = False

        if depth > 0 and ApplicationWidget.check_attribute_type_conformity(description, dict):
            elements = description.get("containerElements", [])

            if (ApplicationWidget.check_attribute_type_conformity(description.get("className"), str)
                    and ApplicationWidget.check_attribute_type_conformity(description.get("elementName"), str)
                    and ApplicationWidget.check_attribute_type_conformity(elements, list)):
                descriptionIsConform = all([ApplicationWidget.check_widget_conformity(element, depth - 1) for element in elements])

        return descriptionIsConform

    @staticmethod
    def is_same_structure(oldData: dict, newData: dict):
        """
            method used for know if two descriptions have the same elements: same names, same classes, same order

                return:
                    bool
        """
        oldElements = oldData.get("containerElements", [])
        newElements = newData.get("containerElements", [])
        structureIsSame = oldData.get("className") == newData.get("className") and len(oldElements) == len(newElements)

        if structureIsSame:
            for oldElement, newElement in zip(oldElements, newElements):
                if oldElement.get("elementName") != newElement.get("elementName") or ApplicationWidget.is_same_structure(oldElement, newElement) == False:
                    structureIsSame = False

        return structureIsSame

    @staticmethod
    def unlock_description(description: dict):
        """
            method used for get a description whose elements can be changed by the card
            (an element locked by the application stays locked in the application: it refuses the changes)

                return:
                    dict
        """
        newDescription = {**description, "readOnly": False}

        if "containerElements" in description:
            newDescription["containerElements"] = [ApplicationWidget.unlock_description(element) for element in description["containerElements"]]

        return newDescription

    ###Properties###
    @property
    def waitingText(self):
        return self._waitingText

    @waitingText.setter
    def waitingText(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._waitingText = value
                self.update_update_informations()
            else:
                raise TypeError("waitingText must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_waitingText_conformity(self):
        """
            method used for check the waitingText attribute conformity

                return:
                    bool
        """
        waitingTextIsConform = False

        if self.check_attribute_type_conformity(self.waitingText, str):
            waitingTextIsConform = True

        return waitingTextIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Card.check_attributes_conformity(self):
            if all([self.check_waitingText_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """client methods"""
    def set_widget_client(self, widgetClient):
        """
            method used for choose the program whose widget is shown

                return:
                    None
        """
        self._widgetClient = widgetClient

    def get_widget_client(self):
        """
            method used for get the link with the application

                return:
                    WidgetClient (None if set_widget_client was not called)
        """
        return self._widgetClient

    def set_waiting_method(self, waitingMethod):
        """
            method used for choose the method called when the user touches waitingText, it receives the card (example: start the application)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if waitingMethod is None or callable(waitingMethod):
            self._waitingMethod = waitingMethod
            success = True

        return success

    def refresh(self):
        """
            method used for show the last description given by the application, in the main thread of the program

                return:
                    bool (True if the card changed)
        """
        success = False

        if self._widgetClient is not None:
            description = self._widgetClient.get_description()

            if self._isRefreshed == False or description is not self._receivedDescription or (description == {} and self._shownText != self.waitingText):
                self._receivedDescription = description
                success = self.show_description(description)

        return success

    def show_description(self, description: dict):
        """
            method used for show the elements described by the application
            (same elements: only the changed values are changed, a finger on a slider is not disturbed)

                return:
                    bool (False if the class is locked, or if the description is not conform: waitingText is then shown)
        """
        success = False

        if self.readOnly == False:
            if ApplicationWidget.check_widget_conformity(description) == False:
                description = {}

            content = self.get_elements().get(GRAPHIC_WIDGET_NAME)
            structureIsSame = description != {} and self._shownDescription != {} and ApplicationWidget.is_same_structure(self._shownDescription, description)
            # a refused description is not read again before its next change
            self._shownDescription = description
            self._isRefreshed = True

            if structureIsSame and isinstance(content, GraphicContainer):
                self.change_elements(content, description)
                success = True
            else:
                success = self.replace_content(description)


        return success

    def replace_content(self, description: dict):
        """
            method used for replace all the elements of the card

                return:
                    bool (False if the description is not conform)
        """
        success = False
        content = None

        for name in self.get_elements():
            self.remove_element(name)

        if description != {}:
            # only the graphic elements known by the registry are created: a description never executes the code of the application
            content = GraphicElement.get_class_registry().create_instance_from_dict(ApplicationWidget.unlock_description(description), awaitedClass=GraphicContainer)

        if content is None:
            content = self.create_waiting_element()
        else:
            # the name and the size of the widget are chosen by the application, its place by the card
            self.elementColumns = content.elementColumns
            self.elementRows = content.elementRows
            content.update({"elementName": GRAPHIC_WIDGET_NAME, "elementColumns": 1, "elementRows": 1, "elementIsVisible": True})
            self.listen_elements(content, [])
            success = True

        self.add_element(content)

        return success

    def create_waiting_element(self):
        """
            method used for create the element shown when there is no widget: a text, or a button if the program can do something

                return:
                    GraphicElement
        """
        self._shownText = self.waitingText

        if self._waitingMethod is None:
            element = GraphicElement.get_element_class("Label")(elementName=GRAPHIC_WIDGET_NAME, displayText=self.waitingText, labelColor="quietText", labelAlignment="center", readOnly=False)
        else:
            element = GraphicElement.get_element_class("Button")(elementName=GRAPHIC_WIDGET_NAME, inputText=self.waitingText, readOnly=False)
            element.set_change_method(lambda value: QtTool.execute_method(self._waitingMethod, self))

        return element

    def listen_elements(self, container: GraphicContainer, path: list):
        """
            method used for give the touches of the user to the application
            (path: names of the containers which contain the element)

                return:
                    None
        """
        for name, element in container.get_elements().items():
            if isinstance(element, GraphicContainer):
                self.listen_elements(element, path + [name])
            elif isinstance(element, GraphicInput):
                # element, elementPath: the values of this turn, not those of the last one
                element.set_change_method(lambda value, element=element, elementPath=path + [name]: self.send_change(element, elementPath))

    def send_change(self, element: GraphicInput, path: list):
        """
            method called when the user touches an element of the widget

                return:
                    None
        """
        self._touchedElement = element
        self._touchTime = time.monotonic()

        if self._widgetClient is not None:
            self._widgetClient.send_change(path, element.get_change_value())

    def change_elements(self, element: GraphicElement, data: dict):
        """
            method used for give to an element, and to those that it contains, their changed values
            (an element just touched waits: the application does not know yet its last value, a slider would come back under the finger)

                return:
                    None
        """
        commonNames = [*MainClass.get_attributes_names(), "containerElements"]

        if element.elementName == GRAPHIC_WIDGET_NAME:
            commonNames += ["elementName", "elementColumns", "elementRows", "elementIsVisible"]

        if element is self._touchedElement and time.monotonic() - self._touchTime < GRAPHIC_WIDGET_TOUCH_PAUSE:
            # looked again at the next call of refresh
            self._isRefreshed = False
        else:
            changes = {name: value for name, value in data.items() if name not in commonNames and hasattr(element, name) and getattr(element, name) != value}

            if changes != {}:
                QtTool.execute_method(element.update, changes)

        for childData in data.get("containerElements", []):
            self.change_elements(element.get_elements()[childData["elementName"]], childData)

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
                for key in ["waitingText"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if Card.update(self, updateData):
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
            superData = Card.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'waitingText': self.waitingText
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
                    self.waitingText = data['waitingText']

                    if Card.from_dict(self, data):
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
            return (f"{Card.__str__(self)}\
                waitingText: {self.waitingText}\n")
        else:
            return NOT_CONFORM_TEXT

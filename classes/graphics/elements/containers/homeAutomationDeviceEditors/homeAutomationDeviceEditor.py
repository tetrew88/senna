"""extra import"""
import math

"""core imports"""
from globalValues import DEVICE_EDITOR_COLUMN_WIDTH
from globalValues import DEVICE_EDITOR_MAX_VALUES
from globalValues import DEVICE_EDITOR_ROW_HEIGHT
from globalValues import USER_RIGHT_MANAGE_DEVICES
from classes.graphics.elements.containers.elementGrid import *
from classes.homeAutomation.homeAutomationDevices.homeAutomationDevice import HomeAutomationDevice
from classes.tools.homeAutomationTools.homeAutomationDeviceTool import HomeAutomationDeviceTool

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device editor"
BASIC_CLASS_DESCRIPTION = "card where the user sees and changes all the values of a device"

class HomeAutomationDeviceEditor(ElementGrid):
    """
        card where the user sees and changes all the values of a device, each one with the right element (switch, slider, palette, list...):

            example of use:
                editor = HomeAutomationDeviceEditor(elementName="device", elementColumns=2, readOnly=False)
                editor.set_request_method(manager.request_value)
                editor.set_update_method(manager.update_device)
                editor.set_places(domicile.domicilePlaces)
                editor.set_place_method(window.place_elements)
                window.add_element(editor)
                editor.show_device(lamp)

            call show_device again at each event of the device (any thread can do it): only what changed is drawn again
            what the user is choosing or writing is never replaced, and the order is only sent at the end of the movement

            the user only changes what it is allowed to change: editor.set_right_method(application.is_allowed), see UserRightManager
            the editor never speaks to the device: the manager checks the order, and its protocol sends it
            a button shows all the settings: name, place, role... and the advanced values
            a device with several parts shows the values of each part

            (see HomeAutomationDeviceValueEditor for the line of one value)

            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                Card
                ElementGrid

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
                editorIsComplete: bool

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

                device editor informations:
                    editorIsComplete: allow to know if all the settings are shown: the attributes of the device (name, place...) and its advanced values (bool)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceEditor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceEditor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceEditor)

                check methods:
                    check_editorIsComplete_conformity: method used for check the editorIsComplete attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                program methods:
                    set_request_method: method used for choose the method called when the user changes a value: it receives the uuid of the device, the key and the new content (return: bool (False if the value is not a method))
                    set_update_method: method used for choose the method called when the user changes an attribute (name, place...): it receives the uuid of the device and {name of the attribute: new content} (return: bool (False if the value is not a method))
                    set_right_method: method used for choose the method which says if the user has a right: it receives the name of the right (return: bool (False if the value is not a method))
                    set_place_method: method used for choose the method called when the editor needs more or fewer rows: the window must place its elements again (return: bool (False if the value is not a method))
                    set_places: method used for choose the places proposed for the device (example: domicilePlaces of its domicile) (return: bool (False if the value is not a list))

                device methods:
                    show_device: method used for choose the device shown, and for show its new values: call it again at each event of the device, any thread can do it (return: bool (False if the class is locked or if the value is not a device))
                    get_device: method used for get the device shown (return: HomeAutomationDevice (None if nothing is shown))
                    get_shown_values: method used for choose the values of a device to show and their order, a mod can write it again (return: list (tuples (value, True if it is an attribute of the device)))
                    has_hidden_values: method used for know if the button which shows all the settings is useful (return: bool)
                    request_value: method called by the line of a value when the user changes it: the order is given to the program (return: bool (False if the order is refused))
                    change_attribute: method called by the line of an attribute when the user changes it: the change is given to the program (return: bool (False if the change is refused))

                display methods:
                    refresh: method used for show the values of the device: the lines which already exist are kept, only their content changes (return: None)
                    get_lines: method used for get all the values of the device and of its parts, in the order of the lines (return: list (tuples (device, value, True if it is an attribute of the device)))
                    get_line_method: method used for get the method called by a line when the user changes it (return: method (it receives the key and the new content))
                    get_shown_device: method used for find the device of a line: the device shown or one of its parts (return: HomeAutomationDevice (None if another device is shown now))
                    is_allowed: method used for know if the user has the right to change a line (return: bool)
                    can_be_changed: method used for know if the user can change a line now: an attribute is only in senna, a value needs a device which answers (return: bool)
                    get_state_elements: method used for get the line which explains why the device can not receive an order (return: list ([] if the device can receive an order))
                    get_label: method used for get a line of text which takes all the width: the old one is used again if it exists (return: Label)
                    get_all_values_switch: method used for get the button which shows all the settings, always at the same place: above the values (return: list ([] if nothing is hidden))
                    get_page_buttons: method used for get the buttons under the values, when they are on several pages (return: list of GraphicElement)
                    change_page: method called by the buttons of the pages (return: None)
                    show_all_values: method called by the button which shows all the settings (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the values of a part stay under its name
    keepsSections = True

    # device shown, places proposed for it, and methods of the program, never saved
    _device = None
    _places = None
    _requestMethod = None
    _updateMethod = None
    _rightMethod = None
    _placeMethod = None

    # page of values shown (0: first one), never saved
    _pageNumber = 0

    def __init__(self, editorIsComplete: bool = False, cardTitle: str = "", cardLightColor: str = "", containerColumns: int = 2, containerSpacing: int = 16, containerColumnWidth: int = DEVICE_EDITOR_COLUMN_WIDTH, containerRowHeight: int = DEVICE_EDITOR_ROW_HEIGHT, containerMaximumRowHeight: int = DEVICE_EDITOR_ROW_HEIGHT, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceEditor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceEditor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementGrid.__init__(self,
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

            if self.check_attribute_type_conformity(editorIsComplete, bool):
                self._editorIsComplete = editorIsComplete
            else:
                raise TypeError("editorIsComplete must be bool")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def editorIsComplete(self):
        return self._editorIsComplete

    @editorIsComplete.setter
    def editorIsComplete(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._editorIsComplete = value
                self.update_update_informations()
            else:
                raise TypeError("editorIsComplete must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_editorIsComplete_conformity(self):
        """
            method used for check the editorIsComplete attribute conformity

                return:
                    bool
        """
        editorIsCompleteIsConform = False

        if self.check_attribute_type_conformity(self.editorIsComplete, bool):
            editorIsCompleteIsConform = True

        return editorIsCompleteIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ElementGrid.check_attributes_conformity(self):
            if all([self.check_editorIsComplete_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """program methods"""
    def set_request_method(self, requestMethod):
        """
            method used for choose the method called when the user changes a value: it receives the uuid of the device, the key and the new content
            (example: request_value of HomeAutomationDeviceManager; it returns False if the order is refused)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if requestMethod is None or callable(requestMethod):
            self._requestMethod = requestMethod
            success = True

        return success

    def set_update_method(self, updateMethod):
        """
            method used for choose the method called when the user changes an attribute (name, place...): it receives the uuid of the device and {name of the attribute: new content}
            (example: update_device of HomeAutomationDeviceManager; None: the attributes are not shown)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if updateMethod is None or callable(updateMethod):
            self._updateMethod = updateMethod
            success = True

        return success

    def set_right_method(self, rightMethod):
        """
            method used for choose the method which says if the user has a right: it receives the name of the right
            (example: is_allowed of the application; None: the user can change everything. It must answer True, another answer is a refusal)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if rightMethod is None or callable(rightMethod):
            self._rightMethod = rightMethod
            success = True

        return success

    def set_place_method(self, placeMethod):
        """
            method used for choose the method called when the editor needs more or fewer rows: the window must place its elements again
            (example: place_elements of GraphicWindow)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if placeMethod is None or callable(placeMethod):
            self._placeMethod = placeMethod
            success = True

        return success

    def set_places(self, places: list):
        """
            method used for choose the places proposed for the device (example: domicilePlaces of its domicile)
            (None: the editor does not propose to move the device)

                return:
                    bool (False if the value is not a list)
        """
        success = False

        if places is None or self.check_attribute_type_conformity(places, list):
            self._places = places
            success = True

        return success

    """device methods"""
    def show_device(self, device: HomeAutomationDevice):
        """
            method used for choose the device shown, and for show its new values: call it again at each event of the device, any thread can do it
            (None: no device is shown)

                return:
                    bool (False if the class is locked or if the value is not a device)
        """
        success = False

        if self.readOnly == False and (device is None or self.check_attribute_type_conformity(device, HomeAutomationDevice)):
            # only the thread of the window can change the elements
            if QtTool.is_application_created() and QtTool.is_window_thread() == False:
                success = QtTool.call_in_window(self.show_device, device)
            else:
                if device is None or self._device is None or device.uuid != self._device.uuid:
                    self._pageNumber = 0

                self._device = device
                self.refresh()
                success = True

        return success

    def get_device(self):
        """
            method used for get the device shown

                return:
                    HomeAutomationDevice (None if nothing is shown)
        """
        return self._device

    def get_shown_values(self, device: HomeAutomationDevice):
        """
            method used for choose the values of a device to show and their order, a mod can write it again
            (first the values that the user can change, then the ones which are only read, the attributes, and the advanced values)

                return:
                    list (tuples (value, True if it is an attribute of the device))
        """
        shownValues = []

        for isAdvanced in [False, True]:
            # between the two: the daily values stay at the top
            if isAdvanced and self.editorIsComplete and self._updateMethod is not None:
                shownValues += [(value, True) for value in device.get_attributes_values(self._places)]

            for isWritable in [True, False]:
                for value in device.homeAutomationDeviceValues:
                    if value.homeAutomationDeviceValueIsAdvanced == isAdvanced and value.homeAutomationDeviceValueIsWritable == isWritable:
                        if isAdvanced == False or self.editorIsComplete:
                            shownValues.append((value, False))

        return shownValues

    def has_hidden_values(self):
        """
            method used for know if the button which shows all the settings is useful

                return:
                    bool
        """
        devices = [self._device] + HomeAutomationDeviceTool.get_device_parts(self._device)

        return self._updateMethod is not None or any(value.homeAutomationDeviceValueIsAdvanced for device in devices for value in device.homeAutomationDeviceValues)

    def request_value(self, deviceUuid: str, key: str, content):
        """
            method called by the line of a value when the user changes it: the order is given to the program

                return:
                    bool (False if the order is refused)
        """
        success = False

        if self._requestMethod is not None and self.is_allowed(self.get_shown_device(deviceUuid), False):
            success = self._requestMethod(deviceUuid, key, content) is not False

        return success

    def change_attribute(self, deviceUuid: str, attributeName: str, content):
        """
            method called by the line of an attribute when the user changes it: the change is given to the program

                return:
                    bool (False if the change is refused)
        """
        success = False

        if self._updateMethod is not None and self.is_allowed(self.get_shown_device(deviceUuid), True):
            success = self._updateMethod(deviceUuid, {attributeName: content}) is not False

        # the name of the device is also the title of the card
        if success:
            self.refresh()

        return success

    """display methods"""
    def refresh(self):
        """
            method used for show the values of the device: the lines which already exist are kept, only their content changes

                return:
                    None
        """
        valueEditorClass = GraphicElement.get_element_class("HomeAutomationDeviceValueEditor")
        oldElements = self.get_elements()
        elements = []
        isDifferent = False
        title = valueEditorClass.get_text("noDevice")

        if self._device is not None:
            title = self._device.homeAutomationDeviceName
            lines = self.get_lines()
            pagesCount = max(1, math.ceil(len(lines) / DEVICE_EDITOR_MAX_VALUES))
            # a value can disappear from the device: the last page too
            self._pageNumber = min(self._pageNumber, pagesCount - 1)
            shownDevice = self._device
            elements = self.get_state_elements(oldElements) + self.get_all_values_switch(oldElements)

            for device, value, isAttribute in lines[self._pageNumber * DEVICE_EDITOR_MAX_VALUES:(self._pageNumber + 1) * DEVICE_EDITOR_MAX_VALUES]:
                # a part has its own title, above its values
                if device is not shownDevice:
                    shownDevice = device

                    if device is not self._device:
                        elements.append(self.get_label(oldElements, f"part:{device.uuid}", device.homeAutomationDeviceName, "accent"))

                name = f"{device.uuid}:{value.homeAutomationDeviceValueKey}"
                valueEditor = oldElements.get(name)

                if valueEditor is None:
                    valueEditor = valueEditorClass(elementName=name, readOnly=False)
                    valueEditor.set_request_method(self.get_line_method(device.uuid, isAttribute))

                if valueEditor.show_value(value, self.can_be_changed(device, isAttribute)):
                    isDifferent = True

                elements.append(valueEditor)

            if lines == []:
                elements.append(self.get_label(oldElements, "noValue", valueEditorClass.get_text("noValue"), "quietText"))

            elements += self.get_page_buttons(oldElements, pagesCount)

        if title != self.cardTitle:
            self.cardTitle = title

        if [element.elementName for element in elements] != list(oldElements):
            self.replace_elements(elements)
            isDifferent = True
        elif isDifferent:
            self.place_elements()

        if isDifferent:
            QtTool.execute_method(self._placeMethod)

    def get_lines(self):
        """
            method used for get all the values of the device and of its parts, in the order of the lines

                return:
                    list (tuples (device, value, True if it is an attribute of the device))
        """
        lines = []

        for device in [self._device] + HomeAutomationDeviceTool.get_device_parts(self._device):
            lines += [(device, value, isAttribute) for value, isAttribute in self.get_shown_values(device)]

        return lines

    def get_line_method(self, deviceUuid: str, isAttribute: bool):
        """
            method used for get the method called by a line when the user changes it

                return:
                    method (it receives the key and the new content)
        """
        if isAttribute:
            lineMethod = lambda key, content: self.change_attribute(deviceUuid, key, content)
        else:
            lineMethod = lambda key, content: self.request_value(deviceUuid, key, content)

        return lineMethod

    def get_shown_device(self, deviceUuid: str):
        """
            method used for find the device of a line: the device shown or one of its parts

                return:
                    HomeAutomationDevice (None if another device is shown now)
        """
        shownDevice = None

        if self._device is not None:
            for device in [self._device] + HomeAutomationDeviceTool.get_device_parts(self._device):
                if device.uuid == deviceUuid:
                    shownDevice = device

        return shownDevice

    def is_allowed(self, device: HomeAutomationDevice, isAttribute: bool):
        """
            method used for know if the user has the right to change a line: the right depends on the device, its name and its place need another right

                return:
                    bool
        """
        isAllowed = self._rightMethod is None

        if isAllowed == False and device is not None:
            rightName = device.get_control_right()

            if isAttribute:
                rightName = USER_RIGHT_MANAGE_DEVICES

            # is True: an answer which is not clear never gives an access
            isAllowed = self._rightMethod(rightName) is True

        return isAllowed

    def can_be_changed(self, device: HomeAutomationDevice, isAttribute: bool):
        """
            method used for know if the user can change a line now: an attribute is only in senna, a value needs a device which answers

                return:
                    bool
        """
        return device.readOnly == False and (isAttribute or self._device.is_usable()) and self.is_allowed(device, isAttribute)

    def get_state_elements(self, oldElements: dict):
        """
            method used for get the line which explains why the device can not receive an order

                return:
                    list ([] if the device can receive an order)
        """
        valueEditorClass = GraphicElement.get_element_class("HomeAutomationDeviceValueEditor")
        elements = []

        if self._device.isActive == False:
            elements = [self.get_label(oldElements, "deviceState", valueEditorClass.get_text("disabled"), "error")]
        elif self._device.homeAutomationDeviceIsReachable == False:
            elements = [self.get_label(oldElements, "deviceState", valueEditorClass.get_text("unreachable"), "error")]

        return elements

    def get_label(self, oldElements: dict, name: str, text: str, color: str):
        """
            method used for get a line of text which takes all the width: the old one is used again if it exists

                return:
                    Label
        """
        valueEditorClass = GraphicElement.get_element_class("HomeAutomationDeviceValueEditor")
        label = oldElements.get(name)

        if label is None:
            label = GraphicElement.get_element_class("Label")(elementName=name, labelColor=color, elementColumns=self.containerColumns, readOnly=False)

        valueEditorClass.change_element(label, "displayText", text)

        return label

    def get_all_values_switch(self, oldElements: dict):
        """
            method used for get the button which shows all the settings, always at the same place: above the values

                return:
                    list ([] if nothing is hidden)
        """
        valueEditorClass = GraphicElement.get_element_class("HomeAutomationDeviceValueEditor")
        elements = []

        if self.has_hidden_values():
            switch = oldElements.get("allValues")

            if switch is None:
                switch = GraphicElement.get_element_class("SwitchButton")(elementName="allValues", inputText=valueEditorClass.get_text("allValues"), elementColumns=self.containerColumns, readOnly=False)
                switch.set_change_method(self.show_all_values)

            valueEditorClass.change_element(switch, "switchIsOn", self.editorIsComplete)
            elements.append(switch)

        return elements

    def get_page_buttons(self, oldElements: dict, pagesCount: int):
        """
            method used for get the buttons under the values, when they are on several pages

                return:
                    list of GraphicElement
        """
        valueEditorClass = GraphicElement.get_element_class("HomeAutomationDeviceValueEditor")
        elements = []

        if pagesCount > 1:
            elements.append(self.get_label(oldElements, "page", valueEditorClass.get_text("page", self._pageNumber + 1, pagesCount), "quietText"))

            for name, step in [("previous", -1), ("next", 1)]:
                button = oldElements.get(name)

                if button is None:
                    button = GraphicElement.get_element_class("Button")(elementName=name, inputText=valueEditorClass.get_text(name), readOnly=False)
                    button.set_change_method(lambda buttonName, step=step: self.change_page(step))

                valueEditorClass.change_element(button, "elementIsEnabled", 0 <= self._pageNumber + step < pagesCount)
                elements.append(button)

        return elements

    def change_page(self, step: int):
        """
            method called by the buttons of the pages

                return:
                    None
        """
        self._pageNumber = max(0, self._pageNumber + step)
        self.refresh()

    def show_all_values(self, isComplete: bool):
        """
            method called by the button which shows all the settings

                return:
                    None
        """
        self.editorIsComplete = isComplete
        self._pageNumber = 0
        self.refresh()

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
                for key in ["editorIsComplete"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if ElementGrid.update(self, updateData):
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
            superData = ElementGrid.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'editorIsComplete': self.editorIsComplete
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
                    self.editorIsComplete = data['editorIsComplete']

                    if ElementGrid.from_dict(self, data):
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
            return (f"{ElementGrid.__str__(self)}\
                editorIsComplete: {self.editorIsComplete}\n")
        else:
            return NOT_CONFORM_TEXT

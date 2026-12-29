"""core imports"""
from globalValues import GRAPHIC_HANDLE_SIZE
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of slider"
BASIC_CLASS_DESCRIPTION = "line where the user chooses a value with the finger"

class Slider(GraphicInput):
    """
        line where the user chooses a value with the finger:

            the changeMethod receives the new value, during the movement of the finger

            example of use:
                slider = Slider(elementName="volume", sliderMaximum=50, sliderValue=20, readOnly=False)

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
                sliderValue: float
                sliderMinimum: float
                sliderMaximum: float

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

                slider informations:
                    sliderValue: value shown (float)
                    sliderMinimum: smallest value (float)
                    sliderMaximum: biggest value (float)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    inputText: text which explains the element to the user (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Slider)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Slider)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Slider)

                check methods:
                    check_sliderValue_conformity: method used for check the sliderValue attribute conformity (return: bool)
                    check_sliderMinimum_conformity: method used for check the sliderMinimum attribute conformity (return: bool)
                    check_sliderMaximum_conformity: method used for check the sliderMaximum attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                value methods:
                    get_percentage: method used for get the place of the value between the minimum and the maximum (return: float (from 0 to 100, 0 if the maximum is not bigger than the minimum))

                parts methods:
                    create_parts: method used for create the line, the part of the value and the handle (return: None)
                    place_parts: method used for place the handle at the place of the value (return: None)

                widget methods:
                    get_change_value: method used by a widget for get the value to send to the program of the application (return: int or float)
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the value is refused))

                touch methods:
                    on_press: method called when the finger arrives: the value does not change yet, the finger may want to scroll the window (return: None)
                    on_drag: method called at each movement: the value follows the finger if the movement began horizontally (return: None)
                    on_release: method called when the finger leaves the slider (return: None)
                    on_tap: method called after a short touch: the value goes under the finger (return: None)
                    choose_value: method used for calculate the value under the finger, and give it to the program if it changed (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # touch in progress, never saved
    _startPoint = None
    _isFollowing = False

    def __init__(self, sliderValue: float = 0, sliderMinimum: float = 0, sliderMaximum: float = 100, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Slider", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Slider", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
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

            if QtTool.check_number_conformity(sliderValue):
                if QtTool.check_number_conformity(sliderMinimum):
                    if QtTool.check_number_conformity(sliderMaximum):
                        self._sliderValue = sliderValue
                        self._sliderMinimum = sliderMinimum
                        self._sliderMaximum = sliderMaximum
                    else:
                        raise TypeError("sliderMaximum must be a number")
                else:
                    raise TypeError("sliderMinimum must be a number")
            else:
                raise TypeError("sliderValue must be a number")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def sliderValue(self):
        return self._sliderValue

    @sliderValue.setter
    def sliderValue(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._sliderValue = value
                self.update_update_informations()
            else:
                raise TypeError("sliderValue must be a number")
        else:
            raise PermissionError("readOnly class")

    @property
    def sliderMinimum(self):
        return self._sliderMinimum

    @sliderMinimum.setter
    def sliderMinimum(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._sliderMinimum = value
                self.update_update_informations()
            else:
                raise TypeError("sliderMinimum must be a number")
        else:
            raise PermissionError("readOnly class")

    @property
    def sliderMaximum(self):
        return self._sliderMaximum

    @sliderMaximum.setter
    def sliderMaximum(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._sliderMaximum = value
                self.update_update_informations()
            else:
                raise TypeError("sliderMaximum must be a number")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_sliderValue_conformity(self):
        """
            method used for check the sliderValue attribute conformity

                return:
                    bool
        """
        sliderValueIsConform = False

        if QtTool.check_number_conformity(self.sliderValue):
            sliderValueIsConform = True

        return sliderValueIsConform

    def check_sliderMinimum_conformity(self):
        """
            method used for check the sliderMinimum attribute conformity

                return:
                    bool
        """
        sliderMinimumIsConform = False

        if QtTool.check_number_conformity(self.sliderMinimum):
            sliderMinimumIsConform = True

        return sliderMinimumIsConform

    def check_sliderMaximum_conformity(self):
        """
            method used for check the sliderMaximum attribute conformity

                return:
                    bool
        """
        sliderMaximumIsConform = False

        if QtTool.check_number_conformity(self.sliderMaximum):
            sliderMaximumIsConform = True

        return sliderMaximumIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if all([self.check_sliderValue_conformity(),
                    self.check_sliderMinimum_conformity(),
                    self.check_sliderMaximum_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """value methods"""
    def get_percentage(self):
        """
            method used for get the place of the value between the minimum and the maximum

                return:
                    float (from 0 to 100, 0 if the maximum is not bigger than the minimum)
        """
        percentage = 0.0

        if self.sliderMaximum > self.sliderMinimum:
            percentage = (self.sliderValue - self.sliderMinimum) / (self.sliderMaximum - self.sliderMinimum) * 100

        return min(100.0, max(0.0, percentage))

    """parts methods"""
    def create_parts(self):
        """
            method used for create the line, the part of the value and the handle

                return:
                    None
        """
        self.add_part("track", "BackgroundPart", partColor="track")
        self.add_part("value", "BackgroundPart", partColor="accent")
        self.add_part("handle", "CirclePart")

    def place_parts(self, width, height):
        """
            method used for place the handle at the place of the value

                return:
                    None
        """
        handleSize = min(GraphicElement.scale(GRAPHIC_HANDLE_SIZE), width, height)
        lineHeight = handleSize / 3
        top = (height - lineHeight) / 2
        handleLeft = (width - handleSize) * self.get_percentage() / 100

        self.get_part("track").update({"elementArea": [0, top, width, lineHeight], "partRadius": lineHeight / 2})
        self.get_part("value").update({"elementArea": [0, top, handleLeft + handleSize / 2, lineHeight], "partRadius": lineHeight / 2})
        self.get_part("handle").update({"elementArea": [handleLeft, (height - handleSize) / 2, handleSize, handleSize]})

    """widget methods"""
    def get_change_value(self):
        """
            method used by a widget for get the value to send to the program of the application

                return:
                    int or float
        """
        return self.sliderValue

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the value is refused)
        """
        success = False

        if self.readOnly == False and QtTool.check_number_conformity(value):
            # a value out of the limits never reaches the program
            self.sliderValue = min(self.sliderMaximum, max(self.sliderMinimum, value))
            self.give_change(self.sliderValue)
            success = True

        return success

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives: the value does not change yet, the finger may want to scroll the window

                return:
                    None
        """
        self._startPoint = point

    def on_drag(self, point: tuple):
        """
            method called at each movement: the value follows the finger if the movement began horizontally

                return:
                    None
        """
        if self._startPoint is not None and self._isFollowing == False:
            self._isFollowing = abs(point[0] - self._startPoint[0]) >= abs(point[1] - self._startPoint[1])
            # the direction is chosen only one time, at the beginning of the movement
            self._startPoint = None

        if self._isFollowing:
            self.choose_value(point)

    def on_release(self, point: tuple):
        """
            method called when the finger leaves the slider

                return:
                    None
        """
        self._startPoint = None
        self._isFollowing = False

    def on_tap(self, point: tuple):
        """
            method called after a short touch: the value goes under the finger

                return:
                    None
        """
        self.choose_value(point)

    def choose_value(self, point: tuple):
        """
            method used for calculate the value under the finger, and give it to the program if it changed

                return:
                    None
        """
        width, height = QtTool.get_widget_size(self.get_widget())
        handleSize = min(GraphicElement.scale(GRAPHIC_HANDLE_SIZE), width, height)

        if self.readOnly == False and width > handleSize:
            ratio = min(1, max(0, (point[0] - handleSize / 2) / (width - handleSize)))
            value = self.sliderMinimum + (self.sliderMaximum - self.sliderMinimum) * ratio

            if value != self.sliderValue:
                self.sliderValue = value
                self.give_change(value)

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
                for key in ["sliderValue", "sliderMinimum", "sliderMaximum"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicInput.update(self, updateData):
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
            superData = GraphicInput.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'sliderValue': self.sliderValue,
                    'sliderMinimum': self.sliderMinimum,
                    'sliderMaximum': self.sliderMaximum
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
                    self.sliderValue = data['sliderValue']
                    self.sliderMinimum = data['sliderMinimum']
                    self.sliderMaximum = data['sliderMaximum']

                    if GraphicInput.from_dict(self, data):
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
            return (f"{GraphicInput.__str__(self)}\
                sliderValue: {self.sliderValue}\n\
                sliderMinimum: {self.sliderMinimum}\n\
                sliderMaximum: {self.sliderMaximum}\n")
        else:
            return NOT_CONFORM_TEXT

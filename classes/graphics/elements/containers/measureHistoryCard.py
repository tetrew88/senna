"""extra import"""
import time
from datetime import datetime
from datetime import timezone

"""core imports"""
from globalValues import MEASURE_HISTORY_CARD_COLUMN_WIDTH
from globalValues import MEASURE_HISTORY_CARD_CURVE_ROWS
from globalValues import MEASURE_HISTORY_CARD_INTERVAL
from globalValues import MEASURE_HISTORY_CARD_ROW_HEIGHT
from globalValues import MEASURE_HISTORY_PERIODS
from globalValues import MEASURE_HISTORY_TEXTS
from globalValues import MEASURE_HISTORY_WORDS
from globalValues import SECONDS_PER_DAY
from classes.graphics.elements.containers.elementGrid import *
from classes.graphics.elements.inputs.curve import Curve
from classes.measureHistories.measureHistory import MeasureHistory
from classes.measureHistories.measureHistoryManager import MeasureHistoryManager

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history card"
BASIC_CLASS_DESCRIPTION = "card which shows the past of a sensor or of a room"

class MeasureHistoryCard(ElementGrid):
    """
        card which shows the past of a sensor or of a room: the curve of a measure, its last value, its minimum, its average and its maximum:

            the user chooses the measure (temperature, humidity...) and the period, and touches the curve for read the value of a moment

            example of use:
                card = MeasureHistoryCard(elementName="history", elementColumns=2, readOnly=False)
                card.set_history_manager(historyManager)
                card.set_place_method(window.place_elements)
                window.add_element(card)
                card.show_place(room.placeId, room.placeName)

            while it is shown, the card reads the new measures by itself
            the card knows nothing of the home automation: a source can be a sensor, but also a program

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

                element grid informations:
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
                    get_text: method used for get a text shown to the user, a daughter can write it again (example: other language) (return: str)
                    get_measure_text: method used for get the name of a measure for the user, a daughter can write it again: a type unknown by the core is shown as it is (return: str)
                    get_periods: method used for get the periods proposed to the user, a daughter can write it again (return: list of {"value": duration in seconds, "name": text})
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryCard)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryCard)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryCard)

                program methods:
                    set_history_manager: method used for choose the history read by the card (return: bool (False if the value is not a MeasureHistoryManager))
                    set_place_method: method used for choose the method called when the card needs more or fewer rows: the window must place its elements again (return: bool (False if the value is not a method))

                show methods:
                    show_source: method used for show the history of a source (example: uuid of a sensor), any thread can do it (return: bool (False if the class is locked or if a value is not conform))
                    show_place: method used for show the history of a room or of an exterior, calculated from its sensors, any thread can do it (return: bool (False if the class is locked or if a value is not conform))
                    show_history: method used by show_source and show_place for choose what is shown: the measure and the period chosen by the user stay chosen (return: bool (False if the class is locked or if a value is not conform))

                measure methods:
                    get_measures: method used for get the measures of the source or of the place: the ones known by the core first, in the order of their texts (return: list(str))
                    get_measure_type: method used for get the measure shown: the one chosen by the user, or the first one (return: str ("" if nothing was measured))
                    get_period: method used for get the duration of the period shown: the one chosen by the user, or the first one (return: int (in seconds))
                    read_history: method used for read a period in the history (return: MeasureHistory (None if it can not be read))

                choice methods:
                    choose_measure: method used for show another measure, called when the user touches its name (return: bool (False if the class is locked or if the measure is unknown))
                    choose_period: method used for show another period, called when the user touches its name (return: bool (False if the class is locked or if the period is not proposed))

                widget methods:
                    create_widget: method used for show the card, then read the new measures regularly (return: QtDrawnWidget (None if the widget can not be created))
                    remove_widget: method used for remove the card from the window, and stop its readings (return: bool (False if the card has no widget))

                place methods:
                    get_columns_count: method used for know how many columns can be shown: never 3, the four values would not be aligned (return: int)

                display methods:
                    refresh_if_needed: method called by the timer: a hidden card reads nothing, and a long period, which moves slowly, is not read each time (return: None)
                    refresh: method used for read the history and show it: the elements which already exist are kept, any thread can do it (return: bool (False if the class is locked))
                    show_elements: method used by refresh for put the title, the choices, the curve and the values in the card (return: None)
                    get_choices: method used for get a list of choices: the old one is used again if it exists (return: ChoiceInput)
                    get_curve: method used for get the curve: the old one is used again if it exists, without measure it explains why (return: Curve)
                    get_values_texts: method used for get the last value, the minimum, the average and the maximum of the period (return: dict ({name: text}))
                    get_label: method used for get a line of text: the old one is used again if it exists (return: Label)
    """

    # the choices stay over the curve, in their order
    keepsSections = True

    # history read by the card and method of the program, never saved
    _historyManager = None
    _placeMethod = None

    # source or place shown ("": none), and its name for the user, never saved
    _sourceId = ""
    _placeId = ""
    _shownName = ""

    # choices of the user ("" and None: the first ones), never saved
    _measureType = ""
    _period = None

    # timer which reads the new measures, moment of the next reading, never saved
    _timer = None
    _nextReadingTime = 0

    def __init__(self, cardTitle: str = "", cardLightColor: str = "", containerColumns: int = 4, containerSpacing: int = 12, containerColumnWidth: int = MEASURE_HISTORY_CARD_COLUMN_WIDTH, containerRowHeight: int = MEASURE_HISTORY_CARD_ROW_HEIGHT, containerMaximumRowHeight: int = MEASURE_HISTORY_CARD_ROW_HEIGHT, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryCard", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryCard", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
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

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_text(name: str, *values):
        """
            method used for get a text shown to the user, a daughter can write it again (example: other language)
            (values: put in place of the {} of the text)

                return:
                    str
        """
        return MEASURE_HISTORY_TEXTS[name].format(*values)

    @staticmethod
    def get_measure_text(measureType: str):
        """
            method used for get the name of a measure for the user, a daughter can write it again: a type unknown by the core is shown as it is

                return:
                    str
        """
        return MEASURE_HISTORY_WORDS.get(measureType, measureType)

    @staticmethod
    def get_periods():
        """
            method used for get the periods proposed to the user, a daughter can write it again

                return:
                    list of {"value": duration in seconds, "name": text}
        """
        return [dict(period) for period in MEASURE_HISTORY_PERIODS]

    ###methods###
    """program methods"""
    def set_history_manager(self, historyManager: MeasureHistoryManager):
        """
            method used for choose the history read by the card

                return:
                    bool (False if the value is not a MeasureHistoryManager)
        """
        success = False

        if historyManager is None or self.check_attribute_type_conformity(historyManager, MeasureHistoryManager):
            self._historyManager = historyManager
            success = True

        return success

    def set_place_method(self, placeMethod):
        """
            method used for choose the method called when the card needs more or fewer rows: the window must place its elements again
            (example: place_elements of GraphicWindow)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if placeMethod is None or callable(placeMethod):
            self._placeMethod = placeMethod
            success = True

        return success

    """show methods"""
    def show_source(self, sourceId: str, name: str = ""):
        """
            method used for show the history of a source (example: uuid of a sensor), any thread can do it
            (name: written in the title)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        return self.show_history(sourceId, "", name)

    def show_place(self, placeId: str, name: str = ""):
        """
            method used for show the history of a room or of an exterior, calculated from its sensors, any thread can do it
            (name: written in the title)

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        return self.show_history("", placeId, name)

    def show_history(self, sourceId: str, placeId: str, name: str):
        """
            method used by show_source and show_place for choose what is shown: the measure and the period chosen by the user stay chosen

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and all(self.check_attribute_type_conformity(value, str) for value in [sourceId, placeId, name]):
            self._sourceId = sourceId
            self._placeId = placeId
            self._shownName = name
            success = self.refresh()

        return success

    """measure methods"""
    def get_measures(self):
        """
            method used for get the measures of the source or of the place: the ones known by the core first, in the order of their texts

                return:
                    list(str)
        """
        measures = []

        if self._historyManager is not None:
            if self._placeId != "":
                measures = self._historyManager.get_place_measures(self._placeId)
            else:
                measures = self._historyManager.get_source_measures(self._sourceId)

        knownMeasures = [measureType for measureType in MEASURE_HISTORY_WORDS if measureType in measures]

        return knownMeasures + [measureType for measureType in measures if measureType not in knownMeasures]

    def get_measure_type(self):
        """
            method used for get the measure shown: the one chosen by the user, or the first one

                return:
                    str ("" if nothing was measured)
        """
        measures = self.get_measures()
        measureType = self._measureType

        if measureType not in measures:
            measureType = next(iter(measures), "")

        return measureType

    def get_period(self):
        """
            method used for get the duration of the period shown: the one chosen by the user, or the first one

                return:
                    int (in seconds)
        """
        durations = [period["value"] for period in self.get_periods()]
        period = self._period

        if period not in durations:
            period = durations[0]

        return period

    def read_history(self, measureType: str, endTime, duration):
        """
            method used for read a period in the history

                return:
                    MeasureHistory (None if it can not be read)
        """
        history = None
        startDatetime = datetime.fromtimestamp(endTime - duration, timezone.utc)
        endDatetime = datetime.fromtimestamp(endTime, timezone.utc)

        if self._historyManager is not None:
            if self._placeId != "":
                history = self._historyManager.get_place_history(self._placeId, measureType, startDatetime, endDatetime)
            else:
                history = self._historyManager.get_history(self._sourceId, measureType, startDatetime, endDatetime)

        return history

    """choice methods"""
    def choose_measure(self, measureType: str):
        """
            method used for show another measure, called when the user touches its name

                return:
                    bool (False if the class is locked or if the measure is unknown)
        """
        success = False

        if self.readOnly == False and measureType in self.get_measures():
            self._measureType = measureType
            success = self.refresh()

        return success

    def choose_period(self, period: int):
        """
            method used for show another period, called when the user touches its name
            (period: duration in seconds, one of get_periods)

                return:
                    bool (False if the class is locked or if the period is not proposed)
        """
        success = False

        if self.readOnly == False and period in [proposedPeriod["value"] for proposedPeriod in self.get_periods()]:
            self._period = period
            success = self.refresh()

        return success

    """widget methods"""
    def create_widget(self, parentWidget=None):
        """
            method used for show the card, then read the new measures regularly

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        widget = ElementGrid.create_widget(self, parentWidget)

        if widget is not None:
            self._timer = QtTool.start_timer(self.refresh_if_needed, MEASURE_HISTORY_CARD_INTERVAL)

        return widget

    def remove_widget(self):
        """
            method used for remove the card from the window, and stop its readings

                return:
                    bool (False if the card has no widget)
        """
        QtTool.stop_timer(self._timer)
        self._timer = None

        return ElementGrid.remove_widget(self)

    """place methods"""
    def get_columns_count(self, width):
        """
            method used for know how many columns can be shown: never 3, the four values would not be aligned

                return:
                    int
        """
        columnsCount = ElementGrid.get_columns_count(self, width)

        if columnsCount == 3:
            columnsCount = 2

        return columnsCount

    """display methods"""
    def refresh_if_needed(self):
        """
            method called by the timer: a hidden card reads nothing, and a long period, which moves slowly, is not read each time

                return:
                    None
        """
        if QtTool.is_widget_visible(self.get_widget()) and time.monotonic() >= self._nextReadingTime:
            self.refresh()

    def refresh(self):
        """
            method used for read the history and show it: the elements which already exist are kept, any thread can do it

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            # only the thread of the window can change the elements
            if QtTool.is_application_created() and QtTool.is_window_thread() == False:
                success = QtTool.call_in_window(self.refresh)
            else:
                self.show_elements()
                success = True

        return success

    def show_elements(self):
        """
            method used by refresh for put the title, the choices, the curve and the values in the card

                return:
                    None
        """
        oldElements = self.get_elements()
        measures = self.get_measures()
        measureType = self.get_measure_type()
        period = self.get_period()
        endTime = time.time()
        history = self.read_history(measureType, endTime, period)
        title = self.get_text("title")

        if self._shownName != "":
            title = self.get_text("namedTitle", self._shownName)

        self.change_element(self, "cardTitle", title)
        elements = []

        # only one measure: there is nothing to choose
        if len(measures) > 1:
            choices = [{"value": choiceType, "name": self.get_measure_text(choiceType)} for choiceType in measures]
            elements.append(self.get_choices(oldElements, "measures", choices, measureType, self.choose_measure))

        elements.append(self.get_choices(oldElements, "periods", self.get_periods(), period, self.choose_period))
        elements.append(self.get_curve(oldElements, history, measures, endTime, period))

        for name, text in self.get_values_texts(history, measureType, endTime, period).items():
            elements.append(self.get_label(oldElements, name, text))

        if [element.elementName for element in elements] != list(oldElements):
            self.replace_elements(elements)
            QtTool.execute_method(self._placeMethod)

        # a point of one day does not change each minute
        pointDuration = 0

        if history is not None:
            pointDuration = history.measureHistoryPointDuration

        self._nextReadingTime = time.monotonic() + max(MEASURE_HISTORY_CARD_INTERVAL / 2, pointDuration / 10)

    def get_choices(self, oldElements: dict, name: str, choices: list, chosenValue, method):
        """
            method used for get a list of choices: the old one is used again if it exists

                return:
                    ChoiceInput
        """
        choiceInput = oldElements.get(name)

        if choiceInput is None:
            choiceInput = GraphicElement.get_element_class("ChoiceInput")(elementName=name, elementColumns=self.containerColumns, readOnly=False)
            choiceInput.set_change_method(method)

        self.change_element(choiceInput, "inputChoices", choices)
        self.change_element(choiceInput, "choiceValue", chosenValue)

        return choiceInput

    def get_curve(self, oldElements: dict, history: MeasureHistory, measures: list, endTime, period):
        """
            method used for get the curve: the old one is used again if it exists, without measure it explains why

                return:
                    Curve
        """
        curve = oldElements.get("curve")
        message = self.get_text("noMeasure")

        if curve is None:
            curve = GraphicElement.get_element_class("Curve")(elementName="curve", elementColumns=self.containerColumns, elementRows=MEASURE_HISTORY_CARD_CURVE_ROWS, readOnly=False)

        if history is None:
            message = self.get_text("notAvailable")
            curve.show_history(MeasureHistory())
        else:
            if measures == []:
                message = self.get_text("noHistory")

            curve.show_history(history, endTime - period, endTime)

        self.change_element(curve, "inputText", message)

        return curve

    def get_values_texts(self, history: MeasureHistory, measureType: str, endTime, period):
        """
            method used for get the last value, the minimum, the average and the maximum of the period

                return:
                    dict ({name: text})
        """
        recentHistory = history
        unit = ""
        values = {"last": None, "minimum": None, "average": None, "maximum": None}

        # the last point of a long period is the average of a day: the last value is always read in the last 24 hours
        if period != SECONDS_PER_DAY:
            recentHistory = self.read_history(measureType, endTime, SECONDS_PER_DAY)

        if recentHistory is not None and recentHistory.get_last_point() is not None:
            values["last"] = recentHistory.get_last_point()["value"]
            unit = recentHistory.measureHistoryUnit

        if history is not None:
            unit = history.measureHistoryUnit
            values["minimum"] = history.get_minimum()
            values["average"] = history.get_average()
            values["maximum"] = history.get_maximum()

        texts = {}

        for name, value in values.items():
            valueText = self.get_text("unknown")

            if value is not None:
                valueText = f"{Curve.get_number_text(value)} {unit}".strip()

            texts[name] = self.get_text(name, valueText)

        return texts

    def get_label(self, oldElements: dict, name: str, text: str):
        """
            method used for get a line of text: the old one is used again if it exists

                return:
                    Label
        """
        label = oldElements.get(name)

        if label is None:
            label = GraphicElement.get_element_class("Label")(elementName=name, labelAlignment="center", readOnly=False)

        self.change_element(label, "displayText", text)

        return label

"""extra import"""
import math
from datetime import datetime
from datetime import timedelta

"""core imports"""
from globalValues import CURVE_CHOSEN_POINT_SIZE
from globalValues import CURVE_MAX_DATES
from globalValues import CURVE_MAX_LINES
from globalValues import GRAPHIC_LINE_HEIGHT
from globalValues import MEASURE_HISTORY_POINT_DURATION
from globalValues import SECONDS_PER_DAY
from classes.graphics.elements.inputs.graphicInput import *
from classes.measureHistories.measureHistory import MeasureHistory

"""basic values"""
BASIC_DESCRIPTION = "instance of curve"
BASIC_CLASS_DESCRIPTION = "curve of a measure: the finger shows the value of a moment"

class Curve(GraphicInput):
    """
        curve of a measure: the time from left to right, the values from bottom to top

            the finger on the curve shows the value of a moment, the changeMethod receives its time (number of seconds since 1970, in UTC)
            a period without measure is a hole in the curve: the curve never invents a value
            the pale area behind the line goes from the smallest to the biggest measure of each point
            inputText is shown in the middle when there is no point
            the hours and the dates are in the local time of the computer

            example of use:
                curve = Curve(elementName="temperature", elementColumns=3, readOnly=False)
                curve.show_history(manager.get_history(sensor.uuid, MEASURE_SENSOR_TEMPERATURE))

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

                curvePoints: list
                curveStart: float
                curveEnd: float
                curvePointDuration: int
                curveUnit: str
                curveColor: str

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

                graphic input informations:
                    inputText: text which explains the element to the user (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)

                curve informations:
                    curvePoints: points of the curve, the oldest first, see MeasureHistory (list)
                    curveStart: beginning of the period, number of seconds since 1970 in UTC (0: the first point) (float)
                    curveEnd: end of the period, number of seconds since 1970 in UTC (0: the last point) (float)
                    curvePointDuration: duration of each point, in seconds: a longer time between two points is a hole (int)
                    curveUnit: unit written after the values: "°C", "%"... (str)
                    curveColor: color of the line: name of a color of the theme, or #rrggbb (str)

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
                    get_value_step: method used for choose the distance between two horizontal lines: 1, 2 or 5, or these numbers multiplied or divided by 10, 100... (return: float)
                    get_value_marks: method used for get the values written on the left of the curve: the first one is under the minimum, the last one over the maximum (return: list of (value, text) (from 2 to CURVE_MAX_LINES values))
                    get_date_marks: method used for get the hours or the dates written under the curve, in the local time: round hours, days or months (return: list of (time, text) ([] if the period is not a real one))
                    get_days_dates: method used by get_date_marks for get the round hours or the days of a period, counted from the midnight of the first day (return: list(datetime))
                    get_months_dates: method used by get_date_marks for get the first days of the months of a long period (return: list(datetime))
                    get_number_text: method used for write a measure for the user: 2 decimals maximum, without useless zero (return: str)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Curve)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Curve)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Curve)

                check methods:
                    check_curvePoints_conformity: method used for check the curvePoints attribute conformity (return: bool)
                    check_curveStart_conformity: method used for check the curveStart attribute conformity (return: bool)
                    check_curveEnd_conformity: method used for check the curveEnd attribute conformity (return: bool)
                    check_curvePointDuration_conformity: method used for check the curvePointDuration attribute conformity (return: bool)
                    check_curveUnit_conformity: method used for check the curveUnit attribute conformity (return: bool)
                    check_curveColor_conformity: method used for check the curveColor attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                history methods:
                    show_history: method used for show a history in place of the old one, the moment chosen by the user stays chosen if it is still in the period (return: bool (False if the class is locked or if a value is not conform))
                    get_period: method used for get the period shown: the one chosen by the program, or the one of the points (return: tuple (beginning, end) (None if there is nothing to show))
                    get_visible_points: method used for get the points which are in the period shown (return: list(dict))
                    get_point_time: method used for get the moment where a point is drawn: the middle of its duration, never after the end of the period (return: int or float)

                choice methods:
                    get_chosen_point: method used for get the point chosen with the finger (return: dict (None if nothing is chosen))
                    choose_time: method used for choose the point which contains a moment, or the nearest one if the moment is in a hole (return: bool (False if the class is locked or if there is no point))
                    get_point_text: method used for get the text of a point: its value, its limits if they are different, and its date (return: str)

                parts methods:
                    create_parts: method used for create the horizontal lines and their values, the dates, the curve and the chosen point (return: None)
                    place_parts: method used for calculate the curve for the size of the element (return: None)
                    get_curve_area: method used for get the place of the curve: the values are on its left, the dates under it, and the chosen point over it (return: tuple)
                    get_value_text: method used for add the unit to a value written on the left of the curve (return: str)
                    get_text_width: method used for get the place taken by a small text (return: int or float)
                    get_place: method used for calculate the place of a value in the area of the curve (return: list ([x, y], in percentage of the area))
                    place_value_marks: method used for place the horizontal lines and their values, a small curve has fewer of them (return: None)
                    place_date_marks: method used for place the dates under the curve: a date which has no place is not written (return: None)
                    place_curve: method used for give the lines to the curve: a new line begins after each hole (return: None)
                    place_chosen_point: method used for place the vertical line, the circle and the text of the chosen point, its text stays in the element (return: None)

                widget methods:
                    get_change_value: method used by a widget for get the value to send to the program of the application (return: int or float (time of the chosen point, 0 if nothing is chosen))
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the value is refused))

                touch methods:
                    on_press: method called when the finger arrives: nothing is chosen yet, the finger may want to scroll the window (return: None)
                    on_drag: method called at each movement: the chosen point follows the finger if the movement began horizontally (return: None)
                    on_release: method called when the finger leaves the curve: the chosen point stays shown (return: None)
                    on_tap: method called after a short touch: the point under the finger is chosen (return: None)
                    choose_point: method used for choose the point of the curve which is under the finger (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # time of the moment chosen with the finger (None: nothing is chosen) and touch in progress, never saved
    _chosenTime = None
    _startPoint = None
    _isFollowing = False

    def __init__(self, curvePoints: list = None, curveStart: float = 0, curveEnd: float = 0, curvePointDuration: int = MEASURE_HISTORY_POINT_DURATION, curveUnit: str = "", curveColor: str = "accent", inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Curve", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Curve", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # None: a list written in the parameters would be shared by all the instances
            if curvePoints is None:
                curvePoints = []

            if MeasureHistory.check_points_conformity(curvePoints):
                if MeasureHistory.check_measure_conformity(curveStart) and curveStart >= 0:
                    if MeasureHistory.check_measure_conformity(curveEnd) and curveEnd >= 0:
                        if MeasureHistory.check_point_duration_conformity(curvePointDuration):
                            if self.check_attribute_type_conformity(curveUnit, str):
                                if GraphicElement.check_color_name_conformity(curveColor):
                                    self._curvePoints = curvePoints.copy()
                                    self._curveStart = curveStart
                                    self._curveEnd = curveEnd
                                    self._curvePointDuration = curvePointDuration
                                    self._curveUnit = curveUnit
                                    self._curveColor = curveColor
                                else:
                                    raise TypeError("curveColor must be the name of a color of the theme or #rrggbb")
                            else:
                                raise TypeError("curveUnit must be str")
                        else:
                            raise TypeError("curvePointDuration must be an int bigger than 0")
                    else:
                        raise TypeError("curveEnd must be a number, 0 or more")
                else:
                    raise TypeError("curveStart must be a number, 0 or more")
            else:
                raise TypeError('curvePoints must be a list of {"time", "value", "minimum", "maximum"}, the oldest first')

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_value_step(minimum, maximum):
        """
            method used for choose the distance between two horizontal lines: 1, 2 or 5, or these numbers multiplied or divided by 10, 100...

                return:
                    float
        """
        # smallest distance with which CURVE_MAX_LINES lines are enough, then the first round number which is bigger
        smallestStep = (maximum - minimum) / (CURVE_MAX_LINES - 1)
        power = math.floor(math.log10(smallestStep))
        steps = [number * 10.0 ** exponent for exponent in [power, power + 1] for number in [1, 2, 5]]
        # the last one is always big enough
        chosenStep = steps[-1]

        for step in reversed(steps):
            if math.ceil(maximum / step) - math.floor(minimum / step) + 1 <= CURVE_MAX_LINES:
                chosenStep = step

        return chosenStep

    @staticmethod
    def get_value_marks(minimum, maximum):
        """
            method used for get the values written on the left of the curve: the first one is under the minimum, the last one over the maximum

                return:
                    list of (value, text) (from 2 to CURVE_MAX_LINES values)
        """
        # a measure which never changes: a line in the middle of the curve
        if maximum - minimum <= abs(maximum) * 0.000001:
            margin = max(1, abs(maximum) * 0.05)
            minimum -= margin
            maximum += margin

        step = Curve.get_value_step(minimum, maximum)
        decimals = max(0, -math.floor(math.log10(step)))
        numbers = range(math.floor(minimum / step), math.ceil(maximum / step) + 1)

        # + 0.0: "-0" is never written
        return [(number * step, f"{round(number * step, decimals) + 0.0:.{decimals}f}") for number in numbers]

    @staticmethod
    def get_date_marks(startTime, endTime):
        """
            method used for get the hours or the dates written under the curve, in the local time: round hours, days or months

                return:
                    list of (time, text) ([] if the period is not a real one)
        """
        marks = []

        try:
            startDate = datetime.fromtimestamp(startTime)
            endDate = datetime.fromtimestamp(endTime)
            duration = endDate - startDate

            if duration <= timedelta(days=2):
                dates = Curve.get_days_dates(startDate, endDate, [timedelta(minutes=minutes) for minutes in [5, 15, 30, 60, 120, 180, 240, 360, 720]])
                dateFormat = "%H:%M"
            elif duration <= timedelta(days=60):
                dates = Curve.get_days_dates(startDate, endDate, [timedelta(days=days) for days in [1, 2, 5, 7, 10, 14]])
                dateFormat = "%d/%m"
            else:
                dates = Curve.get_months_dates(startDate, endDate)
                dateFormat = "%m/%Y"

            marks = [(date.timestamp(), date.strftime(dateFormat)) for date in dates]

        # a time too old or too far for the computer
        except (ValueError, OverflowError, OSError):
            marks = []

        return marks

    @staticmethod
    def get_days_dates(startDate: datetime, endDate: datetime, steps: list):
        """
            method used by get_date_marks for get the round hours or the days of a period, counted from the midnight of the first day
            (steps: durations proposed between two dates, the first one with which there are not too many dates is used)

                return:
                    list(datetime)
        """
        midnight = startDate.replace(hour=0, minute=0, second=0, microsecond=0)
        dates = []

        for step in steps:
            if dates == [] or len(dates) > CURVE_MAX_DATES:
                firstNumber = math.ceil((startDate - midnight) / step)
                lastNumber = math.floor((endDate - midnight) / step)
                dates = [midnight + number * step for number in range(firstNumber, lastNumber + 1)]

        return dates

    @staticmethod
    def get_months_dates(startDate: datetime, endDate: datetime):
        """
            method used by get_date_marks for get the first days of the months of a long period

                return:
                    list(datetime)
        """
        # number of the months since the year 0: january of the year 2 is the month 24
        firstMonth = startDate.year * 12 + startDate.month
        lastMonth = endDate.year * 12 + endDate.month - 1
        step = 1

        # 1, 2, 3, 6 or 12 months, then a number of years
        for proposedStep in [2, 3, 6, 12]:
            if (lastMonth - firstMonth) // step + 1 > CURVE_MAX_DATES:
                step = proposedStep

        while (lastMonth - firstMonth) // step + 1 > CURVE_MAX_DATES:
            step += 12

        firstMonth = math.ceil(firstMonth / step) * step

        return [datetime(month // 12, month % 12 + 1, 1) for month in range(firstMonth, lastMonth + 1, step)]

    @staticmethod
    def get_number_text(value):
        """
            method used for write a measure for the user: 2 decimals maximum, without useless zero

                return:
                    str
        """
        return f"{round(value, 2) + 0.0:.2f}".rstrip("0").rstrip(".")

    ###Properties###
    @property
    def curvePoints(self):
        # copy: only the setter changes the list
        return self._curvePoints.copy()

    @curvePoints.setter
    def curvePoints(self, value):
        if self.readOnly == False:
            if MeasureHistory.check_points_conformity(value):
                self._curvePoints = value.copy()
                self.update_update_informations()
            else:
                raise TypeError('curvePoints must be a list of {"time", "value", "minimum", "maximum"}, the oldest first')
        else:
            raise PermissionError("readOnly class")

    @property
    def curveStart(self):
        return self._curveStart

    @curveStart.setter
    def curveStart(self, value):
        if self.readOnly == False:
            if MeasureHistory.check_measure_conformity(value) and value >= 0:
                self._curveStart = value
                self.update_update_informations()
            else:
                raise TypeError("curveStart must be a number, 0 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def curveEnd(self):
        return self._curveEnd

    @curveEnd.setter
    def curveEnd(self, value):
        if self.readOnly == False:
            if MeasureHistory.check_measure_conformity(value) and value >= 0:
                self._curveEnd = value
                self.update_update_informations()
            else:
                raise TypeError("curveEnd must be a number, 0 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def curvePointDuration(self):
        return self._curvePointDuration

    @curvePointDuration.setter
    def curvePointDuration(self, value):
        if self.readOnly == False:
            if MeasureHistory.check_point_duration_conformity(value):
                self._curvePointDuration = value
                self.update_update_informations()
            else:
                raise TypeError("curvePointDuration must be an int bigger than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def curveUnit(self):
        return self._curveUnit

    @curveUnit.setter
    def curveUnit(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._curveUnit = value
                self.update_update_informations()
            else:
                raise TypeError("curveUnit must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def curveColor(self):
        return self._curveColor

    @curveColor.setter
    def curveColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._curveColor = value
                self.update_update_informations()
            else:
                raise TypeError("curveColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_curvePoints_conformity(self):
        """
            method used for check the curvePoints attribute conformity

                return:
                    bool
        """
        curvePointsIsConform = False

        if MeasureHistory.check_points_conformity(self._curvePoints):
            curvePointsIsConform = True

        return curvePointsIsConform

    def check_curveStart_conformity(self):
        """
            method used for check the curveStart attribute conformity

                return:
                    bool
        """
        curveStartIsConform = False

        if MeasureHistory.check_measure_conformity(self.curveStart) and self.curveStart >= 0:
            curveStartIsConform = True

        return curveStartIsConform

    def check_curveEnd_conformity(self):
        """
            method used for check the curveEnd attribute conformity

                return:
                    bool
        """
        curveEndIsConform = False

        if MeasureHistory.check_measure_conformity(self.curveEnd) and self.curveEnd >= 0:
            curveEndIsConform = True

        return curveEndIsConform

    def check_curvePointDuration_conformity(self):
        """
            method used for check the curvePointDuration attribute conformity

                return:
                    bool
        """
        curvePointDurationIsConform = False

        if MeasureHistory.check_point_duration_conformity(self.curvePointDuration):
            curvePointDurationIsConform = True

        return curvePointDurationIsConform

    def check_curveUnit_conformity(self):
        """
            method used for check the curveUnit attribute conformity

                return:
                    bool
        """
        curveUnitIsConform = False

        if self.check_attribute_type_conformity(self.curveUnit, str):
            curveUnitIsConform = True

        return curveUnitIsConform

    def check_curveColor_conformity(self):
        """
            method used for check the curveColor attribute conformity

                return:
                    bool
        """
        curveColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.curveColor):
            curveColorIsConform = True

        return curveColorIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if (self.check_curvePoints_conformity()
                    and self.check_curveStart_conformity()
                    and self.check_curveEnd_conformity()
                    and self.check_curvePointDuration_conformity()
                    and self.check_curveUnit_conformity()
                    and self.check_curveColor_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """history methods"""
    def show_history(self, history: MeasureHistory, startTime=0, endTime=0):
        """
            method used for show a history in place of the old one, the moment chosen by the user stays chosen if it is still in the period

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(history, MeasureHistory):
            if all(MeasureHistory.check_measure_conformity(value) and value >= 0 for value in [startTime, endTime]):
                success = self.update({"curvePoints": history.measureHistoryPoints,
                                       "curvePointDuration": history.measureHistoryPointDuration,
                                       "curveUnit": history.measureHistoryUnit,
                                       "curveStart": startTime,
                                       "curveEnd": endTime})

        return success

    def get_period(self):
        """
            method used for get the period shown: the one chosen by the program, or the one of the points

                return:
                    tuple (beginning, end) (None if there is nothing to show)
        """
        period = None

        if self._curvePoints != []:
            startTime = self.curveStart
            endTime = self.curveEnd

            if startTime == 0:
                startTime = self._curvePoints[0]["time"]

            if endTime == 0:
                endTime = self._curvePoints[-1]["time"] + self.curvePointDuration

            if startTime < endTime:
                period = (startTime, endTime)

        return period

    def get_visible_points(self):
        """
            method used for get the points which are in the period shown

                return:
                    list(dict)
        """
        period = self.get_period()
        points = []

        if period is not None:
            points = [point for point in self._curvePoints if period[0] <= self.get_point_time(point) <= period[1]]

        return points

    def get_point_time(self, point: dict):
        """
            method used for get the moment where a point is drawn: the middle of its duration, never after the end of the period

                return:
                    int or float
        """
        pointTime = point["time"] + self.curvePointDuration / 2

        if self.curveEnd > point["time"]:
            pointTime = min(pointTime, self.curveEnd)

        return pointTime

    """choice methods"""
    def get_chosen_point(self):
        """
            method used for get the point chosen with the finger

                return:
                    dict (None if nothing is chosen)
        """
        chosenPoint = None

        if self._chosenTime is not None:
            for point in self.get_visible_points():
                if point["time"] == self._chosenTime:
                    chosenPoint = point

        return chosenPoint

    def choose_time(self, chosenTime):
        """
            method used for choose the point which contains a moment, or the nearest one if the moment is in a hole

                return:
                    bool (False if the class is locked or if there is no point)
        """
        success = False
        points = self.get_visible_points()

        if self.readOnly == False and points != [] and MeasureHistory.check_measure_conformity(chosenTime):
            # the end of a point is the beginning of the next one: the newest is then chosen
            nearestPoint = min(points[::-1], key=lambda point: max(0, point["time"] - chosenTime, chosenTime - point["time"] - self.curvePointDuration))
            success = True

            # the finger stays on the same point: nothing to draw again
            if nearestPoint["time"] != self._chosenTime:
                self._chosenTime = nearestPoint["time"]
                self.update_widget()
                self.give_change(self._chosenTime)

        return success

    def get_point_text(self, point: dict):
        """
            method used for get the text of a point: its value, its limits if they are different, and its date

                return:
                    str
        """
        value, minimum, maximum = [Curve.get_number_text(point[name]) for name in ["value", "minimum", "maximum"]]
        text = f"{value} {self.curveUnit}".strip()

        if minimum != maximum:
            text += f" ({minimum} - {maximum})"

        dateFormat = "  %d/%m/%Y %H:%M"

        # a point of one day has no hour
        if self.curvePointDuration >= SECONDS_PER_DAY:
            dateFormat = "  %d/%m/%Y"

        try:
            text += datetime.fromtimestamp(point["time"]).strftime(dateFormat)
        # a time too old or too far for the computer: the value is enough
        except (ValueError, OverflowError, OSError):
            pass

        return text

    """parts methods"""
    def create_parts(self):
        """
            method used for create the horizontal lines and their values, the dates, the curve and the chosen point

                return:
                    None
        """
        for number in range(CURVE_MAX_LINES):
            self.add_part(f"line{number}", "BackgroundPart", partColor="line", partRadius=0)
            self.add_part(f"value{number}", "TextPart", partSize="smallText", partColor="quietText", partAlignment="right")

        for number in range(CURVE_MAX_DATES):
            self.add_part(f"date{number}", "TextPart", partSize="smallText", partColor="quietText", partAlignment="center")

        self.add_part("curve", "CurvePart")
        self.add_part("cursor", "BackgroundPart", partColor="quietText", partRadius=0)
        self.add_part("pointBorder", "CirclePart", partColor="card")
        self.add_part("point", "CirclePart")
        self.add_part("chosen", "TextPart", partSize="smallText", partAlignment="center")
        self.add_part("message", "TextPart", partColor="quietText", partAlignment="center")

    def place_parts(self, width, height):
        """
            method used for calculate the curve for the size of the element

                return:
                    None
        """
        points = self.get_visible_points()

        for name, part in self.get_parts().items():
            part.elementIsVisible = (name == "message") == (points == [])

        if points == []:
            self.get_part("message").update({"elementArea": [0, 0, width, height], "partText": self.inputText})
        else:
            values = [value for point in points for value in [point["minimum"], point["maximum"], point["value"]]]
            marks = Curve.get_value_marks(min(values), max(values))
            area = self.get_curve_area(width, height, marks)
            limits = (marks[0][0], marks[-1][0])

            self.place_value_marks(area, marks)
            self.place_date_marks(area, width)
            self.place_curve(area, limits, points)
            self.place_chosen_point(area, limits, width)

    def get_curve_area(self, width, height, marks: list):
        """
            method used for get the place of the curve: the values are on its left, the dates under it, and the chosen point over it

                return:
                    tuple
        """
        lineHeight = min(GraphicElement.scale(GRAPHIC_LINE_HEIGHT), height / 4)
        valuesWidth = max(self.get_text_width(self.get_value_text(text)) for value, text in marks)
        # space for the circle of the last point, and for half of its date
        left = min(valuesWidth + GraphicElement.scale(8), width / 2)
        right = min(GraphicElement.scale(CURVE_CHOSEN_POINT_SIZE), width / 4)

        return (left, lineHeight, width - left - right, height - 2 * lineHeight)

    def get_value_text(self, text: str):
        """
            method used for add the unit to a value written on the left of the curve

                return:
                    str
        """
        return f"{text} {self.curveUnit}".strip()

    def get_text_width(self, text: str):
        """
            method used for get the place taken by a small text

                return:
                    int or float
        """
        fonts = GraphicElement.get_graphic_theme().get_font_families("text")

        # one more pixel: the rounding must not cut the last letter
        return QtTool.get_text_size(text, GraphicElement.get_theme_size("smallText"), fonts)[0] + 1

    def get_place(self, area: tuple, limits: tuple, pointTime, value):
        """
            method used for calculate the place of a value in the area of the curve

                return:
                    list ([x, y], in percentage of the area)
        """
        startTime, endTime = self.get_period()
        x = (pointTime - startTime) / (endTime - startTime) * 100
        y = (limits[1] - value) / (limits[1] - limits[0]) * 100

        # the rounding of python can give a little less than 0 or more than 100
        return [min(100, max(0, x)), min(100, max(0, y))]

    def place_value_marks(self, area: tuple, marks: list):
        """
            method used for place the horizontal lines and their values, a small curve has fewer of them

                return:
                    None
        """
        left, top, width, height = area
        textHeight = GraphicElement.scale(GRAPHIC_LINE_HEIGHT) / 2
        distance = height / (len(marks) - 1)
        # a value out of two, of three... if they would touch each other
        step = max(1, math.ceil(textHeight / max(1, distance)))

        for number in range(CURVE_MAX_LINES):
            isVisible = number < len(marks) and number % step == 0
            self.get_part(f"line{number}").elementIsVisible = isVisible
            self.get_part(f"value{number}").elementIsVisible = isVisible

            if isVisible:
                y = top + height - distance * number
                self.get_part(f"line{number}").update({"elementArea": [left, y, width, 1]})
                self.get_part(f"value{number}").update({"elementArea": [0, y - textHeight, max(0, left - GraphicElement.scale(8)), textHeight * 2], "partText": self.get_value_text(marks[number][1])})

    def place_date_marks(self, area: tuple, elementWidth):
        """
            method used for place the dates under the curve: a date which has no place is not written

                return:
                    None
        """
        left, top, width, height = area
        startTime, endTime = self.get_period()
        marks = Curve.get_date_marks(startTime, endTime)
        textWidth = max([self.get_text_width(text) for markTime, text in marks], default=0)
        lastRight = 0

        for number in range(CURVE_MAX_DATES):
            part = self.get_part(f"date{number}")
            part.elementIsVisible = False

            if number < len(marks):
                x = left + width * (marks[number][0] - startTime) / (endTime - startTime) - textWidth / 2

                if x >= lastRight and x + textWidth <= elementWidth:
                    part.update({"elementIsVisible": True, "elementArea": [x, top + height, textWidth, top], "partText": marks[number][1]})
                    lastRight = x + textWidth + GraphicElement.scale(8)

    def place_curve(self, area: tuple, limits: tuple, points: list):
        """
            method used for give the lines to the curve: a new line begins after each hole

                return:
                    None
        """
        lines = []
        areas = []

        for section in MeasureHistory.cut_points(points, self.curvePointDuration):
            lines.append([self.get_place(area, limits, self.get_point_time(point), point["value"]) for point in section])
            highPlaces = [self.get_place(area, limits, self.get_point_time(point), point["maximum"]) for point in section]
            lowPlaces = [self.get_place(area, limits, self.get_point_time(point), point["minimum"]) for point in section]
            # from left to right over the line, then from right to left under it
            areas.append(highPlaces + lowPlaces[::-1])

        self.get_part("curve").update({"elementArea": list(area), "partLines": lines, "partAreas": areas, "partColor": self.curveColor})

    def place_chosen_point(self, area: tuple, limits: tuple, elementWidth):
        """
            method used for place the vertical line, the circle and the text of the chosen point, its text stays in the element

                return:
                    None
        """
        point = self.get_chosen_point()

        for name in ["cursor", "pointBorder", "point", "chosen"]:
            self.get_part(name).elementIsVisible = point is not None

        if point is not None:
            left, top, width, height = area
            percentageX, percentageY = self.get_place(area, limits, self.get_point_time(point), point["value"])
            x = left + width * percentageX / 100
            y = top + height * percentageY / 100
            size = GraphicElement.scale(CURVE_CHOSEN_POINT_SIZE)
            # thin circle of the color of the card around the point: it stays visible on the line
            borderSize = size + GraphicElement.scale(4)
            text = self.get_point_text(point)
            textWidth = min(elementWidth, self.get_text_width(text))

            self.get_part("cursor").update({"elementArea": [x, top, 1, height]})
            self.get_part("pointBorder").update({"elementArea": [x - borderSize / 2, y - borderSize / 2, borderSize, borderSize]})
            self.get_part("point").update({"elementArea": [x - size / 2, y - size / 2, size, size], "partColor": self.curveColor})
            self.get_part("chosen").update({"elementArea": [max(0, min(elementWidth - textWidth, x - textWidth / 2)), 0, textWidth, top * 0.7], "partText": text})

    """widget methods"""
    def get_change_value(self):
        """
            method used by a widget for get the value to send to the program of the application

                return:
                    int or float (time of the chosen point, 0 if nothing is chosen)
        """
        return self._chosenTime or 0

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the value is refused)
        """
        return self.choose_time(value)

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives: nothing is chosen yet, the finger may want to scroll the window

                return:
                    None
        """
        self._startPoint = point

    def on_drag(self, point: tuple):
        """
            method called at each movement: the chosen point follows the finger if the movement began horizontally

                return:
                    None
        """
        if self._startPoint is not None and self._isFollowing == False:
            self._isFollowing = abs(point[0] - self._startPoint[0]) >= abs(point[1] - self._startPoint[1])
            # the direction is chosen only one time, at the beginning of the movement
            self._startPoint = None

        if self._isFollowing:
            self.choose_point(point)

    def on_release(self, point: tuple):
        """
            method called when the finger leaves the curve: the chosen point stays shown

                return:
                    None
        """
        self._startPoint = None
        self._isFollowing = False

    def on_tap(self, point: tuple):
        """
            method called after a short touch: the point under the finger is chosen

                return:
                    None
        """
        self.choose_point(point)

    def choose_point(self, point: tuple):
        """
            method used for choose the point of the curve which is under the finger

                return:
                    None
        """
        period = self.get_period()

        # the curve was drawn: its part knows where it is
        if period is not None:
            left, top, width, height = self.get_part("curve").elementArea

            if width > 0:
                ratio = min(1, max(0, (point[0] - left) / width))
                self.choose_time(period[0] + (period[1] - period[0]) * ratio)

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
                for key in ["curvePoints", "curveStart", "curveEnd", "curvePointDuration", "curveUnit", "curveColor"]:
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
                    'curvePoints': self.curvePoints,
                    'curveStart': self.curveStart,
                    'curveEnd': self.curveEnd,
                    'curvePointDuration': self.curvePointDuration,
                    'curveUnit': self.curveUnit,
                    'curveColor': self.curveColor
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
                    self.curvePoints = data['curvePoints']
                    self.curveStart = data['curveStart']
                    self.curveEnd = data['curveEnd']
                    self.curvePointDuration = data['curvePointDuration']
                    self.curveUnit = data['curveUnit']
                    self.curveColor = data['curveColor']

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
                curvePoints: {len(self._curvePoints)}\n\
                curveStart: {self.curveStart}\n\
                curveEnd: {self.curveEnd}\n\
                curvePointDuration: {self.curvePointDuration}\n\
                curveUnit: {self.curveUnit}\n\
                curveColor: {self.curveColor}\n")
        else:
            return NOT_CONFORM_TEXT

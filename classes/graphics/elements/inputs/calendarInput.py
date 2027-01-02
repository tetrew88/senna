"""core imports"""
from globalValues import GRAPHIC_CALENDAR_DAYS
from globalValues import GRAPHIC_CALENDAR_WEEKS
from globalValues import HOME_DAYS
from globalValues import HOME_MONTHS
from classes.graphics.elements.inputs.graphicInput import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of calendar input"
BASIC_CLASS_DESCRIPTION = "calendar of one month: the user chooses a day with the finger, the arrows change the month"

class CalendarInput(GraphicInput):
    """
        calendar of one month: the user chooses a day with the finger, the arrows change the month:

            the changeMethod receives the chosen day, written like 2019-03-08
            a marked day has a point under its number: the program says which days have something, the calendar keeps nothing
            today has the main color of the theme

            example of use:
                calendar = CalendarInput(elementName="calendar", calendarMarkedDates=["2027-01-05"], readOnly=False)
                calendar.set_change_method(self.show_day)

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
                calendarMonth: str
                calendarChosenDate: str
                calendarMarkedDates: list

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

                calendar input informations:
                    calendarMonth: month shown, written like 2019-03, "" for the one of today (str)
                    calendarChosenDate: day chosen by the user, written like 2019-03-08, "" if nothing is chosen (str)
                    calendarMarkedDates: days which have a point (list(str))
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: CalendarInput)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: CalendarInput)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: CalendarInput)
                    check_month_conformity: method used for check if a value is a month written like 2019-03 (return: bool)
                    check_marked_dates_conformity: method used for check if a value is a list of days written like 2019-03-08 (return: bool)

                check methods:
                    check_calendarMonth_conformity: method used for check the calendarMonth attribute conformity (return: bool)
                    check_calendarChosenDate_conformity: method used for check the calendarChosenDate attribute conformity (return: bool)
                    check_calendarMarkedDates_conformity: method used for check the calendarMarkedDates attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                month methods:
                    get_shown_month: method used for get the month shown: the chosen one, or the one of today (return: tuple (year, month))
                    get_today: method used for get the day of today, in the local time of the computer (return: str (written like 2019-03-08))
                    get_shown_dates: method used for get the days in the order of the drawing: seven by line, the monday first (return: list(str) ("" for a place without day))
                    show_next_month: method used for show another month (count: 1 for the next one, -1 for the previous one) (return: bool (False if the class is locked or if python does not know this month))

                parts methods:
                    create_parts: method used for create the name of the month, the two arrows, the names of the days and the places of the days (return: None)
                    place_parts: method used for place the days of the month shown (the size of a line follows the height of the element) (return: None)
                    place_day: method used for place one day: its circle if it is today or if it is chosen, its number, and its point if it is marked (return: None)

                widget methods:
                    get_change_value: method used by a widget for get the value to send to the program of the application (return: str (the chosen day))
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the value is refused))

                touch methods:
                    get_date_at: method used for get the day which is under the finger (return: str ("" if there is no day))
                    on_tap: method called after a short touch: the day under the finger is chosen, or the month changes (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, calendarMonth: str = "", calendarChosenDate: str = "", calendarMarkedDates: list = None, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "CalendarInput", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "CalendarInput", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
            if calendarMarkedDates is None:
                calendarMarkedDates = []

            if calendarMonth == "" or self.check_month_conformity(calendarMonth):
                if calendarChosenDate == "" or TimeTool.check_date_conformity(calendarChosenDate):
                    if self.check_marked_dates_conformity(calendarMarkedDates):
                        self._calendarMonth = calendarMonth
                        self._calendarChosenDate = calendarChosenDate
                        self._calendarMarkedDates = calendarMarkedDates.copy()
                    else:
                        raise TypeError("calendarMarkedDates must be a list of days written like 2019-03-08")
                else:
                    raise TypeError("calendarChosenDate must be a day written like 2019-03-08, or """)
            else:
                raise TypeError("calendarMonth must be a month written like 2019-03, or """)

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_month_conformity(month):
        """
            method used for check if a value is a month written like 2019-03

                return:
                    bool
        """
        return GraphicInput.check_attribute_type_conformity(month, str) and TimeTool.check_date_conformity(f"{month}-01")

    @staticmethod
    def check_marked_dates_conformity(dates):
        """
            method used for check if a value is a list of days written like 2019-03-08

                return:
                    bool
        """
        return GraphicInput.check_attribute_type_conformity(dates, list) and all(TimeTool.check_date_conformity(date) for date in dates)

    ###Properties###
    @property
    def calendarMonth(self):
        return self._calendarMonth

    @calendarMonth.setter
    def calendarMonth(self, value):
        if self.readOnly == False:
            if value == "" or self.check_month_conformity(value):
                self._calendarMonth = value
                self.update_update_informations()
            else:
                raise TypeError("calendarMonth must be a month written like 2019-03, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def calendarChosenDate(self):
        return self._calendarChosenDate

    @calendarChosenDate.setter
    def calendarChosenDate(self, value):
        if self.readOnly == False:
            if value == "" or TimeTool.check_date_conformity(value):
                self._calendarChosenDate = value
                self.update_update_informations()
            else:
                raise TypeError("calendarChosenDate must be a day written like 2019-03-08, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def calendarMarkedDates(self):
        # copy: only the setter changes the list
        return self._calendarMarkedDates.copy()

    @calendarMarkedDates.setter
    def calendarMarkedDates(self, value):
        if self.readOnly == False:
            if self.check_marked_dates_conformity(value):
                self._calendarMarkedDates = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("calendarMarkedDates must be a list of days written like 2019-03-08")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_calendarMonth_conformity(self):
        """
            method used for check the calendarMonth attribute conformity

                return:
                    bool
        """
        calendarMonthIsConform = False

        if self.calendarMonth == "" or self.check_month_conformity(self.calendarMonth):
            calendarMonthIsConform = True

        return calendarMonthIsConform

    def check_calendarChosenDate_conformity(self):
        """
            method used for check the calendarChosenDate attribute conformity

                return:
                    bool
        """
        calendarChosenDateIsConform = False

        if self.calendarChosenDate == "" or TimeTool.check_date_conformity(self.calendarChosenDate):
            calendarChosenDateIsConform = True

        return calendarChosenDateIsConform

    def check_calendarMarkedDates_conformity(self):
        """
            method used for check the calendarMarkedDates attribute conformity

                return:
                    bool
        """
        calendarMarkedDatesIsConform = False

        if self.check_marked_dates_conformity(self._calendarMarkedDates):
            calendarMarkedDatesIsConform = True

        return calendarMarkedDatesIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if all([self.check_calendarMonth_conformity(),
                    self.check_calendarChosenDate_conformity(),
                    self.check_calendarMarkedDates_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """month methods"""
    def get_shown_month(self):
        """
            method used for get the month shown: the chosen one, or the one of today

                return:
                    tuple (year, month)
        """
        month = self.calendarMonth

        if month == "":
            month = self.get_today()[:7]

        return int(month[:4]), int(month[5:7])

    def get_today(self):
        """
            method used for get the day of today, in the local time of the computer

                return:
                    str (written like 2019-03-08)
        """
        return TimeTool.get_current_datetime().strftime("%Y-%m-%d")

    def get_shown_dates(self):
        """
            method used for get the days in the order of the drawing: seven by line, the monday first

                return:
                    list(str) ("" for a place without day)
        """
        year, month = self.get_shown_month()
        dates = []

        for week in TimeTool.get_month_weeks(year, month):
            for day in week:
                if day == 0:
                    dates.append("")
                else:
                    dates.append(f"{year:04d}-{month:02d}-{day:02d}")

        return dates + [""] * (GRAPHIC_CALENDAR_WEEKS * GRAPHIC_CALENDAR_DAYS - len(dates))

    def show_next_month(self, count: int = 1):
        """
            method used for show another month (count: 1 for the next one, -1 for the previous one)

                return:
                    bool (False if the class is locked or if python does not know this month)
        """
        success = False

        if self.readOnly == False:
            year, month = self.get_shown_month()
            # number of months since the year 0: january is 0
            monthsCount = year * 12 + month - 1 + count
            newMonth = f"{monthsCount // 12:04d}-{monthsCount % 12 + 1:02d}"

            if self.check_month_conformity(newMonth):
                self.calendarMonth = newMonth
                success = True

        return success

    """parts methods"""
    def create_parts(self):
        """
            method used for create the name of the month, the two arrows, the names of the days and the places of the days

                return:
                    None
        """
        self.add_part("month", "TextPart", partIsBold=True, partAlignment="center")
        self.add_part("previous", "IconPart", partPicturePath=GraphicElement.get_icon_path("chevron-left"))
        self.add_part("next", "IconPart", partPicturePath=GraphicElement.get_icon_path("chevron-right"))

        for index in range(GRAPHIC_CALENDAR_DAYS):
            self.add_part(f"dayName{index}", "TextPart", partColor="quietText", partSize="smallText", partAlignment="center", partText=HOME_DAYS[index][:1])

        for index in range(GRAPHIC_CALENDAR_WEEKS * GRAPHIC_CALENDAR_DAYS):
            self.add_part(f"circle{index}", "CirclePart")
            self.add_part(f"day{index}", "TextPart", partAlignment="center")
            self.add_part(f"mark{index}", "CirclePart")

    def place_parts(self, width, height):
        """
            method used for place the days of the month shown (the size of a line follows the height of the element)

                return:
                    None
        """
        year, month = self.get_shown_month()
        # two lines more: the month, and the names of the days
        lineHeight = height / (GRAPHIC_CALENDAR_WEEKS + 2)
        dayWidth = width / GRAPHIC_CALENDAR_DAYS
        iconSize = min(lineHeight, dayWidth) * 0.6

        self.get_part("month").update({"elementArea": [dayWidth, 0, dayWidth * (GRAPHIC_CALENDAR_DAYS - 2), lineHeight], "partText": f"{HOME_MONTHS[month - 1].capitalize()} {year}"})
        self.get_part("previous").update({"elementArea": [(dayWidth - iconSize) / 2, (lineHeight - iconSize) / 2, iconSize, iconSize]})
        self.get_part("next").update({"elementArea": [width - (dayWidth + iconSize) / 2, (lineHeight - iconSize) / 2, iconSize, iconSize]})

        for index in range(GRAPHIC_CALENDAR_DAYS):
            self.get_part(f"dayName{index}").update({"elementArea": [index * dayWidth, lineHeight, dayWidth, lineHeight]})

        for index, date in enumerate(self.get_shown_dates()):
            left = index % GRAPHIC_CALENDAR_DAYS * dayWidth
            top = (index // GRAPHIC_CALENDAR_DAYS + 2) * lineHeight
            self.place_day(index, date, left, top, dayWidth, lineHeight)

    def place_day(self, index: int, date: str, left, top, width, height):
        """
            method used for place one day: its circle if it is today or if it is chosen, its number, and its point if it is marked

                return:
                    None
        """
        isToday = date != "" and date == self.get_today()
        isChosen = date != "" and date == self.calendarChosenDate
        circleSize = min(width, height) * 0.96
        markSize = max(3, height * 0.11)
        circleColor = "track"
        textColor = "text"
        markColor = "accent"

        if isToday:
            circleColor = "accent"
            textColor = "accentText"
            markColor = "accentText"

        self.get_part(f"circle{index}").update({"elementArea": [left + (width - circleSize) / 2, top + (height - circleSize) / 2, circleSize, circleSize], "partColor": circleColor, "elementIsVisible": isToday or isChosen})
        # the last characters of a date are the day: "08" is shown "8"
        self.get_part(f"day{index}").update({"elementArea": [left, top, width, height], "partText": date[8:].lstrip("0"), "partColor": textColor, "partIsBold": isToday or isChosen, "elementIsVisible": date != ""})
        self.get_part(f"mark{index}").update({"elementArea": [left + (width - markSize) / 2, top + height * 0.84 - markSize / 2, markSize, markSize], "partColor": markColor, "elementIsVisible": date != "" and date in self.calendarMarkedDates})

    """widget methods"""
    def get_change_value(self):
        """
            method used by a widget for get the value to send to the program of the application

                return:
                    str (the chosen day)
        """
        return self.calendarChosenDate

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the value is refused)
        """
        success = False

        if self.readOnly == False and TimeTool.check_date_conformity(value):
            self.calendarChosenDate = value
            self.give_change(value)
            success = True

        return success

    """touch methods"""
    def get_date_at(self, point: tuple):
        """
            method used for get the day which is under the finger

                return:
                    str ("" if there is no day)
        """
        date = ""
        left, top, width, height = self.get_part("day0").elementArea

        # the calendar was drawn: its first day knows where it is
        if width > 0 and height > 0 and point[0] >= left and point[1] >= top:
            column = int((point[0] - left) // width)
            line = int((point[1] - top) // height)

            if column < GRAPHIC_CALENDAR_DAYS and line < GRAPHIC_CALENDAR_WEEKS:
                date = self.get_shown_dates()[line * GRAPHIC_CALENDAR_DAYS + column]

        return date

    def on_tap(self, point: tuple):
        """
            method called after a short touch: the day under the finger is chosen, or the month changes

                return:
                    None
        """
        monthArea = self.get_part("month").elementArea
        date = self.get_date_at(point)

        if date != "":
            self.receive_change(date)
        elif point[1] <= monthArea[3] and point[0] < monthArea[0]:
            self.show_next_month(-1)
        elif point[1] <= monthArea[3] and point[0] > monthArea[0] + monthArea[2]:
            self.show_next_month()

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
                for key in ["calendarMonth", "calendarChosenDate", "calendarMarkedDates"]:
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
                    'calendarMonth': self.calendarMonth,
                    'calendarChosenDate': self.calendarChosenDate,
                    'calendarMarkedDates': self.calendarMarkedDates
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
                    self.calendarMonth = data['calendarMonth']
                    self.calendarChosenDate = data['calendarChosenDate']
                    self.calendarMarkedDates = data['calendarMarkedDates']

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
                calendarMonth: {self.calendarMonth}\n\
                calendarChosenDate: {self.calendarChosenDate}\n\
                calendarMarkedDates: {self.calendarMarkedDates}\n")
        else:
            return NOT_CONFORM_TEXT

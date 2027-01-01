"""core imports"""
from globalValues import CURVE_AREA_OPACITY
from globalValues import CURVE_LINE_WIDTH
from globalValues import CURVE_POINT_SIZE
from classes.graphics.elements.parts.graphicPart import *

"""basic values"""
BASIC_DESCRIPTION = "instance of curve part"
BASIC_CLASS_DESCRIPTION = "part of a graphic element which draws the lines of a curve"

class CurvePart(GraphicPart):
    """
        part which draws the lines of a curve, and pale areas behind them:

            the points are in percentage of the area: [0, 0] is the left top corner, [100, 100] the right bottom one
            a line with only one point is a small circle

            example: two lines separated by a hole
                self.add_part("curve", "CurvePart", partLines=[[[0, 50], [20, 40]], [[60, 30], [100, 80]]], partColor="accent")

            heritage:
                MainClass
                GraphicElement
                GraphicPart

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
                partColor: str
                partOpacity: int

                partLines: list
                partAreas: list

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

                graphic part informations:
                    partColor: color of the part: name of a color of the theme, or #rrggbb (str)
                    partOpacity: opacity of the part, from 0 (invisible) to 100 (int)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)

                curve part informations:
                    partLines: lines, each one is a list of [x, y] in percentage of the area (list)
                    partAreas: areas filled behind the lines, each one is the list of its corners (list)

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
                    check_lines_conformity: method used for check if a value can be the lines or the areas of the part: a list of lists of [x, y], from 0 to 100 (return: bool)
                    check_point_conformity: method used for check if a value is a point of the part: [x, y], two numbers from 0 to 100 (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: CurvePart)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: CurvePart)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: CurvePart)

                check methods:
                    check_partLines_conformity: method used for check the partLines attribute conformity (return: bool)
                    check_partAreas_conformity: method used for check the partAreas attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                draw methods:
                    draw_part: method used for draw the areas, then the lines on them (return: None)
                    get_places: method used for calculate the places of the points of a line in the element (return: list of (x, y), in pixels)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, partLines: list = None, partAreas: list = None, partColor: str = "accent", partOpacity: int = 100, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "CurvePart", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "CurvePart", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicPart.__init__(self,
                                 partColor=partColor,
                                 partOpacity=partOpacity,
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
            if partLines is None:
                partLines = []
            if partAreas is None:
                partAreas = []

            if CurvePart.check_lines_conformity(partLines):
                if CurvePart.check_lines_conformity(partAreas):
                    self._partLines = partLines.copy()
                    self._partAreas = partAreas.copy()
                else:
                    raise TypeError("partAreas must be a list of lists of [x, y], from 0 to 100")
            else:
                raise TypeError("partLines must be a list of lists of [x, y], from 0 to 100")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_lines_conformity(lines):
        """
            method used for check if a value can be the lines or the areas of the part: a list of lists of [x, y], from 0 to 100

                return:
                    bool
        """
        linesAreConform = GraphicElement.check_attribute_type_conformity(lines, list)

        if linesAreConform:
            for line in lines:
                if GraphicElement.check_attribute_type_conformity(line, (list, tuple)) == False or all(CurvePart.check_point_conformity(point) for point in line) == False:
                    linesAreConform = False

        return linesAreConform

    @staticmethod
    def check_point_conformity(point):
        """
            method used for check if a value is a point of the part: [x, y], two numbers from 0 to 100

                return:
                    bool
        """
        pointIsConform = False

        if GraphicElement.check_attribute_type_conformity(point, (list, tuple)) and len(point) == 2:
            pointIsConform = all(QtTool.check_number_conformity(number) and 0 <= number <= 100 for number in point)

        return pointIsConform

    ###Properties###
    @property
    def partLines(self):
        # copy: only the setter changes the list
        return self._partLines.copy()

    @partLines.setter
    def partLines(self, value):
        if self.readOnly == False:
            if CurvePart.check_lines_conformity(value):
                self._partLines = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("partLines must be a list of lists of [x, y], from 0 to 100")
        else:
            raise PermissionError("readOnly class")

    @property
    def partAreas(self):
        # copy: only the setter changes the list
        return self._partAreas.copy()

    @partAreas.setter
    def partAreas(self, value):
        if self.readOnly == False:
            if CurvePart.check_lines_conformity(value):
                self._partAreas = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("partAreas must be a list of lists of [x, y], from 0 to 100")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_partLines_conformity(self):
        """
            method used for check the partLines attribute conformity

                return:
                    bool
        """
        partLinesIsConform = False

        if CurvePart.check_lines_conformity(self._partLines):
            partLinesIsConform = True

        return partLinesIsConform

    def check_partAreas_conformity(self):
        """
            method used for check the partAreas attribute conformity

                return:
                    bool
        """
        partAreasIsConform = False

        if CurvePart.check_lines_conformity(self._partAreas):
            partAreasIsConform = True

        return partAreasIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicPart.check_attributes_conformity(self):
            if (self.check_partLines_conformity()
                    and self.check_partAreas_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """draw methods"""
    def draw_part(self, painter):
        """
            method used for draw the areas, then the lines on them

                return:
                    None
        """
        color = self.get_theme_color(self.partColor)
        areaOpacity = round(self.partOpacity * CURVE_AREA_OPACITY / 100)

        for area in self._partAreas:
            QtTool.draw_polygon(painter, self.get_places(area), color, areaOpacity)

        for line in self._partLines:
            places = self.get_places(line)

            if len(places) == 1:
                QtTool.draw_circle(painter, places[0], GraphicElement.scale(CURVE_POINT_SIZE) / 2, color, self.partOpacity)
            else:
                QtTool.draw_line(painter, places, color, GraphicElement.scale(CURVE_LINE_WIDTH), self.partOpacity)

    def get_places(self, line: list):
        """
            method used for calculate the places of the points of a line in the element

                return:
                    list of (x, y), in pixels
        """
        left, top, width, height = self.elementArea

        return [(left + width * x / 100, top + height * y / 100) for x, y in line]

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
                for key in ["partLines", "partAreas"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicPart.update(self, updateData):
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
            superData = GraphicPart.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'partLines': self.partLines,
                    'partAreas': self.partAreas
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
                    self.partLines = data['partLines']
                    self.partAreas = data['partAreas']

                    if GraphicPart.from_dict(self, data):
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
            return (f"{GraphicPart.__str__(self)}\
                partLines: {self.partLines}\n\
                partAreas: {self.partAreas}\n")
        else:
            return NOT_CONFORM_TEXT

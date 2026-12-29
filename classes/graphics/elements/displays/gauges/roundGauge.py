"""core imports"""
from globalValues import GRAPHIC_SMALL_GAUGE_SIZE
from classes.graphics.elements.displays.gauges.gauge import *

"""basic values"""
BASIC_DESCRIPTION = "instance of round gauge"
BASIC_CLASS_DESCRIPTION = "round gauge"

class RoundGauge(Gauge):
    """
        round gauge, with the value in its center:

            example of use:
                RoundGauge(elementName="processor", displayText="Processor", gaugeValue=42, gaugeHasLevels=True, readOnly=False)

            heritage:
                MainClass
                GraphicElement
                GraphicDisplay
                Gauge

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
                displayText: str
                gaugeValue: float
                gaugeMinimum: float
                gaugeMaximum: float
                gaugeUnit: str
                gaugeColor: str
                gaugeHasLevels: bool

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

                round gauge informations:
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    displayText: text shown by the element (str)
                    gaugeValue: value shown (float)
                    gaugeMinimum: smallest value (float)
                    gaugeMaximum: biggest value (float)
                    gaugeUnit: unit written after the value (str)
                    gaugeColor: color of the gauge (str)
                    gaugeHasLevels: allow to change the color when the value is high (example: usage of a disk) (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: RoundGauge)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: RoundGauge)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: RoundGauge)

                parts methods:
                    create_parts: method used for create the two lines and the two texts (return: None)
                    place_parts: method used for place the parts, the letters are smaller in a small gauge (return: None)
    """

    def __init__(self, gaugeValue: float = 0, gaugeMinimum: float = 0, gaugeMaximum: float = 100, gaugeUnit: str = "%", gaugeColor: str = "accent", gaugeHasLevels: bool = False, displayText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "RoundGauge", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "RoundGauge", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            Gauge.__init__(self,
                           gaugeValue=gaugeValue,
                           gaugeMinimum=gaugeMinimum,
                           gaugeMaximum=gaugeMaximum,
                           gaugeUnit=gaugeUnit,
                           gaugeColor=gaugeColor,
                           gaugeHasLevels=gaugeHasLevels,
                           displayText=displayText,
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
    """parts methods"""
    def create_parts(self):
        """
            method used for create the two lines and the two texts

                return:
                    None
        """
        self.add_part("track", "ArcPart")
        self.add_part("line", "ArcPart")
        self.add_part("value", "TextPart", partFont="title", partSize="bigText", partAlignment="center", partIsBold=True)
        self.add_part("text", "TextPart", partSize="smallText", partAlignment="center", partColor="quietText")

    def place_parts(self, width, height):
        """
            method used for place the parts, the letters are smaller in a small gauge

                return:
                    None
        """
        size = min(width, height)
        left = (width - size) / 2
        top = (height - size) / 2
        valueSize = "bigText"

        if size < GraphicElement.scale(GRAPHIC_SMALL_GAUGE_SIZE):
            valueSize = "text"

        self.get_part("track").update({"elementArea": [left, top, size, size]})
        self.get_part("line").update({"elementArea": [left, top, size, size], "partPercentage": self.get_percentage(), "partColor": self.get_value_color()})
        self.get_part("value").update({"elementArea": [left + size * 0.12, top + size * 0.3, size * 0.76, size * 0.36], "partText": self.get_value_text(), "partSize": valueSize})
        self.get_part("text").update({"elementArea": [left + size * 0.2, top + size * 0.64, size * 0.6, size * 0.16], "partText": self.displayText})

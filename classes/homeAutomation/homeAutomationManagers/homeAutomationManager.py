"""core imports"""
from classes.storages.elementManager import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation manager"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functionality of the managers of the home (domiciles, devices...)"

class HomeAutomationManager(ElementManager):
    """
        class contained all basic information/functionality of the managers of the home (domiciles, devices...)

            a manager keeps its elements in an ElementStorage, given to open: another storage (database...) does not change the managers
            each change gives an event, written in the log of the manager and given to on_event

            example:
                class MyManager(DomicileManager):
                    def on_event(self, event):
                        print(event.event)

            heritage:
                MainClass
                ElementManager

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

                managerName: str
                logFilePath: str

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

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationManager)

                event methods:
                    get_event_classes: method used for get the classes of the events of the manager: a daughter adds its own events (return: dict ({name of the operation: class of the event}))

                (the other methods are written in ElementManager)
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementManager.__init__(self,
                                    managerName=managerName,
                                    logFilePath=logFilePath,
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
    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the manager: a daughter adds its own events
            (imported here and not at the beginning of the file: these events import the class HomeAutomationManager)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.homeAutomationManagerEvents.homeAutomationManagerOperationEvents.homeAutomationManagerOpened import HomeAutomationManagerOpened
        from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerOperationErrors.failedOpenHomeAutomationManager import FailedOpenHomeAutomationManager

        return {
            "opened": HomeAutomationManagerOpened,
            "failedOpen": FailedOpenHomeAutomationManager
        }
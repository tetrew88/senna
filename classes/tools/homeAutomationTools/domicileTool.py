"""extra import"""
import copy

"""core imports"""
from classes.tools.tool import *
from classes.homeAutomation.domiciles.domicile import Domicile
from classes.homeAutomation.domiciles.places.place import Place

"""basic values"""
BASIC_DESCRIPTION = "instance of domicile tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a domicile tool"

# operation given by the change of an attribute of a domicile, and of an attribute of a place: the keys of DomicileManager.get_event_classes
DOMICILE_CHANGES = {
    "domicileName": "renamed",
    "domicileStatus": "statusChanged",
    "domicileFloorsCount": "floorsCountChanged",
    "domicileLength": "dimensionsChanged",
    "domicileWidth": "dimensionsChanged",
    "domicileHeight": "dimensionsChanged",
    "domicilePlanFile": "filesChanged",
    "domicileModelFile": "filesChanged"
}
PLACE_CHANGES = {
    "placeName": "placeRenamed",
    "placeType": "placeTypeChanged",
    "placeLength": "placeDimensionsChanged",
    "placeWidth": "placeDimensionsChanged",
    "placeHeight": "placeDimensionsChanged",
    "placePlanFile": "placeFilesChanged",
    "placeModelFile": "placeFilesChanged",
    "roomFloor": "placeFloorChanged"
}

# attributes which are not a change of the domicile: the places are compared one by one, the others change alone at each modification
IGNORED_CHANGES = [
    "domicilePlaces", "readOnly", "isConform", "instanceVersion", "strInstantiationDatetime", "strLastModificationDatetime",
    "instantiationDatetimeIsoFormat", "lastModificationDatetimeIsoFormat"
]

class DomicileTool(Tool):
    """
        class contained all basic information/functinality of a domicile tool

            (it answers to simple questions about the users: it keeps nothing, and it does not know the accounts, see UserManager)
            (the fingerprints of the passwords are the work of PasswordTool)

            example:
                DomicileTool.get_system_user_name()                 # "senna"
                DomicileTool.check_user_name_conformity("tetrew")   # True
                DomicileTool.get_user_name_key("Tetrew") == DomicileTool.get_user_name_key("tetrew")   # True

                token = DomicileTool.create_session_token()
                fingerprint = DomicileTool.get_token_fingerprint(token)   # the only value to save

            heritage:
                MainClass
                Tool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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
                    get_value_text: method used for get the text of a value written in an event (return: str ("" for None: the value is not known))
                    get_domicile_class: method used for get a class of domicile from its name: Domicile, or one of its daughters written by a mod (return: class (None if the name is unknown))
                    get_element: method used for get the element of a domicile, written by an ElementStorage (return: dict ({"uuid": str, "domicileClassesNames": list(str), "domicileData": dict}, None if the domicile is not conform))
                    build_domicile: method used for build again a domicile from its element, it is not locked and its places neither (return: Domicile (None if the element is damaged))
                    compare_domiciles: method used for get what changed between two states of the same domicile, its places included (return: list(dict) ([] without change, see get_change))
                    compare_places: method used for get what changed between two states of the same place (return: list(dict) ([] without change, see get_change))
                    compare_attributes: method used by compare_domiciles and compare_places for compare their data (given by to_dict) (return: list(dict) ([] without change, see get_change))
                    get_change: method used for describe a change (return: dict ({"operation": str, "attributeName": str, "oldValue": str, "newValue": str, "place": Place (None: change of the domicile)}))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DomicileTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DomicileTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DomicileTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "domicileTool", toolName: str = "DomicileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "DomicileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DomicileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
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
    """text methods"""
    @staticmethod
    def get_value_text(value):
        """
            method used for get the text of a value written in an event

                example:
                    4.5 -> "4.5"

                return:
                    str ("" for None: the value is not known)
        """
        text = ""

        if value is not None:
            text = str(value)

        return text

    """element methods"""
    @staticmethod
    def get_domicile_class(className: str):
        """
            method used for get a class of domicile from its name: Domicile, or one of its daughters written by a mod

                return:
                    class (None if the name is unknown)
        """
        domicileClass = None
        classesToSearch = [Domicile]

        while classesToSearch != [] and domicileClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == className:
                domicileClass = currentClass
            else:
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return domicileClass

    @staticmethod
    def get_element(domicile: Domicile, previousElement: dict = None):
        """
            method used for get the element of a domicile, written by an ElementStorage
            (previousElement: element already saved, None for a new domicile. If the mod which wrote its class is disabled, the values of this mod are kept)

                return:
                    dict ({"uuid": str, "domicileClassesNames": list(str), "domicileData": dict}, None if the domicile is not conform)
        """
        element = None

        if DomicileTool.check_attribute_type_conformity(domicile, Domicile) and domicile.check_conformity():
            # __mro__: the class, then its mother, then the mother of its mother...
            classesNames = [currentClass.__name__ for currentClass in type(domicile).__mro__ if issubclass(currentClass, Domicile)]
            data = domicile.to_dict(True)

            if previousElement is not None and len(previousElement["domicileClassesNames"]) > len(classesNames) and classesNames[0] in previousElement["domicileClassesNames"]:
                classesNames = previousElement["domicileClassesNames"]
                data = {**previousElement["domicileData"], **data}

            element = {
                "uuid": domicile.domicileId,
                "domicileClassesNames": classesNames,
                "domicileData": data
            }

        return element

    @staticmethod
    def build_domicile(element: dict):
        """
            method used for build again a domicile from its element, it is not locked and its places neither
            (class of a mod which is disabled or which fails: the first of its mothers which works is used)

                return:
                    Domicile (None if the element is damaged)
        """
        domicile = None

        try:
            data = copy.deepcopy(element["domicileData"])
            data["readOnly"] = False

            for place in data["domicilePlaces"]:
                place["placeData"]["readOnly"] = False

            for className in element["domicileClassesNames"]:
                domicileClass = DomicileTool.get_domicile_class(className)

                if domicileClass is not None and domicile is None:
                    try:
                        domicile = domicileClass.__init_from_dict__(data)
                    except Exception as error:
                        domicile = None
        except Exception as error:
            domicile = None

        # the identity of the element and the one of its domicile are the same
        if domicile is not None and (domicile.check_conformity() == False or domicile.domicileId != element.get("uuid")):
            domicile = None

        return domicile

    """compare methods"""
    @staticmethod
    def compare_domiciles(oldDomicile: Domicile, newDomicile: Domicile):
        """
            method used for get what changed between two states of the same domicile, its places included

                return:
                    list(dict) ([] without change, see get_change)
        """
        changes = DomicileTool.compare_attributes(oldDomicile.to_dict(True), newDomicile.to_dict(True), DOMICILE_CHANGES, "updated")
        oldPlaces = {place.placeId: place for place in oldDomicile.domicilePlaces}
        newPlaces = {place.placeId: place for place in newDomicile.domicilePlaces}

        for placeId, place in newPlaces.items():
            if placeId not in oldPlaces:
                changes.append(DomicileTool.get_change("placeAdded", "domicilePlaces", None, place.placeName, place))
            else:
                changes = changes + DomicileTool.compare_places(oldPlaces[placeId], place)

        for placeId, place in oldPlaces.items():
            if placeId not in newPlaces:
                changes.append(DomicileTool.get_change("placeRemoved", "domicilePlaces", place.placeName, None, place))

        return changes

    @staticmethod
    def compare_places(oldPlace: Place, newPlace: Place):
        """
            method used for get what changed between two states of the same place

                return:
                    list(dict) ([] without change, see get_change)
        """
        return DomicileTool.compare_attributes(oldPlace.to_dict(True), newPlace.to_dict(True), PLACE_CHANGES, "placeUpdated", newPlace)

    @staticmethod
    def compare_attributes(oldData: dict, newData: dict, operations: dict, otherOperation: str, place: Place = None):
        """
            method used by compare_domiciles and compare_places for compare their data (given by to_dict)
            (operations: {name of the attribute: operation}, the other attributes are in only one change, without their values: they can be secret)

                return:
                    list(dict) ([] without change, see get_change)
        """
        changes = []
        otherNames = []

        for name in sorted(newData.keys() | oldData.keys()):
            if oldData.get(name) != newData.get(name):
                if name in operations:
                    changes.append(DomicileTool.get_change(operations[name], name, oldData.get(name), newData.get(name), place))
                elif name not in IGNORED_CHANGES:
                    otherNames.append(name)

        if otherNames != []:
            changes.append(DomicileTool.get_change(otherOperation, ", ".join(otherNames), None, None, place))

        return changes

    @staticmethod
    def get_change(operation: str, attributeName: str, oldValue=None, newValue=None, place: Place = None):
        """
            method used for describe a change

                return:
                    dict ({"operation": str, "attributeName": str, "oldValue": str, "newValue": str, "place": Place (None: change of the domicile)})
        """
        return {
            "operation": operation,
            "attributeName": attributeName,
            "oldValue": DomicileTool.get_value_text(oldValue),
            "newValue": DomicileTool.get_value_text(newValue),
            "place": place
        }
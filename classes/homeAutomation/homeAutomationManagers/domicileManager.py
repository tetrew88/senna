"""extra import"""
import os

"""core imports"""
from globalValues import DOMICILES_FILE_NAME
from globalValues import DOMICILES_FOLDER_NAME
from globalValues import DOMICILES_LOG_FILE_NAME
from classes.homeAutomation.domiciles.domicile import Domicile
from classes.homeAutomation.domiciles.places.place import Place
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.homeAutomation.homeAutomationManagers.homeAutomationManager import *
from classes.storages.encryptedElementStorage import EncryptedElementStorage
from classes.tools.homeAutomationTools.domicileTool import DomicileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of domicile manager"
BASIC_CLASS_DESCRIPTION = "class which manages the domiciles and their places: creation, changes, save, events"

class DomicileManager(HomeAutomationManager):
    """
        class which manages the domiciles and their places: creation, changes, save, events

            it works on the computer which keeps the domiciles (homeAutomationSystem), which sends them to the other programs
            the domiciles are written by an ElementStorage, given to open: another storage (database...) does not change this class
            the devices are not kept here: a device only knows its domicileId and its placeId, see get_place

            example:
                manager = DomicileManager.create_computer_manager(EncryptedElementStorage.get_storage_path(DOMICILES_FOLDER_NAME, ""))
                domicile = manager.create_domicile("Maison", "occupied")
                manager.add_place(domicile.domicileId, Room(placeName="Salon", placeType="livingRoom"))
                manager.set_domicile_status(domicile.domicileId, "holiday")   # event: DomicileStatusChanged

            heritage:
                MainClass
                HomeAutomationManager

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
                    create_computer_manager: method used by the programs for manage the domiciles kept in a folder of this computer (return: DomicileManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: DomicileManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: DomicileManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: DomicileManager)

                domiciles methods:
                    read_domiciles: method used for read the domiciles and the uuid of the ones which are damaged (return: dict ({"domiciles": list(Domicile), "damagedUuids": list(str)}, None if they can not be read))
                    get_domiciles: method used for get the domiciles, in the order of their creation (return: list(Domicile) (None if they can not be read))
                    get_domicile: method used for get a domicile from its domicileId (return: Domicile (a copy, None if it does not exist))
                    get_domiciles_by_name: method used for get the domiciles which have a name, capital letters or not (return: list(Domicile) ([] if there is none))
                    create_domicile: method used for create and save a domicile without place (return: Domicile (a copy, None if a value is not conform or if it is not saved))
                    add_domicile: method used for save a new domicile, with its places (return: bool (False if it is not conform, already saved, or if one of its places is in another domicile))
                    remove_domicile: method used for remove a domicile and its places (return: bool (False if it does not exist))
                    update_domicile: method used for save a copy of a domicile given by the manager, after its modification (return: bool (False if it does not exist or if it is not conform))
                    change_domicile: method used for read a domicile, change it, save it and signal what changed, without another change at the same time, even by another program (return: bool (True also if there is nothing to change))
                    rename_domicile: method used for change the name of a domicile (return: bool (False if the domicile does not exist, or if a value is not conform))
                    set_domicile_status: method used for change the status of a domicile (see DOMICILE_STATUSES, an other text is accepted) (return: bool (False if the domicile does not exist, or if a value is not conform))
                    set_domicile_floors_count: method used for change the number of floors of a domicile, above the ground floor (return: bool (False if the domicile does not exist, or if a value is not conform))
                    set_domicile_dimensions: method used for change the three dimensions of a domicile, in meters (None: not known) (return: bool (False if the domicile does not exist, or if a value is not conform))
                    set_domicile_files: method used for change the files which show a domicile in 2D and in 3D ("": no file) (return: bool (False if the domicile does not exist, or if a value is not conform))

                places methods:
                    get_place: method used for get a place from its placeId, whatever its domicile (return: Place (a copy, None if it does not exist))
                    get_place_domicile: method used for get the domicile which has a place (return: Domicile (a copy, None if no domicile has this place))
                    find_used_place: method used for find a place of a domicile which is already in another one (return: Place (None if there is none))
                    add_place: method used for add a room or an exterior to a domicile (return: bool (False if the domicile does not exist, if the place is not conform or already in a domicile))
                    remove_place: method used for remove a place from its domicile (return: bool (False if it does not exist))
                    update_place: method used for save a copy of a place given by the manager, after its modification (name, type, dimensions, floor...) (return: bool (False if it does not exist or if it is not conform))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({name of the operation: class of the event}))
                    get_place_operation: method used for get the name of the operation of the class of a place: a room has its own events (return: str)
                    create_domicile_events: method used for create the events of what changed in a domicile, used also by DomicileMonitor (return: list(Event) ([] without change))
                    create_domicile_event: method used for create an event about a domicile (return: Event)
                    create_place_event: method used for create an event about a place, in the class of its category (room, exterior...) (return: Event)
                    emit_domicile_event: method used for create an event about a domicile and emit it (see create_domicile_event) (return: bool (False if on_event failed))
                    emit_place_event: method used for create an event about a place and emit it (return: bool (False if on_event failed))
                    get_event_text: method used for get the text of an event written in the log, with the names of the domicile and of the place (return: str)
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "DomicileManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "DomicileManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HomeAutomationManager.__init__(self,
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

    ###static methods###
    """opening methods"""
    @staticmethod
    def create_computer_manager(domicilesDirectory: str):
        """
            method used by the programs for manage the domiciles kept in a folder of this computer
            (if the domiciles can not be read, nothing is changed: see is_available)

                return:
                    DomicileManager
        """
        storage = EncryptedElementStorage(storageName=DOMICILES_FOLDER_NAME, storagePath=os.path.join(domicilesDirectory, DOMICILES_FILE_NAME))
        manager = DomicileManager(managerName=DOMICILES_FOLDER_NAME, logFilePath=os.path.join(domicilesDirectory, DOMICILES_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    ###methods###
    """domiciles methods"""
    def read_domiciles(self):
        """
            method used for read the domiciles and the uuid of the ones which are damaged

                return:
                    dict ({"domiciles": list(Domicile), "damagedUuids": list(str)}, None if they can not be read)
        """
        result = None
        elements = None

        if self._elementStorage is not None:
            elements = self._elementStorage.read_elements()

        if elements is not None:
            result = {"domiciles": [], "damagedUuids": []}

            for element in elements:
                domicile = DomicileTool.build_domicile(element)

                # one damaged domicile does not hide the others, and stays in the storage
                if domicile is None:
                    result["damagedUuids"].append(element["uuid"])
                else:
                    result["domiciles"].append(domicile)

        return result

    def get_domiciles(self):
        """
            method used for get the domiciles, in the order of their creation
            (they are copies: use the methods of the manager, or update_domicile, for save a change)

                return:
                    list(Domicile) (None if they can not be read)
        """
        domiciles = None
        result = self.read_domiciles()

        if result is not None:
            domiciles = result["domiciles"]

        return domiciles

    def get_domicile(self, domicileId: str):
        """
            method used for get a domicile from its domicileId

                return:
                    Domicile (a copy, None if it does not exist)
        """
        foundDomicile = None

        for domicile in self.get_domiciles() or []:
            if domicile.domicileId == domicileId:
                foundDomicile = domicile

        return foundDomicile

    def get_domiciles_by_name(self, domicileName: str):
        """
            method used for get the domiciles which have a name, capital letters or not

                return:
                    list(Domicile) ([] if there is none)
        """
        foundDomiciles = []

        if self.check_attribute_type_conformity(domicileName, str):
            foundDomiciles = [domicile for domicile in self.get_domiciles() or [] if domicile.domicileName.lower() == domicileName.lower()]

        return foundDomiciles

    def create_domicile(self, domicileName: str, domicileStatus: str = "", domicileFloorsCount: int = 0):
        """
            method used for create and save a domicile without place

                return:
                    Domicile (a copy, None if a value is not conform or if it is not saved)
        """
        savedDomicile = None
        domicile = None

        try:
            domicile = Domicile(domicileName=domicileName, domicileStatus=domicileStatus, domicileFloorsCount=domicileFloorsCount, sourceName=self.sourceName, readOnly=False)
        except TypeError as error:
            self.emit_domicile_event("failedRegister", None, "value not conform")

        if domicile is not None and self.add_domicile(domicile):
            savedDomicile = domicile

        return savedDomicile

    def add_domicile(self, domicile: Domicile):
        """
            method used for save a new domicile, with its places

                return:
                    bool (False if it is not conform, already saved, or if one of its places is in another domicile)
        """
        success = False
        failure = ""

        with self._managerLock:
            element = DomicileTool.get_element(domicile)
            savedDomiciles = self.read_domiciles()

            if element is None:
                domicile = None
                failure = "value not conform"
            elif savedDomiciles is None:
                failure = "domiciles not available"
            elif element["uuid"] in [savedDomicile.domicileId for savedDomicile in savedDomiciles["domiciles"]] + savedDomiciles["damagedUuids"]:
                failure = "domicile already exists"
            elif self.find_used_place(domicile, savedDomiciles["domiciles"]) is not None:
                self.emit_domicile_event("placeAlreadyExists", domicile, "", self.find_used_place(domicile, savedDomiciles["domiciles"]))
            elif self._elementStorage.save_element(element):
                success = True
                self.emit_domicile_event("registered", domicile)
            else:
                failure = "domicile not saved"

            if failure != "":
                self.emit_domicile_event("failedRegister", domicile, failure)

        return success

    def remove_domicile(self, domicileId: str):
        """
            method used for remove a domicile and its places
            (its devices are not changed: their manager must give them another domicile)

                return:
                    bool (False if it does not exist)
        """
        success = False

        with self._managerLock:
            domicile = self.get_domicile(domicileId)

            if domicile is None:
                self.emit_domicile_event("notFound", None, "", None, domicileId)
            elif self._elementStorage.remove_element(domicileId):
                success = True
                self.emit_domicile_event("unregistered", domicile)
            else:
                self.emit_domicile_event("failedUnregister", domicile, "domicile not saved")

        return success

    def update_domicile(self, domicile: Domicile):
        """
            method used for save a copy of a domicile given by the manager, after its modification
            (each difference with the saved domicile gives its event. A change made by another program since the reading is lost: for only one value, prefer the other methods)

                return:
                    bool (False if it does not exist or if it is not conform)
        """
        success = False

        with self._managerLock:
            if DomicileTool.get_element(domicile) is None:
                self.emit_domicile_event("failedUpdate", None, "value not conform")
            else:
                otherDomiciles = [savedDomicile for savedDomicile in self.get_domiciles() or [] if savedDomicile.domicileId != domicile.domicileId]
                usedPlace = self.find_used_place(domicile, otherDomiciles)

                if usedPlace is not None:
                    self.emit_domicile_event("placeAlreadyExists", domicile, "", usedPlace)
                else:
                    success = self.change_domicile(domicile.domicileId, lambda savedDomicile: domicile, "failedUpdate")

        return success

    def change_domicile(self, domicileId: str, method, failedOperation: str = "failedUpdate", attributeName: str = "", newValue=None, place: Place = None):
        """
            method used for read a domicile, change it, save it and signal what changed, without another change at the same time, even by another program
            (method: it receives the domicile and changes it, then returns True, or the domicile which replaces it, or False for refuse the change)
            (failedOperation: key of get_event_classes, attributeName, newValue and place: given to the event of the failure)

                example:
                    manager.change_domicile(domicileId, lambda domicile: domicile.update({"tags": ["family"]}))

                return:
                    bool (True also if there is nothing to change)
        """
        success = False
        state = {"old": None, "new": None, "failure": "domicile not saved"}

        def change(element):
            newElement = None
            state["old"] = DomicileTool.build_domicile(element)
            newDomicile = DomicileTool.build_domicile(element)

            if newDomicile is None:
                state["failure"] = "domicile damaged"
            else:
                try:
                    answer = method(newDomicile)
                except Exception as error:
                    # the text of the error can contain a value: it is not kept
                    answer = False

                if self.check_attribute_type_conformity(answer, Domicile):
                    newDomicile = answer

                newElement = DomicileTool.get_element(newDomicile, element)

                if answer is False or newElement is None or newElement["uuid"] != element["uuid"]:
                    state["failure"] = "value not conform"
                    newElement = None
                else:
                    state["new"] = newDomicile

                    if DomicileTool.compare_domiciles(state["old"], newDomicile) == []:
                        state["failure"] = ""
                        newElement = None

            return newElement

        with self._managerLock:
            if self.is_available() == False:
                self.emit_domicile_event(failedOperation, None, "domiciles not available", place, domicileId, attributeName, newValue)
            elif self._elementStorage.read_element(domicileId) is None:
                self.emit_domicile_event("notFound", None, "", None, domicileId)
            elif self._elementStorage.change_element(domicileId, change):
                success = True

                # the storage is free: on_event can use the manager
                for event in self.create_domicile_events(state["old"], state["new"]):
                    self.emit_event(event)
            elif state["failure"] == "":
                success = True
            else:
                self.emit_domicile_event(failedOperation, state["old"], state["failure"], place, domicileId, attributeName, newValue)

        return success

    def rename_domicile(self, domicileId: str, domicileName: str):
        """
            method used for change the name of a domicile

                return:
                    bool (False if the domicile does not exist, or if a value is not conform)
        """
        def change(domicile):
            domicile.domicileName = domicileName

            return True

        return self.change_domicile(domicileId, change, "failedRename", "domicileName", domicileName)

    def set_domicile_status(self, domicileId: str, domicileStatus: str):
        """
            method used for change the status of a domicile (see DOMICILE_STATUSES, an other text is accepted)

                return:
                    bool (False if the domicile does not exist, or if a value is not conform)
        """
        def change(domicile):
            domicile.domicileStatus = domicileStatus

            return True

        return self.change_domicile(domicileId, change, "failedChangeStatus", "domicileStatus", domicileStatus)

    def set_domicile_floors_count(self, domicileId: str, domicileFloorsCount: int):
        """
            method used for change the number of floors of a domicile, above the ground floor

                return:
                    bool (False if the domicile does not exist, or if a value is not conform)
        """
        def change(domicile):
            domicile.domicileFloorsCount = domicileFloorsCount

            return True

        return self.change_domicile(domicileId, change, "failedChangeFloorsCount", "domicileFloorsCount", domicileFloorsCount)

    def set_domicile_dimensions(self, domicileId: str, domicileLength: float = None, domicileWidth: float = None, domicileHeight: float = None):
        """
            method used for change the three dimensions of a domicile, in meters (None: not known)

                return:
                    bool (False if the domicile does not exist, or if a value is not conform)
        """
        def change(domicile):
            domicile.domicileLength = domicileLength
            domicile.domicileWidth = domicileWidth
            domicile.domicileHeight = domicileHeight

            return True

        return self.change_domicile(domicileId, change, "failedChangeDimensions", "", None)

    def set_domicile_files(self, domicileId: str, domicilePlanFile: str = "", domicileModelFile: str = ""):
        """
            method used for change the files which show a domicile in 2D and in 3D ("": no file)

                return:
                    bool (False if the domicile does not exist, or if a value is not conform)
        """
        def change(domicile):
            domicile.domicilePlanFile = domicilePlanFile
            domicile.domicileModelFile = domicileModelFile

            return True

        return self.change_domicile(domicileId, change, "failedChangeFiles", "", None)

    """places methods"""
    def get_place(self, placeId: str):
        """
            method used for get a place from its placeId, whatever its domicile

                example, place of a device:
                    manager.get_place(device.homeAutomationDevicePlaceId)

                return:
                    Place (a copy, None if it does not exist)
        """
        place = None
        domicile = self.get_place_domicile(placeId)

        if domicile is not None:
            place = domicile.get_place(placeId)

        return place

    def get_place_domicile(self, placeId: str):
        """
            method used for get the domicile which has a place

                return:
                    Domicile (a copy, None if no domicile has this place)
        """
        foundDomicile = None

        for domicile in self.get_domiciles() or []:
            if domicile.have_place(placeId):
                foundDomicile = domicile

        return foundDomicile

    def find_used_place(self, domicile: Domicile, otherDomiciles: list):
        """
            method used for find a place of a domicile which is already in another one

                return:
                    Place (None if there is none)
        """
        usedPlace = None

        for place in domicile.domicilePlaces:
            if any(otherDomicile.have_place(place.placeId) for otherDomicile in otherDomiciles):
                usedPlace = place

        return usedPlace

    def add_place(self, domicileId: str, place: Place):
        """
            method used for add a room or an exterior to a domicile

                return:
                    bool (False if the domicile does not exist, if the place is not conform or already in a domicile)
        """
        success = False

        with self._managerLock:
            if self.check_attribute_type_conformity(place, Place) == False or place.check_conformity() == False:
                self.emit_domicile_event("failedAddPlace", self.get_domicile(domicileId), "value not conform", None, domicileId, "domicilePlaces")
            elif self.get_place(place.placeId) is not None:
                self.emit_domicile_event("placeAlreadyExists", self.get_place_domicile(place.placeId), "", place)
            else:
                success = self.change_domicile(domicileId, lambda domicile: domicile.add_place(place), "failedAddPlace", "domicilePlaces", place.placeName, place)

        return success

    def remove_place(self, placeId: str):
        """
            method used for remove a place from its domicile
            (its devices are not changed: their manager must give them another place)

                return:
                    bool (False if it does not exist)
        """
        success = False

        with self._managerLock:
            domicile = self.get_place_domicile(placeId)

            if domicile is None:
                self.emit_domicile_event("placeNotFound", None, "", None, "", "", None, placeId)
            else:
                success = self.change_domicile(domicile.domicileId, lambda savedDomicile: savedDomicile.remove_place(placeId), "failedRemovePlace", "domicilePlaces", None, domicile.get_place(placeId))

        return success

    def update_place(self, place: Place):
        """
            method used for save a copy of a place given by the manager, after its modification (name, type, dimensions, floor...)

                example:
                    room = manager.get_place(placeId)
                    room.placeName = "Salon"
                    manager.update_place(room)

                return:
                    bool (False if it does not exist or if it is not conform)
        """
        success = False

        def change(domicile):
            domicile.domicilePlaces = [place if savedPlace.placeId == place.placeId else savedPlace for savedPlace in domicile.domicilePlaces]

            return True

        with self._managerLock:
            if self.check_attribute_type_conformity(place, Place) == False or place.check_conformity() == False:
                self.emit_place_event("failedUpdatePlace", None, "value not conform")
            elif self.get_place_domicile(place.placeId) is None:
                self.emit_domicile_event("placeNotFound", None, "", place)
            else:
                success = self.change_domicile(self.get_place_domicile(place.placeId).domicileId, change, "failedUpdatePlace", "", None, place)

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here and not at the beginning of the file: only the programs which use the manager load them)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.domicileEvents.domicileStorageEvents.domicileRegistered import DomicileRegistered
        from classes.events.domicileEvents.domicileStorageEvents.domicileUnregistered import DomicileUnregistered
        from classes.events.domicileEvents.domicileLifeCycleEvents.domicileUpdated import DomicileUpdated
        from classes.events.domicileEvents.domicileOperationEvents.domicileRenamed import DomicileRenamed
        from classes.events.domicileEvents.domicileOperationEvents.domicileStatusChanged import DomicileStatusChanged
        from classes.events.domicileEvents.domicileOperationEvents.domicileFloorsCountChanged import DomicileFloorsCountChanged
        from classes.events.domicileEvents.domicileOperationEvents.domicileDimensionsChanged import DomicileDimensionsChanged
        from classes.events.domicileEvents.domicileOperationEvents.domicileFilesChanged import DomicileFilesChanged
        from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceAdded import DomicilePlaceAdded
        from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceRemoved import DomicilePlaceRemoved
        from classes.events.placeEvents.placeLifeCycleEvents.placeUpdated import PlaceUpdated
        from classes.events.placeEvents.placeOperationEvents.placeRenamed import PlaceRenamed
        from classes.events.placeEvents.placeOperationEvents.placeTypeChanged import PlaceTypeChanged
        from classes.events.placeEvents.placeOperationEvents.placeDimensionsChanged import PlaceDimensionsChanged
        from classes.events.placeEvents.placeOperationEvents.placeFilesChanged import PlaceFilesChanged
        from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomUpdated import RoomUpdated
        from classes.events.placeEvents.roomEvents.roomOperationEvents.roomRenamed import RoomRenamed
        from classes.events.placeEvents.roomEvents.roomOperationEvents.roomTypeChanged import RoomTypeChanged
        from classes.events.placeEvents.roomEvents.roomOperationEvents.roomDimensionsChanged import RoomDimensionsChanged
        from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFilesChanged import RoomFilesChanged
        from classes.events.placeEvents.roomEvents.roomOperationEvents.roomFloorChanged import RoomFloorChanged
        from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorUpdated import ExteriorUpdated
        from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorRenamed import ExteriorRenamed
        from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorTypeChanged import ExteriorTypeChanged
        from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorDimensionsChanged import ExteriorDimensionsChanged
        from classes.events.placeEvents.exteriorEvents.exteriorOperationEvents.exteriorFilesChanged import ExteriorFilesChanged
        from classes.events.errors.domicileErrors.domicileStorageErrors.failedRegisterDomicile import FailedRegisterDomicile
        from classes.events.errors.domicileErrors.domicileStorageErrors.failedUnregisterDomicile import FailedUnregisterDomicile
        from classes.events.errors.domicileErrors.domicileStorageErrors.failedLoadDomicile import FailedLoadDomicile
        from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicile import FailedUpdateDomicile
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedRenameDomicile import FailedRenameDomicile
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileStatus import FailedChangeDomicileStatus
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFloorsCount import FailedChangeDomicileFloorsCount
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileDimensions import FailedChangeDomicileDimensions
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFiles import FailedChangeDomicileFiles
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedAddDomicilePlace import FailedAddDomicilePlace
        from classes.events.errors.domicileErrors.domicileOperationErrors.failedRemoveDomicilePlace import FailedRemoveDomicilePlace
        from classes.events.errors.domicileErrors.domicileOperationErrors.domicileNotFound import DomicileNotFound
        from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceNotFound import DomicilePlaceNotFound
        from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceAlreadyExists import DomicilePlaceAlreadyExists
        from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlace import FailedUpdatePlace
        from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedUpdateRoom import FailedUpdateRoom
        from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExterior import FailedUpdateExterior

        return {
            **HomeAutomationManager.get_event_classes(self),
            "registered": DomicileRegistered,
            "unregistered": DomicileUnregistered,
            "updated": DomicileUpdated,
            "renamed": DomicileRenamed,
            "statusChanged": DomicileStatusChanged,
            "floorsCountChanged": DomicileFloorsCountChanged,
            "dimensionsChanged": DomicileDimensionsChanged,
            "filesChanged": DomicileFilesChanged,
            "placeAdded": DomicilePlaceAdded,
            "placeRemoved": DomicilePlaceRemoved,
            "placeUpdated": PlaceUpdated,
            "placeRenamed": PlaceRenamed,
            "placeTypeChanged": PlaceTypeChanged,
            "placeDimensionsChanged": PlaceDimensionsChanged,
            "placeFilesChanged": PlaceFilesChanged,
            "roomUpdated": RoomUpdated,
            "roomRenamed": RoomRenamed,
            "roomTypeChanged": RoomTypeChanged,
            "roomDimensionsChanged": RoomDimensionsChanged,
            "roomFilesChanged": RoomFilesChanged,
            "roomFloorChanged": RoomFloorChanged,
            "exteriorUpdated": ExteriorUpdated,
            "exteriorRenamed": ExteriorRenamed,
            "exteriorTypeChanged": ExteriorTypeChanged,
            "exteriorDimensionsChanged": ExteriorDimensionsChanged,
            "exteriorFilesChanged": ExteriorFilesChanged,
            "failedRegister": FailedRegisterDomicile,
            "failedUnregister": FailedUnregisterDomicile,
            "failedLoad": FailedLoadDomicile,
            "failedUpdate": FailedUpdateDomicile,
            "failedRename": FailedRenameDomicile,
            "failedChangeStatus": FailedChangeDomicileStatus,
            "failedChangeFloorsCount": FailedChangeDomicileFloorsCount,
            "failedChangeDimensions": FailedChangeDomicileDimensions,
            "failedChangeFiles": FailedChangeDomicileFiles,
            "failedAddPlace": FailedAddDomicilePlace,
            "failedRemovePlace": FailedRemoveDomicilePlace,
            "notFound": DomicileNotFound,
            "placeNotFound": DomicilePlaceNotFound,
            "placeAlreadyExists": DomicilePlaceAlreadyExists,
            "failedUpdatePlace": FailedUpdatePlace,
            "failedUpdateRoom": FailedUpdateRoom,
            "failedUpdateExterior": FailedUpdateExterior
        }

    def get_place_operation(self, operation: str, place: Place):
        """
            method used for get the name of the operation of the class of a place: a room has its own events

                example:
                    "placeRenamed", room -> "roomRenamed"

                return:
                    str
        """
        category = "Place"

        if self.check_attribute_type_conformity(place, Room):
            category = "Room"
        elif self.check_attribute_type_conformity(place, Exterior):
            category = "Exterior"

        return operation.replace("Place", category).replace("place", category.lower())

    def create_domicile_events(self, oldDomicile: Domicile, newDomicile: Domicile):
        """
            method used for create the events of what changed in a domicile, used also by DomicileMonitor
            (oldDomicile: None for a new domicile, newDomicile: None for a removed domicile)

                return:
                    list(Event) ([] without change)
        """
        events = []

        if oldDomicile is None:
            events.append(self.create_domicile_event("registered", newDomicile))
        elif newDomicile is None:
            events.append(self.create_domicile_event("unregistered", oldDomicile))
        else:
            for change in DomicileTool.compare_domiciles(oldDomicile, newDomicile):
                if change["operation"] in ["placeAdded", "placeRemoved"] or change["place"] is None:
                    event = self.create_domicile_event(change["operation"], newDomicile, "", change["place"], "", change["attributeName"], change["newValue"])
                    changedClass = "domicile"
                else:
                    event = self.create_place_event(change["operation"], change["place"], f"domicile: {newDomicile.domicileName}")
                    changedClass = "place"

                # DomicileUpdated and PlaceUpdated do not have these attributes
                if hasattr(event, f"{changedClass}OldValue"):
                    event.update({f"{changedClass}AttributeName": change["attributeName"], f"{changedClass}OldValue": change["oldValue"], f"{changedClass}NewValue": change["newValue"]})
                else:
                    event.subEvent = f"changed: {change['attributeName']}"

                events.append(event)

        return events

    def create_domicile_event(self, operation: str, domicile: Domicile = None, subEvent: str = "", place: Place = None, domicileId: str = "", attributeName: str = "", newValue=None, placeId: str = ""):
        """
            method used for create an event about a domicile
            (domicileId and placeId: used if the domicile or the place is not known, attributeName and newValue: value asked)

                return:
                    Event
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if domicile is not None:
            event.set_target_from_domicile(domicile)
        elif self.check_attribute_type_conformity(domicileId, str):
            event.targetClassUuid = domicileId

        # only the events of an operation have these attributes
        if hasattr(event, "domicileNewValue"):
            if attributeName != "":
                event.domicileAttributeName = attributeName

            event.domicileNewValue = DomicileTool.get_value_text(newValue)

            if place is not None:
                event.set_place_from_instance(place)
            elif self.check_attribute_type_conformity(placeId, str):
                event.domicilePlaceId = placeId

        return event

    def create_place_event(self, operation: str, place: Place = None, subEvent: str = ""):
        """
            method used for create an event about a place, in the class of its category (room, exterior...)

                return:
                    Event
        """
        event = self.get_event_classes()[self.get_place_operation(operation, place)](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if place is not None:
            event.set_target_from_place(place)

        return event

    def emit_domicile_event(self, operation: str, domicile: Domicile = None, subEvent: str = "", place: Place = None, domicileId: str = "", attributeName: str = "", newValue=None, placeId: str = ""):
        """
            method used for create an event about a domicile and emit it (see create_domicile_event)

                return:
                    bool (False if on_event failed)
        """
        if operation == "failedUpdatePlace":
            success = self.emit_place_event(operation, place, subEvent)
        else:
            success = self.emit_event(self.create_domicile_event(operation, domicile, subEvent, place, domicileId, attributeName, newValue, placeId))

        return success

    def emit_place_event(self, operation: str, place: Place = None, subEvent: str = ""):
        """
            method used for create an event about a place and emit it

                return:
                    bool (False if on_event failed)
        """
        return self.emit_event(self.create_place_event(operation, place, subEvent))

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the names of the domicile and of the place

                return:
                    str
        """
        names = [getattr(event, name, "") for name in ["targetDomicileName", "targetPlaceName", "domicilePlaceName"]]

        return ": ".join(text for text in [event.event, *names, event.subEvent] if text != "")
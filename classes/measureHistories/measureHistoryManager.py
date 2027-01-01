"""extra import"""
import os
import time
from datetime import datetime

"""core imports"""
from globalValues import MEASURE_HISTORY_CLEAN_INTERVAL
from globalValues import MEASURE_HISTORY_FILE_NAME
from globalValues import MEASURE_HISTORY_KEPT_DURATION
from globalValues import MEASURE_HISTORY_LOG_FILE_NAME
from globalValues import MEASURE_HISTORY_LONG_KEPT_DURATION
from globalValues import MEASURE_HISTORY_MAX_WAITING_POINTS
from globalValues import MEASURE_HISTORY_POINT_DURATION
from globalValues import MEASURE_HISTORY_SAVE_INTERVAL
from globalValues import MEASURE_SENSOR_SUMMED_TYPES
from globalValues import MEASURE_SENSOR_UNITS
from globalValues import SECONDS_PER_DAY
from classes.measureHistories.measureHistory import MeasureHistory
from classes.storages.elementManager import *
from classes.storages.measureHistoryStorage import MeasureHistoryStorage
from classes.tools.measureHistoryTools.measureHistoryTool import MeasureHistoryTool

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history manager"
BASIC_CLASS_DESCRIPTION = "class which keeps the measures (temperature, humidity, power...) and gives their history"

class MeasureHistoryManager(ElementManager):
    """
        class which keeps the measures (temperature, humidity, power...) and gives their history

            a source is what measures: a device of the house, but also a program (the temperature of the processor...)
            the history of a place is calculated from the ones of the sources which were in it: nothing is copied in the place

            protection of the memory card of a Raspberry Pi:
            - the measures of 5 minutes make only one point (average, smallest and biggest measure)
            - the points wait in the memory and are written together, every 15 minutes: call save_measures or close at the end of the program
            - a power cut only loses these last minutes
            - after one month the points are gathered by hour, and after two years they are removed: see get_kept_durations

            example:
            manager = MeasureHistoryManager.create_computer_manager(historyDirectory)

            manager.record_measure(sensor.uuid, MEASURE_SENSOR_TEMPERATURE, 21.5, "°C", room.placeId, "Capteur du salon")
            manager.get_history(sensor.uuid, MEASURE_SENSOR_TEMPERATURE)         -> MeasureHistory of the last 24 hours
            manager.get_place_history(room.placeId, MEASURE_SENSOR_TEMPERATURE, startDatetime, endDatetime)

            for record the sensors of the house alone: see MeasureMonitor

            security:
            the measures are never in the log, in an event or in an error: only the type, the source and the number of points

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

                measure histories informations:
                    waitingPointsCount: number of points which wait for the next writing (int) (readonly)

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
                    create_computer_manager: method used by the programs for share the history kept in a folder of this computer (return: MeasureHistoryManager)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryManager)

                opening methods:
                    open: method used for choose where the measures are kept (return: bool (False if the class is locked or if the storage is not ready))
                    close: method used at the end of a program: the waiting measures are written, then the storage is closed (return: bool (False if the manager is locked or not open, or if the measures can not be written: nothing is closed))

                recording methods:
                    record_measure: method used for record a measure: it waits in the memory, then it is written with the others (return: bool (False if the manager is locked or not open, or if a value is not conform))
                    build_element: method used by record_measure for describe the history of a measure (return: dict (None if a value is not conform))

                saving methods:
                    is_save_needed: method used for know if the waiting measures must be written now (return: bool)
                    save_measures: method used for write the waiting measures, with only one writing: called alone every 15 minutes, and by the program before its end (return: bool (True if nothing waits anymore))
                    forget_oldest_points: method used when the measures can not be written: the memory of the program must not grow without end, see MEASURE_HISTORY_MAX_WAITING_POINTS (return: int (number of forgotten points))
                    get_kept_durations: method used for know how long the points are kept, written again by a mod for keep them longer or not as long (return: tuple (duration of the points of 5 minutes, duration of the points of one hour, in seconds))
                    clean_histories: method used for gather and remove the old points: called alone once a day (return: bool (False if the manager is locked or not open, or if the history can not be written))

                get methods:
                    get_elements: method used for get the description of all the histories, the ones which are not yet written too (return: list(dict) (None if they can not be read))
                    get_histories: method used for get all the histories without their points, for propose them to the user (return: list(MeasureHistory) ([] if they can not be read, see is_available))
                    get_source_measures: method used for get the types of the measures known for a source (return: list(str) (example: ["humidity", "temperature"]))
                    get_place_measures: method used for get the types of the measures known for a place (return: list(str) (example: ["humidity", "temperature"]))
                    get_history: method used for get the history of a source, in all the places where it was (return: MeasureHistory (without point if nothing was measured, None if the period is not conform or if it can not be read))
                    get_place_history: method used for get the history of a room or of an exterior, calculated from all the sources which were in it (return: MeasureHistory (without point if nothing was measured, None if the period is not conform or if it can not be read))

                reading methods:
                    read_history: method used by the get methods for read the points of several histories and make only one of them (return: MeasureHistory (None if the period is not conform or if the points can not be read))
                    read_sources_points: method used by read_history for get the points of each source, the ones which are not yet written too (return: dict ({sourceId: {time: numbers}}, None if they can not be read))
                    build_history: method used for build the class given to the programs, written again by a mod which has its own one (return: MeasureHistory)

                removing methods:
                    remove_source_histories: method used for remove the past of a source, example: a device which was given to someone else (return: bool (False if the manager is locked, if nothing is known, or if the history can not be written))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the source and the type of the measure (return: str)
                    emit_history_event: method used for create an event about a history and emit it: it is written in the log and given to on_event (return: bool (False if on_event failed))
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # {uuid of the history: {"element": history, "points": {time: numbers}}}, points not yet written. Never saved with the class
            self._waitingHistories = {}

            # histories already known: a new one is signaled
            self._knownUuids = set()

            # monotonic: clock which never goes back, even if the hour of the computer is changed
            self._lastSaveTime = time.monotonic()
            self._lastCleanTime = None

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(historyDirectory: str):
        """
            method used by the programs for share the history kept in a folder of this computer
            (if it can not be read, nothing is recorded: see is_available)

                return:
                    MeasureHistoryManager
        """
        storage = MeasureHistoryStorage(storageName="measures", storagePath=os.path.join(historyDirectory, MEASURE_HISTORY_FILE_NAME))
        manager = MeasureHistoryManager(managerName="measures", logFilePath=os.path.join(historyDirectory, MEASURE_HISTORY_LOG_FILE_NAME), readOnly=False)
        storage.open()
        manager.open(storage)

        return manager

    ###Properties###
    @property
    def waitingPointsCount(self):
        return sum(len(waiting["points"]) for waiting in list(self._waitingHistories.values()))

    @waitingPointsCount.setter
    def waitingPointsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """opening methods"""
    def open(self, storage: MeasureHistoryStorage):
        """
            method used for choose where the measures are kept

                return:
                    bool (False if the class is locked or if the storage is not ready)
        """
        success = False

        if self.check_attribute_type_conformity(storage, MeasureHistoryStorage):
            with self._managerLock:
                # the waiting points belong to the previous storage
                self.save_measures()
                success = ElementManager.open(self, storage)

                if success:
                    self._waitingHistories = {}
                    self._knownUuids = {element["uuid"] for element in storage.read_elements() or []}
                    self._lastSaveTime = time.monotonic()
                    self._lastCleanTime = None

        return success

    def close(self):
        """
            method used at the end of a program: the waiting measures are written, then the storage is closed

                return:
                    bool (False if the manager is locked or not open, or if the measures can not be written: nothing is closed)
        """
        success = False

        if self.readOnly == False and self.managerIsOpen:
            with self._managerLock:
                if self.save_measures():
                    success = self._elementStorage.close()
                    self._elementStorage = None

        return success

    """recording methods"""
    def record_measure(self, sourceId: str, measureType: str, measure: float, unit: str = "", placeId: str = "", sourceName: str = "", measureDatetime: datetime = None):
        """
            method used for record a measure: it waits in the memory, then it is written with the others
                - sourceId: what measures, example: the uuid of a device. unit: "" for the usual one of the type
                - placeId: place of the source, "" if it has no place. measureDatetime: None for now

                return:
                    bool (False if the manager is locked or not open, or if a value is not conform)
        """
        success = False
        isNew = False
        element = None

        if self.readOnly == False and self.managerIsOpen:
            timestamp = MeasureHistoryTool.get_timestamp(measureDatetime)
            element = self.build_element(measureType, unit, sourceId, placeId, sourceName)

            if element is None or timestamp is None or MeasureHistory.check_measure_conformity(measure) == False:
                self.emit_history_event("failedRecord", element, "measure not conform")
            else:
                with self._managerLock:
                    isNew = element["uuid"] not in self._knownUuids
                    self._knownUuids.add(element["uuid"])
                    waiting = self._waitingHistories.setdefault(element["uuid"], {"element": element, "points": {}})
                    # the source can have a new name
                    waiting["element"] = element
                    pointTime = MeasureHistoryTool.get_point_time(timestamp, MEASURE_HISTORY_POINT_DURATION)
                    waiting["points"][pointTime] = MeasureHistoryTool.add_measure(waiting["points"].get(pointTime), measure)
                    success = True

                # after the lock: on_event can wait for another thread
                if isNew:
                    self.emit_history_event("registered", element)

                if self.is_save_needed():
                    self.save_measures()

        return success

    def build_element(self, measureType: str, unit: str, sourceId: str, placeId: str, sourceName: str):
        """
            method used by record_measure for describe the history of a measure

                return:
                    dict (None if a value is not conform)
        """
        element = None

        if all(MeasureHistory.check_text_conformity(text) for text in [measureType, unit, sourceId, placeId]) and measureType != "" and sourceId != "":
            unit = unit or MEASURE_SENSOR_UNITS.get(measureType, "")
            element = {
                "uuid": MeasureHistoryTool.get_history_uuid(measureType, unit, sourceId, placeId),
                "type": measureType,
                "unit": unit,
                "sourceId": sourceId,
                "sourceName": MeasureHistoryTool.get_clean_text(sourceName),
                "placeId": placeId
            }

        return element

    """saving methods"""
    def is_save_needed(self):
        """
            method used for know if the waiting measures must be written now

                return:
                    bool
        """
        return time.monotonic() - self._lastSaveTime >= MEASURE_HISTORY_SAVE_INTERVAL

    def save_measures(self):
        """
            method used for write the waiting measures, with only one writing: called alone every 15 minutes, and by the program before its end
            (if they can not be written, they wait for the next time)

                return:
                    bool (True if nothing waits anymore)
        """
        success = False
        pointsCount = 0

        if self.readOnly == False and self.managerIsOpen:
            with self._managerLock:
                self._lastSaveTime = time.monotonic()
                pointsCount = self.waitingPointsCount
                success = pointsCount == 0 or self._elementStorage.save_points(list(self._waitingHistories.values()))

                if success:
                    self._waitingHistories = {}
                else:
                    self.forget_oldest_points()

            if success == False:
                self.emit_history_event("failedSave", None, "history not written", extraData={"waitingPointsCount": self.waitingPointsCount})
            elif pointsCount > 0:
                self.emit_history_event("saved", None, extraData={"pointsCount": pointsCount})

                if self._lastCleanTime is None or time.monotonic() - self._lastCleanTime >= MEASURE_HISTORY_CLEAN_INTERVAL:
                    self.clean_histories()

        return success

    def forget_oldest_points(self):
        """
            method used when the measures can not be written: the memory of the program must not grow without end, see MEASURE_HISTORY_MAX_WAITING_POINTS

                return:
                    int (number of forgotten points)
        """
        times = sorted((pointTime, historyUuid) for historyUuid, waiting in self._waitingHistories.items() for pointTime in waiting["points"])
        forgottenPoints = times[:max(0, len(times) - MEASURE_HISTORY_MAX_WAITING_POINTS)]

        for pointTime, historyUuid in forgottenPoints:
            del self._waitingHistories[historyUuid]["points"][pointTime]

        return len(forgottenPoints)

    def get_kept_durations(self):
        """
            method used for know how long the points are kept, written again by a mod for keep them longer or not as long

                return:
                    tuple (duration of the points of 5 minutes, duration of the points of one hour, in seconds)
        """
        return (MEASURE_HISTORY_KEPT_DURATION, MEASURE_HISTORY_LONG_KEPT_DURATION)

    def clean_histories(self):
        """
            method used for gather and remove the old points: called alone once a day

                return:
                    bool (False if the manager is locked or not open, or if the history can not be written)
        """
        success = False

        if self.readOnly == False and self.managerIsOpen:
            self._lastCleanTime = time.monotonic()
            currentTime = MeasureHistoryTool.get_timestamp()
            keptDuration, longKeptDuration = self.get_kept_durations()
            result = self._elementStorage.clean_points(currentTime - keptDuration, currentTime - longKeptDuration)
            success = result is not None

            if success == False:
                self.emit_history_event("failedClean", None, "history not written")
            # a cleaning which had nothing to do is not an information
            elif any(result.values()):
                self.emit_history_event("cleaned", None, extraData=result)

        return success

    """get methods"""
    def get_elements(self):
        """
            method used for get the description of all the histories, the ones which are not yet written too

                return:
                    list(dict) (None if they can not be read)
        """
        elements = None

        if self.managerIsOpen:
            with self._managerLock:
                elements = self._elementStorage.read_elements()

                if elements is not None:
                    savedUuids = [element["uuid"] for element in elements]
                    elements += [dict(waiting["element"]) for historyUuid, waiting in self._waitingHistories.items() if historyUuid not in savedUuids]

        return elements

    def get_histories(self):
        """
            method used for get all the histories without their points, for propose them to the user
            (a source which was in two places has two histories)

                return:
                    list(MeasureHistory) ([] if they can not be read, see is_available)
        """
        return [self.build_history(element) for element in self.get_elements() or []]

    def get_source_measures(self, sourceId: str):
        """
            method used for get the types of the measures known for a source

                return:
                    list(str) (example: ["humidity", "temperature"])
        """
        return sorted({element["type"] for element in self.get_elements() or [] if element["sourceId"] == sourceId})

    def get_place_measures(self, placeId: str):
        """
            method used for get the types of the measures known for a place

                return:
                    list(str) (example: ["humidity", "temperature"])
        """
        return sorted({element["type"] for element in self.get_elements() or [] if placeId != "" and element["placeId"] == placeId})

    def get_history(self, sourceId: str, measureType: str, startDatetime: datetime = None, endDatetime: datetime = None):
        """
            method used for get the history of a source, in all the places where it was
            (endDatetime: None for now, startDatetime: None for one day before the end)

                return:
                    MeasureHistory (without point if nothing was measured, None if the period is not conform or if it can not be read)
        """
        history = None
        elements = self.get_elements()

        if elements is not None:
            sourceElements = [element for element in elements if element["sourceId"] == sourceId and element["type"] == measureType]
            history = self.read_history(sourceElements, {"type": measureType, "sourceId": sourceId}, startDatetime, endDatetime)

        return history

    def get_place_history(self, placeId: str, measureType: str, startDatetime: datetime = None, endDatetime: datetime = None):
        """
            method used for get the history of a room or of an exterior, calculated from all the sources which were in it
            (the average of the sources, or their sum for the power and the energy, like PlaceTool)

                return:
                    MeasureHistory (without point if nothing was measured, None if the period is not conform or if it can not be read)
        """
        history = None
        elements = self.get_elements()

        if elements is not None:
            placeElements = [element for element in elements if placeId != "" and element["placeId"] == placeId and element["type"] == measureType]
            history = self.read_history(placeElements, {"type": measureType, "placeId": placeId}, startDatetime, endDatetime)

        return history

    """reading methods"""
    def read_history(self, elements: list, description: dict, startDatetime: datetime, endDatetime: datetime):
        """
            method used by the get methods for read the points of several histories and make only one of them

                return:
                    MeasureHistory (None if the period is not conform or if the points can not be read)
        """
        history = None
        endTime = MeasureHistoryTool.get_timestamp(endDatetime)
        startTime = None

        if endTime is not None:
            startTime = endTime - SECONDS_PER_DAY

            if startDatetime is not None:
                startTime = MeasureHistoryTool.get_timestamp(startDatetime)

        if startTime is not None and startTime < endTime:
            pointDuration = MeasureHistoryTool.choose_point_duration(startTime, endTime)
            unit = MEASURE_SENSOR_UNITS.get(description["type"], "")
            units = [element["unit"] for element in elements]

            # two different units can not be mixed: the usual one is kept, or the last one used
            if units != [] and unit not in units:
                unit = units[-1]

            elements = [element for element in elements if element["unit"] == unit]

            # a period until now: the current second is read too, a point which begins right now would be forgotten otherwise
            if endTime >= MeasureHistoryTool.get_timestamp():
                endTime += 1

            sourcesPoints = self.read_sources_points(elements, startTime, endTime, pointDuration)

            if sourcesPoints is not None:
                points = MeasureHistoryTool.combine_sources(list(sourcesPoints.values()), description["type"] in MEASURE_SENSOR_SUMMED_TYPES)
                sourceName = ""

                if "sourceId" in description and elements != []:
                    sourceName = elements[-1]["sourceName"]

                history = self.build_history({**description, "unit": unit, "sourceName": sourceName}, pointDuration, MeasureHistoryTool.build_points(points))

        return history

    def read_sources_points(self, elements: list, startTime: int, endTime: int, pointDuration: int):
        """
            method used by read_history for get the points of each source, the ones which are not yet written too

                return:
                    dict ({sourceId: {time: numbers}}, None if they can not be read)
        """
        sourcesPoints = None

        # the points must not be written between the two readings: they would be counted two times
        with self._managerLock:
            savedPoints = self._elementStorage.read_points([element["uuid"] for element in elements], startTime, endTime, pointDuration)

            if savedPoints is not None:
                sourcesPoints = {}

                for element in elements:
                    points = sourcesPoints.setdefault(element["sourceId"], {})
                    waitingPoints = self._waitingHistories.get(element["uuid"], {"points": {}})["points"]
                    MeasureHistoryTool.gather_points(points, savedPoints[element["uuid"]], pointDuration)
                    MeasureHistoryTool.gather_points(points, {pointTime: numbers for pointTime, numbers in waitingPoints.items() if startTime <= pointTime < endTime}, pointDuration)

        return sourcesPoints

    def build_history(self, element: dict, pointDuration: int = MEASURE_HISTORY_POINT_DURATION, points: list = None):
        """
            method used for build the class given to the programs, written again by a mod which has its own one

                return:
                    MeasureHistory
        """
        return MeasureHistory(measureHistoryType=element.get("type", ""),
                              measureHistoryUnit=element.get("unit", ""),
                              measureHistorySourceId=element.get("sourceId", ""),
                              measureHistorySourceName=element.get("sourceName", ""),
                              measureHistoryPlaceId=element.get("placeId", ""),
                              measureHistoryPointDuration=pointDuration,
                              measureHistoryPoints=points,
                              readOnly=False)

    """removing methods"""
    def remove_source_histories(self, sourceId: str, measureType: str = ""):
        """
            method used for remove the past of a source, example: a device which was given to someone else
            (measureType: "" for all its measures. The history begins again if the source still measures)

                return:
                    bool (False if the manager is locked, if nothing is known, or if the history can not be written)
        """
        success = False

        if self.readOnly == False:
            with self._managerLock:
                elements = [element for element in self.get_elements() or [] if element["sourceId"] == sourceId and measureType in ["", element["type"]]]
                uuids = [element["uuid"] for element in elements]

                if uuids != []:
                    savedUuids = [element["uuid"] for element in self._elementStorage.read_elements() or []]
                    # a history which was never written only exists in the memory
                    success = set(uuids).isdisjoint(savedUuids) or self._elementStorage.remove_histories(uuids)

                if success:
                    for historyUuid in uuids:
                        self._waitingHistories.pop(historyUuid, None)
                        self._knownUuids.discard(historyUuid)

            if elements == []:
                self.emit_history_event("notFound")

            for element in elements:
                if success:
                    self.emit_history_event("unregistered", element)
                else:
                    self.emit_history_event("failedUnregister", element, "history not written")

        return success

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import MeasureHistory)

                return:
                    dict ({operation: class})
        """
        from classes.events.measureHistoryEvents.measureHistoryOperationEvents.measureHistoryCleaned import MeasureHistoryCleaned
        from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryRegistered import MeasureHistoryRegistered
        from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistorySaved import MeasureHistorySaved
        from classes.events.measureHistoryEvents.measureHistoryStorageEvents.measureHistoryUnregistered import MeasureHistoryUnregistered
        from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedCleanMeasureHistory import FailedCleanMeasureHistory
        from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.failedRecordMeasureHistory import FailedRecordMeasureHistory
        from classes.events.errors.measureHistoryErrors.measureHistoryOperationErrors.measureHistoryNotFound import MeasureHistoryNotFound
        from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedSaveMeasureHistory import FailedSaveMeasureHistory
        from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedUnregisterMeasureHistory import FailedUnregisterMeasureHistory

        return {
            **ElementManager.get_event_classes(self),
            "registered": MeasureHistoryRegistered,
            "unregistered": MeasureHistoryUnregistered,
            "saved": MeasureHistorySaved,
            "cleaned": MeasureHistoryCleaned,
            "notFound": MeasureHistoryNotFound,
            "failedRecord": FailedRecordMeasureHistory,
            "failedSave": FailedSaveMeasureHistory,
            "failedClean": FailedCleanMeasureHistory,
            "failedUnregister": FailedUnregisterMeasureHistory
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the source and the type of the measure

                example:
                    "measure history registered: Capteur du salon: temperature"

                return:
                    str
        """
        text = ElementManager.get_event_text(self, event)
        details = [getattr(event, name, "") for name in ["targetMeasureHistorySourceName", "targetMeasureHistoryType"]]

        return ": ".join([text] + [detail for detail in details if detail != ""])

    def emit_history_event(self, operation: str, element: dict = None, subEvent: str = "", extraData: dict = None):
        """
            method used for create an event about a history and emit it: it is written in the log and given to on_event
                - element: description of the history, None if the event is not about only one history
                - extraData: details of the event, example: number of written points. Never the measures

                return:
                    bool (False if on_event failed)
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, extraData=extraData, sourceName=self.sourceName, readOnly=False)

        if element is not None:
            event.set_target_from_instance(self.build_history(element))

        return self.emit_event(event)

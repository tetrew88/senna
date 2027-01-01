"""extra import"""
import os
import sqlite3

"""core imports"""
from globalValues import MEASURE_HISTORY_LONG_POINT_DURATION
from globalValues import MEASURE_HISTORY_POINT_DURATION
from globalValues import STORAGE_LOCK_TIMEOUT
from classes.storages.elementStorage import *
from classes.tools.folderTools.folderTool import FolderTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history storage"
BASIC_CLASS_DESCRIPTION = "class which keeps the history of the measures in a database"

class MeasureHistoryStorage(ElementStorage):
    """
        class which keeps the history of the measures in a database: one file, without any program to install (sqlite3 is given with python)

            why not the encrypted file of the other elements: it is written again completely at each change, and a history has millions of numbers
            a database only writes the new points, which protects the memory card of a Raspberry Pi, and it is not damaged by a power cut

            an element is a history: {"uuid", "type", "unit", "sourceId", "sourceName", "placeId"}, created by save_points with its first points
            the points of a history are read and written by the points methods, see MeasureHistoryTool for their numbers

            example:
            storage = MeasureHistoryStorage(storageName="measures", storagePath="/home/tetrew/.senna/measures/measures.db", readOnly=False)
            storage.open()
            storage.save_points([{"element": {"uuid": "...", "type": "temperature", ...}, "points": {600: [42, 2, 20, 22]}}])
            storage.read_points(["..."], 0, 3600, 300)       -> {"...": {600: [42, 2, 20, 22]}}

            security:
            the file is not encrypted, only the user of the computer can read it: no secret value must be given to it

            limits:
            change_data, save_element and change_element write nothing: a history can not exist without points

            heritage:
                MainClass
                ElementStorage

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

                storageName: str

                storagePath: str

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

                storage informations:
                    storageName: name of the storage, written in its events, example: "domiciles" (str)
                    storageIsOpen: allow to know if the storage was opened (bool) (readonly)

                measure history storage informations:
                    storagePath: path of the database, "" for keep it in the memory of the program (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryStorage)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryStorage)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryStorage)

                check methods:
                    check_storagePath_conformity: method used for check the storagePath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                opening methods:
                    open: method used for open the database, the first time the folder and the file are created (return: bool (False if the file can not be used: it is damaged, or it is not a history))
                    close: method used for close the database: open can open it again (return: bool (False if it was not open))
                    create_tables: method used by open for create the tables of a new database (return: None)

                methods written again by the daughters:
                    is_ready: method used for know if the histories can be read now (return: bool)
                    read_data: method used for read all the histories, without their points (return: dict ({"elements": list(dict)}, None if they can not be read))
                    write_data: method used for write all the elements: always refused, see save_points (return: bool (False))
                    remove_element: method used for remove a history with all its points (return: bool (False if it does not exist or if the database can not be written))

                database methods:
                    read_rows: method used for read lines of the database (return: list(tuple) (None if they can not be read))
                    write_rows: method used for change the database: everything is written, or nothing if there is an error (return: object returned by the method (None if nothing is written))

                points methods:
                    save_points: method used for add points to histories, with only one writing. A point which already exists is gathered with the new one (return: bool (False if nothing is written))
                    put_points: method used by save_points for change the database (return: int (number of points))
                    read_points: method used for read the points of histories during a period, gathered by points of pointDuration (return: dict ({uuid: {time: [total, number of measures, smallest one, biggest one]}}, None if they can not be read))
                    remove_histories: method used for remove histories with all their points, with only one writing (return: bool (False if none of them exists or if the database can not be written))
                    take_histories: method used by remove_histories for change the database (return: int (number of removed histories))
                    clean_points: method used for lighten the database: the points older than gatheringTime are gathered by hour, and the ones older than oldestTime are removed (return: dict ({"gatheredPointsCount": int, "removedPointsCount": int, "removedHistoriesCount": int}, None if nothing is written))
                    gather_old_points: method used by clean_points for change the database (return: dict ({"gatheredPointsCount": int, "removedPointsCount": int, "removedHistoriesCount": int}))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, storagePath: str = "", storageName: str = "", id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryStorage", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryStorage", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementStorage.__init__(self,
                                    storageName=storageName,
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

            if self.check_attribute_type_conformity(storagePath, str):
                self._storagePath = storagePath
            else:
                raise TypeError("storagePath must be str")

            # connection to the database, which only exists in the current program, never saved
            self._storageConnection = None

        except Exception as error:
            raise error

    ###Properties###
    @property
    def storagePath(self):
        return self._storagePath

    @storagePath.setter
    def storagePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._storagePath = value
                self.update_update_informations()
            else:
                raise TypeError("storagePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def storageIsOpen(self):
        return self._storageConnection is not None

    @storageIsOpen.setter
    def storageIsOpen(self, value):
        raise PermissionError("readOnly attribute, see open")

    ###methods###
    """check methods"""
    def check_storagePath_conformity(self):
        """
            method used for check the storagePath attribute conformity

                return:
                    bool
        """
        storagePathIsConform = False

        if self.check_attribute_type_conformity(self.storagePath, str):
            storagePathIsConform = True

        return storagePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ElementStorage.check_attributes_conformity(self):
            if self.check_storagePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """opening methods"""
    def open(self):
        """
            method used for open the database, the first time the folder and the file are created

                return:
                    bool (False if the file can not be used: it is damaged, or it is not a history)
        """
        success = False

        with self._storageLock:
            self.close()

            try:
                if self.storagePath != "":
                    directory = os.path.dirname(self.storagePath)

                    if directory != "" and FolderTool.folder_exists(directory) == False:
                        FolderTool.create_folder(directory, createParents=True)

                # the lock of the storage replaces the one of sqlite: several threads use the same connection, never at the same time
                self._storageConnection = sqlite3.connect(self.storagePath or ":memory:", timeout=STORAGE_LOCK_TIMEOUT, check_same_thread=False)
                self.create_tables()
                success = self.is_ready()
            except Exception as error:
                success = False

            if success == False:
                self.close()
            elif self.storagePath != "":
                # a system without permissions does not prevent the use of the history
                SecretKeyTool.protect_secret_key_file(self.storagePath)

        return success

    def close(self):
        """
            method used for close the database: open can open it again

                return:
                    bool (False if it was not open)
        """
        success = False

        with self._storageLock:
            if self._storageConnection is not None:
                self._storageConnection.close()
                self._storageConnection = None
                success = True

        return success

    def create_tables(self):
        """
            method used by open for create the tables of a new database
                - histories: one line for each history
                - points: one line for each point, sorted by history then by time: a reading only looks at the lines of its period

                return:
                    None
        """
        with self._storageConnection:
            self._storageConnection.execute("CREATE TABLE IF NOT EXISTS histories (number INTEGER PRIMARY KEY, uuid TEXT UNIQUE NOT NULL, type TEXT NOT NULL, unit TEXT NOT NULL, sourceId TEXT NOT NULL, sourceName TEXT NOT NULL, placeId TEXT NOT NULL)")
            self._storageConnection.execute("CREATE TABLE IF NOT EXISTS points (history INTEGER NOT NULL, duration INTEGER NOT NULL, time INTEGER NOT NULL, total REAL NOT NULL, count INTEGER NOT NULL, minimum REAL NOT NULL, maximum REAL NOT NULL, PRIMARY KEY (history, duration, time)) WITHOUT ROWID")

    """methods written again by the daughters"""
    def is_ready(self):
        """
            method used for know if the histories can be read now

                return:
                    bool
        """
        return self.read_elements() is not None

    def read_data(self):
        """
            method used for read all the histories, without their points

                return:
                    dict ({"elements": list(dict)}, None if they can not be read)
        """
        data = None
        rows = self.read_rows("SELECT uuid, type, unit, sourceId, sourceName, placeId FROM histories ORDER BY number")

        if rows is not None:
            data = {"elements": [dict(zip(["uuid", "type", "unit", "sourceId", "sourceName", "placeId"], row)) for row in rows]}

        return data

    def write_data(self, data: dict):
        """
            method used for write all the elements: always refused, see save_points

                return:
                    bool (False)
        """
        return False

    def remove_element(self, elementUuid: str):
        """
            method used for remove a history with all its points

                return:
                    bool (False if it does not exist or if the database can not be written)
        """
        return self.remove_histories([elementUuid])

    """database methods"""
    def read_rows(self, request: str, values: tuple = ()):
        """
            method used for read lines of the database

                return:
                    list(tuple) (None if they can not be read)
        """
        rows = None

        with self._storageLock:
            if self._storageConnection is not None:
                try:
                    rows = self._storageConnection.execute(request, values).fetchall()
                except Exception as error:
                    rows = None

        return rows

    def write_rows(self, method, *values):
        """
            method used for change the database: everything is written, or nothing if there is an error
            (method: it receives the connection then the values)

                return:
                    object returned by the method (None if nothing is written)
        """
        result = None

        with self._storageLock:
            if self._storageConnection is not None:
                try:
                    with self._storageConnection:
                        result = method(self._storageConnection, *values)
                except Exception as error:
                    # full disk, file used for too long by another program...
                    result = None

        return result

    """points methods"""
    def save_points(self, histories: list):
        """
            method used for add points to histories, with only one writing. A point which already exists is gathered with the new one
            (histories: [{"element": history, "points": {time: [total, number of measures, smallest one, biggest one]}}], points of MEASURE_HISTORY_POINT_DURATION)

                return:
                    bool (False if nothing is written)
        """
        return self.write_rows(self.put_points, histories) is not None

    def put_points(self, connection: sqlite3.Connection, histories: list):
        """
            method used by save_points for change the database

                return:
                    int (number of points)
        """
        pointsCount = 0

        for history in histories:
            element = history["element"]
            # the name of the source can have changed
            connection.execute("INSERT INTO histories (uuid, type, unit, sourceId, sourceName, placeId) VALUES (:uuid, :type, :unit, :sourceId, :sourceName, :placeId) ON CONFLICT (uuid) DO UPDATE SET sourceName = excluded.sourceName WHERE sourceName <> excluded.sourceName", element)
            number = connection.execute("SELECT number FROM histories WHERE uuid = ?", (element["uuid"],)).fetchone()[0]

            for time, numbers in history["points"].items():
                connection.execute("INSERT INTO points VALUES (?, ?, ?, ?, ?, ?, ?) ON CONFLICT DO UPDATE SET total = total + excluded.total, count = count + excluded.count, minimum = min(minimum, excluded.minimum), maximum = max(maximum, excluded.maximum)", (number, MEASURE_HISTORY_POINT_DURATION, time, *numbers))
                pointsCount += 1

        return pointsCount

    def read_points(self, historiesUuids: list, startTime: int, endTime: int, pointDuration: int):
        """
            method used for read the points of histories during a period, gathered by points of pointDuration
            (startTime is in the period, endTime is not)

                return:
                    dict ({uuid: {time: [total, number of measures, smallest one, biggest one]}}, None if they can not be read)
        """
        points = {}

        for historyUuid in historiesUuids:
            if points is not None:
                # the two durations are asked one by one: sqlite then goes directly to the first line of the period
                rows = self.read_rows("SELECT time / ? * ?, SUM(total), SUM(count), MIN(minimum), MAX(maximum) FROM points WHERE history = (SELECT number FROM histories WHERE uuid = ?) AND duration IN (?, ?) AND time >= ? AND time < ? GROUP BY 1",
                                      (pointDuration, pointDuration, historyUuid, MEASURE_HISTORY_POINT_DURATION, MEASURE_HISTORY_LONG_POINT_DURATION, startTime, endTime))

                if rows is None:
                    points = None
                else:
                    points[historyUuid] = {row[0]: list(row[1:]) for row in rows}

        return points

    def remove_histories(self, historiesUuids: list):
        """
            method used for remove histories with all their points, with only one writing

                return:
                    bool (False if none of them exists or if the database can not be written)
        """
        return bool(self.write_rows(self.take_histories, historiesUuids))

    def take_histories(self, connection: sqlite3.Connection, historiesUuids: list):
        """
            method used by remove_histories for change the database

                return:
                    int (number of removed histories)
        """
        removedCount = 0

        for historyUuid in historiesUuids:
            connection.execute("DELETE FROM points WHERE history = (SELECT number FROM histories WHERE uuid = ?)", (historyUuid,))
            removedCount += connection.execute("DELETE FROM histories WHERE uuid = ?", (historyUuid,)).rowcount

        return removedCount

    def clean_points(self, gatheringTime: int, oldestTime: int):
        """
            method used for lighten the database: the points older than gatheringTime are gathered by hour, and the ones older than oldestTime are removed
            (a history without any point is removed too)

                return:
                    dict ({"gatheredPointsCount": int, "removedPointsCount": int, "removedHistoriesCount": int}, None if nothing is written)
        """
        # an hour is never cut in two
        gatheringTime = gatheringTime // MEASURE_HISTORY_LONG_POINT_DURATION * MEASURE_HISTORY_LONG_POINT_DURATION

        return self.write_rows(self.gather_old_points, gatheringTime, oldestTime)

    def gather_old_points(self, connection: sqlite3.Connection, gatheringTime: int, oldestTime: int):
        """
            method used by clean_points for change the database

                return:
                    dict ({"gatheredPointsCount": int, "removedPointsCount": int, "removedHistoriesCount": int})
        """
        duration = MEASURE_HISTORY_LONG_POINT_DURATION
        removedPointsCount = connection.execute("DELETE FROM points WHERE time < ?", (oldestTime,)).rowcount
        connection.execute("INSERT INTO points SELECT history, ?, time / ? * ?, SUM(total), SUM(count), MIN(minimum), MAX(maximum) FROM points WHERE duration = ? AND time < ? GROUP BY history, time / ? ON CONFLICT DO UPDATE SET total = total + excluded.total, count = count + excluded.count, minimum = min(minimum, excluded.minimum), maximum = max(maximum, excluded.maximum)",
                           (duration, duration, duration, MEASURE_HISTORY_POINT_DURATION, gatheringTime, duration))
        gatheredPointsCount = connection.execute("DELETE FROM points WHERE duration = ? AND time < ?", (MEASURE_HISTORY_POINT_DURATION, gatheringTime)).rowcount
        removedHistoriesCount = connection.execute("DELETE FROM histories WHERE NOT EXISTS (SELECT 1 FROM points WHERE history = number)").rowcount

        return {"gatheredPointsCount": gatheredPointsCount, "removedPointsCount": removedPointsCount, "removedHistoriesCount": removedHistoriesCount}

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
                for key in ["storagePath"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if ElementStorage.update(self, updateData):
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
            superData = ElementStorage.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'storagePath': self.storagePath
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
                    self.storagePath = data['storagePath']

                    if ElementStorage.from_dict(self, data):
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
            return (f"{ElementStorage.__str__(self)}\
                storagePath: {self.storagePath}\n")
        else:
            return NOT_CONFORM_TEXT

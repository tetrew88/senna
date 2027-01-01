"""extra import"""
import time
import unittest
from unittest import mock

"""core imports"""
from classes.measureHistories.measureHistoryManager import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMeasureHistories import *

class Test_measureHistoryManager_u(MeasureHistoriesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryManager

            heritage:
                MeasureHistoriesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                open and close
                record
                record refused
                save
                save alone after 15 minutes
                save which fails
                clean
                get the histories
                period
                units
                history of a place
                history which can not be read
                remove
                remove which fails
                event text
    """

    coreClass = MeasureHistoryManager

    def setUp(self):
        MeasureHistoriesTests.setUp(self)
        self.instance = self.manager

    def test_creation(self):
        assert (self.manager.managerName, self.manager.managerIsOpen, self.manager.waitingPointsCount, self.manager.isConform) == ("measures", True, 0, True)
        assert self.manager.get_kept_durations() == (MEASURE_HISTORY_KEPT_DURATION, MEASURE_HISTORY_LONG_KEPT_DURATION)

        with self.assertRaises(PermissionError):
            self.manager.waitingPointsCount = 1
        with self.assertRaises(TypeError):
            MeasureHistoryManager(managerName=1)

        # without storage, there is nothing
        manager = MeasureHistoryManager(readOnly=False)
        assert manager.get_elements() is manager.get_history("sensorId", "temperature") is manager.get_place_history("roomId", "temperature") is None
        assert manager.get_histories() == manager.get_source_measures("sensorId") == manager.get_place_measures("roomId") == []
        assert manager.record_measure("sensorId", "temperature", 20) == manager.save_measures() == manager.clean_histories() == manager.close() == manager.remove_source_histories("sensorId") == False

    def test_open_and_close(self):
        assert self.manager.open("storage") == MeasureHistoryManager().open(MeasureHistoryStorage(readOnly=False)) == False

        # the waiting measures are written in the old storage
        assert self.record(20) == True
        storage = MeasureHistoryStorage(readOnly=False)
        assert storage.open() == self.manager.open(storage) == True
        assert (self.manager.get_elements(), self.manager.waitingPointsCount) == ([], 0)
        assert self.get_values(self.create_history_manager().get_history("sensorId", "temperature")) == [20]
        assert (self.manager.close(), self.manager.managerIsOpen, storage.storageIsOpen) == (True, False, False)

    def test_record(self):
        assert self.record(20) == self.record(21) == self.record(50, measureType="humidity") == True
        assert self.get_events_names() == ["MeasureHistoryRegistered", "MeasureHistoryRegistered"]
        assert self.manager.waitingPointsCount == 2
        history = self.manager.get_history("sensorId", "temperature")
        assert history.measureHistoryPoints[-1]["maximum"] == 21
        assert (history.measureHistoryUnit, history.measureHistorySourceName, history.measureHistoryPointDuration) == ("°C", "name of sensorId", 300)
        assert self.manager.get_source_measures("sensorId") == self.manager.get_place_measures("roomId") == ["humidity", "temperature"]

    def test_record_refused(self):
        for values in [{"measure": None}, {"measure": "20"}, {"measure": True}, {"measure": float("nan")}, {"measure": 1, "sourceId": ""}, {"measure": 1, "measureType": ""}, {"measure": 1, "measureType": 5}, {"measure": 1, "unit": "two\nlines"}]:
            assert self.record(**values) == False
            assert self.get_events_names() == ["FailedRecordMeasureHistory"]

        assert self.manager.record_measure("sensorId", "temperature", 20, measureDatetime="yesterday") == False
        # a bad name does not prevent the record
        assert self.manager.record_measure("sensorId", "temperature", 20, sourceName=None) == True
        self.manager.lock()
        assert self.record(20) == self.manager.save_measures() == self.manager.remove_source_histories("sensorId") == False
        self.manager.unlock()

    def test_save(self):
        self.record(20)
        self.record(22, 10)
        history = self.manager.get_history("sensorId", "temperature")
        self.receivedEvents.clear()
        assert self.manager.save_measures() == True
        assert (self.receivedEvents[0].extraData, self.get_events_names(), self.manager.waitingPointsCount) == ({"pointsCount": 2}, ["MeasureHistorySaved"], 0)
        assert self.manager.get_history("sensorId", "temperature").measureHistoryPoints == history.measureHistoryPoints

        # nothing waits
        assert (self.manager.save_measures(), self.get_events_names()) == (True, [])

        # the same point, a part is written and the other one waits
        self.record(24)
        assert self.manager.get_history("sensorId", "temperature").get_maximum() == 24

    def test_save_alone(self):
        assert (self.record(20), self.manager.waitingPointsCount) == (True, 1)
        self.manager._lastSaveTime = time.monotonic() - MEASURE_HISTORY_SAVE_INTERVAL
        assert (self.record(20, 5), self.manager.waitingPointsCount) == (True, 0)

    def test_save_which_fails(self):
        for minutes in [0, 10, 20]:
            self.record(20, minutes)

        self.receivedEvents.clear()

        with mock.patch.object(self.manager._elementStorage, "save_points", return_value=False):
            assert (self.manager.save_measures(), self.manager.close()) == (False, False)
            assert self.manager.waitingPointsCount == 3
            assert self.get_events_names() == ["FailedSaveMeasureHistory"] * 2

            # the oldest ones are forgotten, the memory does not grow without end
            with mock.patch("classes.measureHistories.measureHistoryManager.MEASURE_HISTORY_MAX_WAITING_POINTS", 2):
                assert self.manager.save_measures() == False

        assert (self.manager.waitingPointsCount, self.manager.save_measures()) == (2, True)
        assert self.manager.get_history("sensorId", "temperature").measureHistoryPointsCount == 2

    def test_clean(self):
        minutesPerDay = 1440
        self.record(20)
        self.record(21, 40 * minutesPerDay)
        self.record(22, 800 * minutesPerDay)
        self.receivedEvents.clear()
        # the first writing of a program also cleans
        assert self.manager.save_measures() == True
        assert self.receivedEvents[1].extraData == {"gatheredPointsCount": 1, "removedPointsCount": 1, "removedHistoriesCount": 0}
        assert self.get_events_names() == ["MeasureHistorySaved", "MeasureHistoryCleaned"]
        history = self.manager.get_history("sensorId", "temperature", datetime.now(timezone.utc) - timedelta(days=900))
        assert self.get_values(history) == [21, 20]

        # nothing to clean: no event
        assert (self.manager.clean_histories(), self.get_events_names()) == (True, [])

        with mock.patch.object(self.manager._elementStorage, "clean_points", return_value=None):
            assert (self.manager.clean_histories(), self.get_events_names()) == (False, ["FailedCleanMeasureHistory"])

    def test_get_the_histories(self):
        self.record(20)
        self.manager.save_measures()
        self.record(20, sourceId="other", placeId="")
        histories = self.manager.get_histories()
        assert [(history.measureHistorySourceId, history.measureHistoryPlaceId, history.measureHistoryPoints) for history in histories] == [("sensorId", "roomId", []), ("other", "", [])]
        assert (self.manager.get_place_measures(""), self.manager.get_place_history("", "temperature").measureHistoryPoints) == ([], [])

        # nothing was measured
        history = self.manager.get_history("unknown", "humidity")
        assert (history.measureHistoryPoints, history.measureHistoryUnit, history.measureHistorySourceName) == ([], "%", "")

    def test_period(self):
        for measure, hours in [(1, 0), (2, 3), (3, 30)]:
            self.record(measure, hours * 60)

        now = datetime.now(timezone.utc)
        assert self.get_values(self.manager.get_history("sensorId", "temperature", now - timedelta(hours=40), now - timedelta(hours=1))) == [3, 2]
        assert self.get_values(self.manager.get_history("sensorId", "temperature", endDatetime=now - timedelta(hours=20))) == [3]

        for values in [(now, now - timedelta(hours=1)), ("yesterday", now), (None, "today")]:
            assert self.manager.get_history("sensorId", "temperature", *values) is None

    def test_period_until_now(self):
        # the first second of a point of 5 minutes: the measure made right now is already in the history
        self.currentDatetime = datetime(2027, 1, 1, 12, 0, 0, tzinfo=timezone.utc)
        currentTime = int(self.currentDatetime.timestamp())
        startDatetime = self.currentDatetime - timedelta(hours=1)
        getTimestamp = MeasureHistoryTool.get_timestamp

        def get_timestamp(value=None):
            return currentTime if value is None else getTimestamp(value)

        with mock.patch.object(MeasureHistoryTool, "get_timestamp", get_timestamp):
            self.record(20)
            self.record(18, 10)

            # waiting, then written in the database
            for _ in range(2):
                assert self.get_values(self.manager.get_history("sensorId", "temperature")) == [18, 20]
                assert self.get_values(self.manager.get_place_history("roomId", "temperature")) == [18, 20]
                assert self.get_values(self.manager.get_history("sensorId", "temperature", startDatetime, self.currentDatetime)) == [18, 20]
                # the end of a past period is not in it
                assert self.get_values(self.manager.get_history("sensorId", "temperature", startDatetime, self.currentDatetime - timedelta(minutes=10))) == []
                self.manager.save_measures()

    def test_units(self):
        self.record(20)
        self.record(68, unit="°F", minutes=10)
        # two units are never mixed: the usual one is kept
        assert self.get_values(self.manager.get_history("sensorId", "temperature")) == [20]
        self.record(3, measureType="noise", unit="a")
        self.record(4, measureType="noise", unit="b")
        history = self.manager.get_history("sensorId", "noise")
        assert (history.measureHistoryUnit, self.get_values(history)) == ("b", [4])

    def test_history_of_a_place(self):
        self.record(20)
        self.record(24, sourceId="other")
        self.record(50, sourceId="elsewhere", placeId="kitchenId")
        history = self.manager.get_place_history("roomId", "temperature")
        assert (self.get_values(history), history.measureHistoryPlaceId, history.measureHistorySourceId, history.measureHistorySourceName) == ([22], "roomId", "", "")

        # the powers are added
        self.record(100, measureType="power")
        self.record(50, measureType="power", sourceId="other")
        assert self.get_values(self.manager.get_place_history("roomId", "power")) == [150]

        # the sensor is moved: its past stays in the old room
        self.record(10, placeId="kitchenId")
        assert self.get_values(self.manager.get_place_history("roomId", "temperature")) == [22]
        assert self.get_values(self.manager.get_place_history("kitchenId", "temperature")) == [30]
        assert self.get_values(self.manager.get_history("sensorId", "temperature")) == [15]

    def test_history_which_can_not_be_read(self):
        self.record(20)

        with mock.patch.object(self.manager._elementStorage, "read_points", return_value=None):
            assert self.manager.get_history("sensorId", "temperature") is None

        with mock.patch.object(self.manager._elementStorage, "read_elements", return_value=None):
            assert self.manager.get_history("sensorId", "temperature") is self.manager.get_elements() is None

    def test_remove(self):
        self.record(20)
        self.manager.save_measures()
        self.record(50, measureType="humidity")
        self.record(20, sourceId="other")
        self.receivedEvents.clear()
        # the first one is written, the second one only waits
        assert self.manager.remove_source_histories("sensorId", "humidity") == self.manager.remove_source_histories("sensorId") == True
        assert (self.manager.remove_source_histories("sensorId"), self.get_events_names()) == (False, ["MeasureHistoryUnregistered", "MeasureHistoryUnregistered", "MeasureHistoryNotFound"])
        assert [history.measureHistorySourceId for history in self.manager.get_histories()] == ["other"]

        # the source still measures
        assert (self.record(20), self.get_events_names()) == (True, ["MeasureHistoryRegistered"])

    def test_remove_which_fails(self):
        self.record(20)
        self.manager.save_measures()
        self.receivedEvents.clear()

        with mock.patch.object(self.manager._elementStorage, "remove_histories", return_value=False):
            assert self.manager.remove_source_histories("sensorId") == False

        assert self.get_events_names() == ["FailedUnregisterMeasureHistory"]
        assert self.manager.get_history("sensorId", "temperature").measureHistoryPointsCount == 1

    def test_event_text(self):
        self.record(20)
        self.manager.save_measures()
        assert self.manager.get_event_text(self.receivedEvents[0]) == "measure history registered: name of sensorId: temperature"
        assert self.manager.get_event_text(self.receivedEvents[1]) == "measure history saved"

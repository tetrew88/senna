"""
    tools shared by the tests of the history of the measures: nothing is written in the folder of the user
"""

"""extra import"""
import os
from datetime import datetime
from datetime import timedelta
from datetime import timezone

"""core imports"""
from classes.measureHistories.measureHistory import MeasureHistory
from classes.measureHistories.measureHistoryManager import MeasureHistoryManager
from classes.storages.measureHistoryStorage import MeasureHistoryStorage
from tests.commons.testHelpers.testStorages import *

def create_points(*values, pointDuration: int = 300, startTime: int = 0):
    """
        function used for create points which follow each other (None: a missing point)
    """
    return [{"time": startTime + number * pointDuration, "value": value, "minimum": value - 1, "maximum": value + 1} for number, value in enumerate(values) if value is not None]

class MeasureHistoriesTests(StoragesTests):
    """
        mother of the tests which use the history of the measures

            attributes:
                manager: MeasureHistoryManager open in the temporary folder, its events are in receivedEvents
                currentDatetime: moment of the last measures
    """
    def setUp(self):
        StoragesTests.setUp(self)
        self.manager = self.create_history_manager()
        # the same moment for all the measures of a test: they are never in two points by chance
        self.currentDatetime = datetime.now(timezone.utc)

    def create_history_manager(self):
        """
            method used for create a manager in the temporary folder: called twice, two programs use the same file
        """
        manager = MeasureHistoryManager.create_computer_manager(os.path.join(self.directory, "measures"))
        manager.on_event = self.receivedEvents.append
        # a storage still open can not be deleted on windows
        self.addCleanup(manager.close)
        assert manager.managerIsOpen == True

        return manager

    def record(self, measure, minutes: int = 0, sourceId: str = "sensorId", measureType: str = "temperature", placeId: str = "roomId", unit: str = ""):
        """
            method used for record a measure made some minutes ago
        """
        return self.manager.record_measure(sourceId, measureType, measure, unit, placeId, f"name of {sourceId}", self.currentDatetime - timedelta(minutes=minutes))

    def get_values(self, history: MeasureHistory):
        """
            method used for get only the values of the points
        """
        return [point["value"] for point in history.measureHistoryPoints]

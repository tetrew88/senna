"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedSaveMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "measureHistoryStorageError",
        "event": "failed save measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save measure history error",
        "classDescription": "class contained all basic information/functinality of a failed save measure history error"
    }

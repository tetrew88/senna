"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedLoadMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "measureHistoryStorageError",
        "event": "failed load measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load measure history error",
        "classDescription": "class contained all basic information/functinality of a failed load measure history error"
    }

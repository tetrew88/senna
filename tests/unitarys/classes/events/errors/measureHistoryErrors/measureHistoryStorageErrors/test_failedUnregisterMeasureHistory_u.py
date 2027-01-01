"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedUnregisterMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "measureHistoryStorageError",
        "event": "failed unregister measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister measure history error",
        "classDescription": "class contained all basic information/functinality of a failed unregister measure history error"
    }

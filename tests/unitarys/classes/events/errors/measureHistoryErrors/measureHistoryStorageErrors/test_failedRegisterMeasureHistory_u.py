"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStorageErrors.failedRegisterMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "measureHistoryStorageError",
        "event": "failed register measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register measure history error",
        "classDescription": "class contained all basic information/functinality of a failed register measure history error"
    }

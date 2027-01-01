"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryAccessErrors.failedInspectMeasureHistory import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectMeasureHistory_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectMeasureHistory

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectMeasureHistory
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "measureHistoryAccessError",
        "event": "failed inspect measure history",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect measure history error",
        "classDescription": "class contained all basic information/functinality of a failed inspect measure history error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryError
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryEvent, ClassError)
    defaultValues = {
        "eventType": "measureHistoryError",
        "event": "measure history error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history error",
        "classDescription": "class contained all basic information/functinality of all measure history error of the core"
    }

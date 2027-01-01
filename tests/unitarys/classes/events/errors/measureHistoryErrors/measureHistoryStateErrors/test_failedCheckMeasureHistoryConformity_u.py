"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryStateErrors.failedCheckMeasureHistoryConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckMeasureHistoryConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckMeasureHistoryConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckMeasureHistoryConformity
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "measureHistoryStateError",
        "event": "failed check measure history conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check measure history conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check measure history conformity error"
    }

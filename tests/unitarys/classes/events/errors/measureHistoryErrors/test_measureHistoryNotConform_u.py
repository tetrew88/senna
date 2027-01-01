"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryNotConform
    target = MeasureHistoryTarget()
    mothers = (ClassNotConform, MeasureHistoryError)
    defaultValues = {
        "eventType": "measureHistoryError",
        "event": "measure history not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of measure history not conform error",
        "classDescription": "class contained all basic information/functinality of a measure history not conform error"
    }

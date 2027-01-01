"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.measureHistoryTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTagsError
    target = MeasureHistoryTarget()
    mothers = (ClassTagsError, MeasureHistoryError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "measureHistoryTagsError",
        "event": "measure history tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure history tags error",
        "classDescription": "class contained all basic information/functinality of all measure history tags error of the core"
    }

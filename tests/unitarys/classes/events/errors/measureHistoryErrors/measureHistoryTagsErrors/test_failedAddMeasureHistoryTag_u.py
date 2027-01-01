"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedAddMeasureHistoryTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddMeasureHistoryTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddMeasureHistoryTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddMeasureHistoryTag
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "measureHistoryTagsError",
        "event": "failed add measure history tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add measure history tag error",
        "classDescription": "class contained all basic information/functinality of a failed add measure history tag error"
    }

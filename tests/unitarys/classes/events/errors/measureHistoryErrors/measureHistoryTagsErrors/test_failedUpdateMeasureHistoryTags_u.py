"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedUpdateMeasureHistoryTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureHistoryTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureHistoryTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureHistoryTags
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "measureHistoryTagsError",
        "event": "failed update measure history tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure history tags error",
        "classDescription": "class contained all basic information/functinality of a failed update measure history tags error"
    }

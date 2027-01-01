"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.measureHistoryErrors.measureHistoryTagsErrors.failedRemoveMeasureHistoryTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveMeasureHistoryTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveMeasureHistoryTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveMeasureHistoryTag
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "measureHistoryTagsError",
        "event": "failed remove measure history tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove measure history tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove measure history tag error"
    }

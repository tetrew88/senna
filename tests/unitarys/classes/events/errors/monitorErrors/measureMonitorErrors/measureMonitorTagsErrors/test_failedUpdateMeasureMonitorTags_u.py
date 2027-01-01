"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedUpdateMeasureMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMeasureMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMeasureMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMeasureMonitorTags
    target = MeasureMonitorTarget()
    mothers = (FailedUpdateMonitorTags, MeasureMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "measureMonitorTagsError",
        "event": "failed update measure monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update measure monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update measure monitor tags error"
    }
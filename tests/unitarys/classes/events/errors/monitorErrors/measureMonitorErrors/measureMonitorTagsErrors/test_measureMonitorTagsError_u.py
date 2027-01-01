"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.measureMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTagsError
    target = MeasureMonitorTarget()
    mothers = (MonitorTagsError, MeasureMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "measureMonitorTagsError",
        "event": "measure monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure monitor tags error",
        "classDescription": "class contained all basic information/functinality of a measure monitor tags error"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedRemoveMeasureMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveMeasureMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveMeasureMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveMeasureMonitorTag
    target = MeasureMonitorTarget()
    mothers = (FailedRemoveMonitorTag, MeasureMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "measureMonitorTagsError",
        "event": "failed remove measure monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove measure monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove measure monitor tag error"
    }
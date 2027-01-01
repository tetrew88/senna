"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorTagsErrors.failedAddMeasureMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddMeasureMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddMeasureMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddMeasureMonitorTag
    target = MeasureMonitorTarget()
    mothers = (FailedAddMonitorTag, MeasureMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "measureMonitorTagsError",
        "event": "failed add measure monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add measure monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add measure monitor tag error"
    }
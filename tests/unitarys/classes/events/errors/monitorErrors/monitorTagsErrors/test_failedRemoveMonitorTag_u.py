"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedRemoveMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveMonitorTag
    target = MonitorTarget()
    mothers = (MonitorTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "monitorTagsError",
        "event": "failed remove monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove monitor tag error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.failedUpdateMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitorTags
    target = MonitorTarget()
    mothers = (MonitorTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "monitorTagsError",
        "event": "failed update monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor tags error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedUpdateSystemMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitorTags
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitorTags, SystemMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "systemMonitorTagsError",
        "event": "failed update system monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor tags error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.failedUpdateModMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitorTags
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitorTags, ModMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "modMonitorTagsError",
        "event": "failed update mod monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor tags error"
    }

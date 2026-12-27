"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.failedRemoveSystemMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSystemMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSystemMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSystemMonitorTag
    target = SystemMonitorTarget()
    mothers = (FailedRemoveMonitorTag, SystemMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "systemMonitorTagsError",
        "event": "failed remove system monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove system monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove system monitor tag error"
    }

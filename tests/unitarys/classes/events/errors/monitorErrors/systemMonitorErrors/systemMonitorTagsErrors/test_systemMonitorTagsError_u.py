"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorTagsErrors.systemMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorTagsError
    target = SystemMonitorTarget()
    mothers = (MonitorTagsError, SystemMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemMonitorTagsError",
        "event": "system monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system monitor tags error",
        "classDescription": "class contained all basic information/functinality of a system monitor tags error"
    }

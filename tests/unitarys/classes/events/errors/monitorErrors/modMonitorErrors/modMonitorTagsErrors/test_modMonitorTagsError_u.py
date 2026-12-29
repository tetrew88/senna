"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.modMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorTagsError
    target = ModMonitorTarget()
    mothers = (MonitorTagsError, ModMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "modMonitorTagsError",
        "event": "mod monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod monitor tags error",
        "classDescription": "class contained all basic information/functinality of a mod monitor tags error"
    }

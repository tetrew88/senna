"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.monitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorTagsError
    target = MonitorTarget()
    mothers = (ClassTagsError, MonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "monitorTagsError",
        "event": "monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of monitor tags error",
        "classDescription": "class contained all basic information/functinality of all monitor tags error of the core"
    }

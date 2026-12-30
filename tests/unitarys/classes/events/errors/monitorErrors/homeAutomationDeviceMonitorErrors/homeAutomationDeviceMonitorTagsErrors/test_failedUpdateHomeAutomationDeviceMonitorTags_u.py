"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedUpdateHomeAutomationDeviceMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationDeviceMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationDeviceMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationDeviceMonitorTags
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedUpdateMonitorTags, HomeAutomationDeviceMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "homeAutomationDeviceMonitorTagsError",
        "event": "failed update home automation device monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation device monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation device monitor tags error"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedRemoveHomeAutomationDeviceMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveHomeAutomationDeviceMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveHomeAutomationDeviceMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveHomeAutomationDeviceMonitorTag
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedRemoveMonitorTag, HomeAutomationDeviceMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "homeAutomationDeviceMonitorTagsError",
        "event": "failed remove home automation device monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove home automation device monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove home automation device monitor tag error"
    }

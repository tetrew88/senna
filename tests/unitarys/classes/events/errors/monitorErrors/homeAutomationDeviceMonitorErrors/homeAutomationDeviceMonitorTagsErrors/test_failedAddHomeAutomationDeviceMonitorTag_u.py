"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.homeAutomationDeviceMonitorErrors.homeAutomationDeviceMonitorTagsErrors.failedAddHomeAutomationDeviceMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddHomeAutomationDeviceMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddHomeAutomationDeviceMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddHomeAutomationDeviceMonitorTag
    target = HomeAutomationDeviceMonitorTarget()
    mothers = (FailedAddMonitorTag, HomeAutomationDeviceMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "homeAutomationDeviceMonitorTagsError",
        "event": "failed add home automation device monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add home automation device monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add home automation device monitor tag error"
    }

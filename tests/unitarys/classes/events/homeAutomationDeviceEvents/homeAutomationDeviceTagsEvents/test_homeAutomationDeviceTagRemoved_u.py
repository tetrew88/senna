"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTagRemoved
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "homeAutomationDeviceTagsEvent",
        "event": "home automation device tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device tag removed event",
        "classDescription": "class contained all basic information/functinality of a home automation device tag removed event"
    }

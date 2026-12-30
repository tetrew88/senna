"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTagAdded
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "homeAutomationDeviceTagsEvent",
        "event": "home automation device tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device tag added event",
        "classDescription": "class contained all basic information/functinality of a home automation device tag added event"
    }

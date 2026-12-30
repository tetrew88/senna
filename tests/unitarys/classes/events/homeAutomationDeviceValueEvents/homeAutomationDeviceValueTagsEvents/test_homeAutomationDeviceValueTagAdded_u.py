"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTagAdded
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "homeAutomationDeviceValueTagsEvent",
        "event": "home automation device value tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value tag added event",
        "classDescription": "class contained all basic information/functinality of a home automation device value tag added event"
    }

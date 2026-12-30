"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTagRemoved
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "homeAutomationDeviceValueTagsEvent",
        "event": "home automation device value tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value tag removed event",
        "classDescription": "class contained all basic information/functinality of a home automation device value tag removed event"
    }

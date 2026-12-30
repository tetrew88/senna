"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTagsEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassTagsEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationDeviceValueTagsEvent",
        "event": "home automation device value tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value tags event",
        "classDescription": "class contained all basic information/functinality of a home automation device value tags event"
    }

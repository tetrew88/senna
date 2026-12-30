"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTagsEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassTagsEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationDeviceTagsEvent",
        "event": "home automation device tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device tags event",
        "classDescription": "class contained all basic information/functinality of a home automation device tags event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueTagsEvents.homeAutomationDeviceValueTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueTagsUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "homeAutomationDeviceValueTagsEvent",
        "event": "home automation device value tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value tags updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value tags updated event"
    }

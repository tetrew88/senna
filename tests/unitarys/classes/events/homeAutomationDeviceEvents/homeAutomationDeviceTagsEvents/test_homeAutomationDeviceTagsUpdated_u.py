"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceTagsEvents.homeAutomationDeviceTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceTagsUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "homeAutomationDeviceTagsEvent",
        "event": "home automation device tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device tags updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device tags updated event"
    }

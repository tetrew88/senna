"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTagAdded
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "homeAutomationManagerTagsEvent",
        "event": "home automation manager tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager tag added event",
        "classDescription": "class contained all basic information/functinality of a home automation manager tag added event"
    }
"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTagRemoved
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "homeAutomationManagerTagsEvent",
        "event": "home automation manager tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager tag removed event",
        "classDescription": "class contained all basic information/functinality of a home automation manager tag removed event"
    }
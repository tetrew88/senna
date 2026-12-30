"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTagsEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassTagsEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "homeAutomationManagerTagsEvent",
        "event": "home automation manager tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager tags event",
        "classDescription": "class contained all basic information/functinality of a home automation manager tags event"
    }
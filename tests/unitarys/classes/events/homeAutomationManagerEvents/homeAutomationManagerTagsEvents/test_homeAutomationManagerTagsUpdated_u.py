"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerTagsEvents.homeAutomationManagerTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerTagsUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "homeAutomationManagerTagsEvent",
        "event": "home automation manager tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager tags updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager tags updated event"
    }
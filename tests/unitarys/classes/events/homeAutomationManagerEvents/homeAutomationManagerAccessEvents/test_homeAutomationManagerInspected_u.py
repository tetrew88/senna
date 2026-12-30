"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerInspected
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "homeAutomationManagerAccessEvent",
        "event": "home automation manager inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager inspected event",
        "classDescription": "class contained all basic information/functinality of a home automation manager inspected event"
    }
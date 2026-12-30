"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerAccessEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassAccessEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "homeAutomationManagerAccessEvent",
        "event": "home automation manager access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager access event",
        "classDescription": "class contained all basic information/functinality of a home automation manager access event"
    }
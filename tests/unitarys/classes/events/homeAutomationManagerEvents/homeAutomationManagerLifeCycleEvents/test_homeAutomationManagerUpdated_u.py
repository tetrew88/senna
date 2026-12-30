"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager updated event"
    }
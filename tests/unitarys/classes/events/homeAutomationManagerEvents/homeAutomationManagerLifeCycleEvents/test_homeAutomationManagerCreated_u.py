"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerCreated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleEvent",
        "event": "home automation manager created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager created event",
        "classDescription": "class contained all basic information/functinality of a home automation manager created event"
    }
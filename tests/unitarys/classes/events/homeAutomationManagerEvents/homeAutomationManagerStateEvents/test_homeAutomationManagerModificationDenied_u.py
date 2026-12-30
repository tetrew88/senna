"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerModificationDenied
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "homeAutomationManagerStateEvent",
        "event": "home automation manager modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of home automation manager modification denied event",
        "classDescription": "class contained all basic information/functinality of a home automation manager modification denied event"
    }
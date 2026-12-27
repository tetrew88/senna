"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemActivated
    target = SystemTarget()
    mothers = (SystemStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateEvent",
        "event": "system activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system activated event",
        "classDescription": "class contained all basic information/functinality of a system activated event"
    }

"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemDisabled
    target = SystemTarget()
    mothers = (SystemStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateEvent",
        "event": "system disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system disabled event",
        "classDescription": "class contained all basic information/functinality of a system disabled event"
    }

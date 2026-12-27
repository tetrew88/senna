"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemPriorityChanged
    target = SystemTarget()
    mothers = (SystemStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemStateEvent",
        "event": "system priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system priority changed event",
        "classDescription": "class contained all basic information/functinality of a system priority changed event"
    }

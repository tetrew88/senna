"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemLocked
    target = SystemTarget()
    mothers = (SystemStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateEvent",
        "event": "system locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system locked event",
        "classDescription": "class contained all basic information/functinality of a system locked event"
    }

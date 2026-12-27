"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentUnlocked
    target = SystemComponentTarget()
    mothers = (SystemComponentStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemComponentStateEvent",
        "event": "system component unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component unlocked event",
        "classDescription": "class contained all basic information/functinality of a system component unlocked event"
    }

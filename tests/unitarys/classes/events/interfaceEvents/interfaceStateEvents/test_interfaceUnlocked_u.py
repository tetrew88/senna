"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceStateEvents.interfaceUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceUnlocked
    target = InterfaceTarget()
    mothers = (InterfaceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "interfaceStateEvent",
        "event": "interface unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface unlocked event",
        "classDescription": "class contained all basic information/functinality of an interface unlocked event"
    }

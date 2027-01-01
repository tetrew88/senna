"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_busUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusUnlocked
    target = BusTarget()
    mothers = (BusStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateEvent",
        "event": "bus unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus unlocked event",
        "classDescription": "class contained all basic information/functinality of a bus unlocked event"
    }

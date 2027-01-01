"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_busLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusLocked
    target = BusTarget()
    mothers = (BusStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateEvent",
        "event": "bus locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus locked event",
        "classDescription": "class contained all basic information/functinality of a bus locked event"
    }

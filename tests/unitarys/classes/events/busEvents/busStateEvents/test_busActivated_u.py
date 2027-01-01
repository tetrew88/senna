"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusActivated
    target = BusTarget()
    mothers = (BusStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateEvent",
        "event": "bus activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus activated event",
        "classDescription": "class contained all basic information/functinality of a bus activated event"
    }

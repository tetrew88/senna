"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_busDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusDisabled
    target = BusTarget()
    mothers = (BusStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateEvent",
        "event": "bus disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus disabled event",
        "classDescription": "class contained all basic information/functinality of a bus disabled event"
    }

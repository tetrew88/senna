"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_busConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusConformityChecked
    target = BusTarget()
    mothers = (BusStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateEvent",
        "event": "bus conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus conformity checked event",
        "classDescription": "class contained all basic information/functinality of a bus conformity checked event"
    }

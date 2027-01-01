"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_busModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusModificationDenied
    target = BusTarget()
    mothers = (BusStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "busStateEvent",
        "event": "bus modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of bus modification denied event",
        "classDescription": "class contained all basic information/functinality of a bus modification denied event"
    }

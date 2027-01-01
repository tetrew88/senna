"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusInactiveError
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateError",
        "event": "bus inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bus inactive error",
        "classDescription": "class contained all basic information/functinality of a bus inactive error"
    }

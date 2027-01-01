"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusActiveError
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateError",
        "event": "bus active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bus active error",
        "classDescription": "class contained all basic information/functinality of a bus active error"
    }

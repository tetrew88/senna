"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusPriorityError
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "busStateError",
        "event": "bus priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bus priority error",
        "classDescription": "class contained all basic information/functinality of a bus priority error"
    }

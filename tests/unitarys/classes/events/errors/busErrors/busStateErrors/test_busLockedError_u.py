"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusLockedError
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "busStateError",
        "event": "bus locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of bus locked error",
        "classDescription": "class contained all basic information/functinality of a bus locked error"
    }

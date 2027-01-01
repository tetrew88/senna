"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.busUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusUnlockedError
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateError",
        "event": "bus unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bus unlocked error",
        "classDescription": "class contained all basic information/functinality of a bus unlocked error"
    }
